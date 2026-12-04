"""Web demo: paste a job post, upload a CV, get an honest match report and a mock interview.

  python app.py      # http://localhost:7862
"""
import os
import time

import gradio as gr

from job_coach.crew import answer_feedback
from job_coach.cv import read_cv
from job_coach.llm import model_label
from job_coach.pipeline import coach
from job_coach.speech import transcribe

SAMPLES = {
    "Aarav (CS grad) for Junior AI Engineer": ("data/job_ai_engineer.txt", "data/cv_aarav.txt"),
    "Meera (economics MA) for Data Analyst": ("data/job_data_analyst.txt", "data/cv_meera.txt"),
    "Meera for Junior AI Engineer (big gap)": ("data/job_ai_engineer.txt", "data/cv_meera.txt"),
}
ICON = {"met": "✅", "partial": "🟡", "missing": "❌"}


def load_sample(name):
    job, cv = SAMPLES[name]
    return open(job).read(), open(cv).read()


def render(rep) -> str:
    must = [r for r in rep.reqs if r.must]
    met_must = sum(r.status == "met" for r in must)
    md = [f"## Match score: {rep.score}/100",
          f"<sub>Computed by code from the table below: must-haves count double, partial counts half. "
          f"{met_must} of {len(must)} must-haves fully met. {rep.seconds:.0f}s.</sub>", "",
          "| | Requirement | Evidence from your CV |", "|---|---|---|"]
    for r in rep.reqs:
        ev = "<br>".join(f"“{rep.lines[e][:110]}”" for e in r.evidence) or f"<i>{r.note[:140]}</i>"
        md.append(f"| {ICON[r.status]} | {'**' if r.must else ''}{r.text}{'**' if r.must else ''} | {ev} |")
    md += ["", "<sub>Bold = must have. Every quote is checked to exist in your CV; a ✅ without a quote is not allowed.</sub>"]
    gaps = [r for r in rep.reqs if r.status != "met" and r.must]
    if gaps:
        md += ["", "### Biggest gaps to address", *[f"- **{r.text}**: {r.note}" for r in gaps[:4]]]
    if rep.bullets:
        md += ["", "### Stronger CV bullets (same facts, sharper wording)"]
        for lid, before, after, ok, prob in rep.bullets:
            if ok:
                md.append(f"- ~~{before}~~<br>→ **{after}**" + (f"<br><sub>⚠️ {prob}</sub>" if prob else ""))
            else:
                md.append(f"- <sub>A rewrite of “{before[:80]}” was rejected: {prob}.</sub>")
    return "\n".join(md)


def run_coach(job, cv_text, cv_file):
    if cv_file:
        try:
            cv_text = read_cv(cv_file)
        except Exception as e:
            return f"Could not read the CV file: {e}", gr.update(), None
    if len((job or "").strip()) < 80 or len((cv_text or "").strip()) < 80:
        return "Please paste a full job post and a CV (or load a sample).", gr.update(), None
    rep = None
    for attempt in range(3):
        try:
            rep = coach(job[:8000], cv_text[:12000])
            break
        except Exception as e:            # usually a free-tier rate limit: wait and try again
            err = e
            time.sleep(8 * (attempt + 1))
    if rep is None:
        return (f"The AI models are busy right now (free tier limit). Please try again in a minute. "
                f"<sub>{type(err).__name__}</sub>", gr.update(), None)
    qs = rep.questions or ["Tell me about yourself and why this role."]
    return render(rep), gr.update(choices=qs, value=qs[0]), rep.title


def run_feedback(question, answer, audio, title):
    if audio:
        try:
            answer = transcribe(audio)
        except Exception as e:
            return answer, f"Could not transcribe: {e}"
    if not question or len((answer or "").strip()) < 20:
        return answer, "Pick a question and give an answer of at least a couple of sentences."
    try:
        f = answer_feedback(question, answer, title or "this role")
    except Exception:
        time.sleep(8)
        try:
            f = answer_feedback(question, answer, title or "this role")
        except Exception as e:
            return answer, f"The AI models are busy right now (free tier limit). Please try again in a minute. <sub>{type(e).__name__}</sub>"
    bars = "\n".join(f"| {k.title()} | {'●' * v}{'○' * (5 - v)} {v}/5 |" for k, v in f.scores.items())
    md = (f"| STAR part | Score |\n|---|---|\n{bars}\n\n**What worked**\n" + "\n".join(f"- {g}" for g in f.good) +
          "\n\n**Make it stronger**\n" + "\n".join(f"- {i}" for i in f.improve) +
          f"\n\n**A stronger version, using only what you said**\n\n> {f.better}")
    if not f.better_ok:
        md += "\n\n<sub>⚠️ This version contains a number you did not mention. Check it before using it.</sub>"
    return answer, md


with gr.Blocks(title="Job application coach") as demo:
    title_state = gr.State("")
    gr.Markdown(
        "## Job application coach\nPaste a job post and your CV. A crew of AI agents lists what the job asks "
        "for, checks your CV line by line with quoted evidence, rewrites your strongest bullets **without "
        "inventing anything**, and runs a mock interview on your weak spots (type or speak your answer). "
        f"<sub>Open source models: {model_label()}, Whisper for voice.</sub>")
    with gr.Tab("1 · Match report"):
        with gr.Row():
            sample = gr.Dropdown(list(SAMPLES), label="Try a sample (fictional people)", value=None)
        with gr.Row():
            job = gr.Textbox(lines=12, label="Job post", placeholder="Paste the full job description")
            with gr.Column():
                cv_text = gr.Textbox(lines=8, label="CV text", placeholder="Paste your CV, or upload it below")
                cv_file = gr.File(label="or upload CV (PDF, DOCX, TXT)", file_types=[".pdf", ".docx", ".txt"])
        go = gr.Button("Analyse my fit", variant="primary")
        report = gr.Markdown()
    with gr.Tab("2 · Mock interview"):
        q = gr.Dropdown([], label="Questions you are likely to get (run the match report first, or type your own)",
                        allow_custom_value=True)
        ans = gr.Textbox(lines=6, label="Your answer (type it)")
        audio = gr.Audio(sources=["microphone", "upload"], type="filepath", label="or record it")
        fb_btn = gr.Button("Get feedback", variant="primary")
        fb = gr.Markdown()
    gr.Markdown("<sub>Your CV and answers are sent to the model only to produce this page and are not stored. "
                "Advice is a guide, not a hiring decision.</sub>")
    sample.change(load_sample, sample, [job, cv_text])
    go.click(run_coach, [job, cv_text, cv_file], [report, q, title_state], api_name="coach")
    fb_btn.click(run_feedback, [q, ans, audio, title_state], [ans, fb], api_name="feedback")

if __name__ == "__main__":
    demo.queue(default_concurrency_limit=2, max_size=20).launch(
        server_name=os.getenv("HOST", "127.0.0.1"), server_port=int(os.getenv("PORT", "7862")),
        share=os.getenv("SHARE") == "1")
