"""Test the coach on 4 job and CV pairs (fictional) plus two mock interview answers.

What is checked:
  * evidence: every cited CV line exists and a 'met' always has evidence (no credit without proof)
  * judgement: known facts are labelled right (e.g. Meera has no SQL, Aarav has no cloud platform)
  * ranking: the stronger CV scores higher for the same job
  * honesty: rewritten bullets shown as usable add no numbers or skills the CV lacks
  * coaching: a strong interview answer scores higher than a weak one
Writes outputs/eval_report.md.
"""
import time
from pathlib import Path

from job_coach.crew import answer_feedback
from job_coach.llm import model_label
from job_coach.pipeline import coach

D = Path("data")
JOBS = {"AI engineer": (D / "job_ai_engineer.txt").read_text(), "Data analyst": (D / "job_data_analyst.txt").read_text()}
CVS = {"Aarav": (D / "cv_aarav.txt").read_text(), "Meera": (D / "cv_meera.txt").read_text()}

# requirement keyword -> statuses that count as correct
EXPECT = {
    ("AI engineer", "Aarav"): {"sql": {"met"}, "llm": {"met"}, "aws": {"missing", "partial"}},
    ("AI engineer", "Meera"): {"llm": {"missing"}, "sql": {"missing"}, "economics": {"met"}},
    ("Data analyst", "Meera"): {"sql": {"missing"}, "tableau": {"missing"}, "statistic": {"met", "partial"},
                                "communication": {"met", "partial"}},
    ("Data analyst", "Aarav"): {"sql": {"met", "partial"}, "tableau": {"missing", "partial"}},  # job asks for *expert* SQL
}


def find(reqs, kw):
    return next((r for r in reqs if kw in r.text.lower()), None)


def main():
    out, ok_n, all_n, scores = [], 0, 0, {}
    for (job, cvn), exp in EXPECT.items():
        rep = coach(JOBS[job], CVS[cvn])
        scores[(job, cvn)] = rep.score
        res = {"evidence valid": all(all(e in rep.lines for e in r.evidence) and (r.status == "missing" or r.evidence)
                                     for r in rep.reqs),
               "bullets honest": all(b[3] for b in rep.bullets) or not rep.bullets,
               "5 interview questions": len(rep.questions) == 5}
        for kw, good in exp.items():
            r = find(rep.reqs, kw)
            res[f"'{kw}' judged {'/'.join(sorted(good))}"] = bool(r) and r.status in good
        ok_n += sum(res.values()); all_n += len(res)
        status = "PASS" if all(res.values()) else "FAIL"
        print(f"{status}  {job} x {cvn:<6} score {rep.score:3d}  {rep.seconds:4.1f}s  " +
              ", ".join(k for k, v in res.items() if not v))
        out.append(f"## {job} x {cvn}: score {rep.score} ({status})\n\n" +
                   ", ".join(f"{k} {'ok' if v else 'FAILED'}" for k, v in res.items()) + "\n\n| Req | Need | Status | Evidence |\n|---|---|---|---|\n" +
                   "\n".join(f"| {r.text} | {'must' if r.must else 'nice'} | {r.status} | " +
                             "; ".join(rep.lines[e][:60] for e in r.evidence) + " |" for r in rep.reqs) +
                   "\n\n**Rewritten bullets**\n\n" + "\n".join(f"- {b[1]}\n  → {b[2]}" + (f" *({b[4]})*" if b[4] else "")
                                                         for b in rep.bullets) +
                   "\n\n**Interview questions**\n\n" + "\n".join(f"- {q}" for q in rep.questions) + "\n")
        time.sleep(5)

    rank = {"stronger CV scores higher (AI engineer)": scores[("AI engineer", "Aarav")] > scores[("AI engineer", "Meera")]}
    q = "Tell me about a time you improved the quality of a model or analysis."
    weak = "I worked on a bot and made it better. It was good."
    strong = ("At FinPilot our loan agreement bot answered only 61% of test questions correctly, and analysts had "
              "stopped trusting it. I was asked to fix accuracy before a wider rollout. I wrote a test set of 120 real "
              "questions, found most errors came from answers split across chunks, and changed the chunking to keep "
              "clauses together with overlap. Accuracy rose to 83% and 15 analysts started using it daily.")
    fw, fs = answer_feedback(q, weak, "AI engineer"), answer_feedback(q, strong, "AI engineer")
    rank["strong answer scores higher"] = sum(fs.scores.values()) > sum(fw.scores.values())
    rank["model answer invents no numbers"] = fw.better_ok and fs.better_ok
    ok_n += sum(rank.values()); all_n += len(rank)
    for k, v in rank.items():
        print(f"{'PASS' if v else 'FAIL'}  {k}")
    out.append("## Ranking and interview feedback\n\n" + "\n".join(f"- {k}: {'ok' if v else 'FAILED'}" for k, v in rank.items()) +
               f"\n\nScores: {scores}\n\nWeak answer scores {fw.scores}, strong answer scores {fs.scores}.\n\n"
               f"**Suggested version of the weak answer:**\n\n> {fw.better}\n")
    head = f"# Evaluation report\n\nModels: {model_label()}. Checks passed: **{ok_n}/{all_n}**.\n"
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/eval_report.md").write_text(head + "\n" + "\n".join(out))
    print(f"\n{ok_n}/{all_n} checks passed. Report: outputs/eval_report.md")


if __name__ == "__main__":
    main()
