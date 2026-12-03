# Job application coach: CrewAI agents that tell you the truth about your fit

Paste a job post and your CV. A crew of agents:

1. **lists what the job really asks for**, separating must-haves from nice-to-haves;
2. **checks your CV line by line**, quoting the exact lines that prove each requirement;
3. **rewrites your strongest bullets** in the job's language, without inventing anything;
4. **runs a mock interview** on your weak spots. Type or speak your answer and get STAR feedback
   (situation, task, action, result) plus a stronger version built only from what you said.

Most CV tools flatter you or quietly add skills you don't have. This one is built so it can't.

## How it stays honest

| Agent | Model (free, open weights, on Groq) | Job | Code check after it |
|---|---|---|---|
| Reader | Qwen 3.8 27B | job post → requirements | at most 16, must or nice |
| Matcher | gpt-oss-120b | requirement → met / partial / missing + CV line ids | cited lines must exist; **no evidence, no credit** (a "met" without a real quote becomes "missing") |
| Writer | gpt-oss-20b | stronger bullets, likely interview questions | a rewrite is **rejected** if it adds a number or a skill from the job post that is nowhere in the CV; other new words get a warning |
| Coach | Qwen 3.8 27B | STAR scores and feedback | the suggested answer may not contain numbers the candidate never said; missing details appear as `[add: ...]` prompts |
| Whisper large v3 turbo | | voice answer → text | |

The **match score is computed by code** from the table, not by the model: must-haves count double,
and a partial match counts half.

## Test results

`evaluate.py` runs 4 job × CV pairs (fictional people in `data/`) and two mock interview answers:

* every cited CV line exists, and nothing is marked "met" without evidence;
* known facts are judged correctly, for example the economics graduate has no SQL, and the CS
  graduate has an LLM project but no cloud platform;
* the stronger CV scores higher for the same job;
* every bullet shown as usable passes the honesty checks;
* a strong STAR answer scores higher than a vague one, and the suggested answer invents no numbers.

**Result (3 December 2026): 27 / 27 checks, about 4 seconds per full report.**
See [`outputs/eval_report.md`](outputs/eval_report.md) for every table, rewrite and question.
Scores move by a few points between runs because language models are not fully deterministic. The
checks above hold across runs.

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
echo "GROQ_API_KEY=your_free_key" > .env        # https://console.groq.com, no card needed
.venv/bin/python app.py                           # http://localhost:7862
.venv/bin/python evaluate.py
```

Without a key it falls back to a local [Ollama](https://ollama.com) model (voice answers need the key).

## Privacy

CVs and answers are sent to the model only to build the page. Nothing is stored or logged.

## Files

```
job_coach/cv.py        read PDF / DOCX / TXT, number the lines for citation
job_coach/crew.py      the four agents and every honesty check
job_coach/pipeline.py  one full report
job_coach/speech.py    voice answers with Whisper
app.py                 Gradio app: match report tab + mock interview tab
evaluate.py            the test set
```
