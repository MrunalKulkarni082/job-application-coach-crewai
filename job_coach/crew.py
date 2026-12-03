"""The coaching crew. Agents answer in simple line formats that code can parse and check.

  Reader  : job post -> list of requirements (must have / nice to have)
  Matcher : each requirement -> met / partial / missing, citing CV line ids as evidence
  Writer  : stronger CV bullets (rewrites of real lines only) + interview questions
  Coach   : feedback on a mock interview answer

Code checks: cited lines must exist; a "met" without evidence is downgraded; a rewritten bullet
may not add numbers or skills the CV does not contain. The match score is computed by code.
"""
import re
from dataclasses import dataclass, field

from crewai import Agent, Task, Crew

from .cv import as_prompt
from .llm import get_llm

STOP = set("""a an and or the of to in for with on at by from as is are be into using use used e.g eg etc
experience experienced strong solid good clear hands-on understanding knowledge ability skills skill
years year plus like such other work working build building another platform background how what
including relevant related based""".split())


def _run(role, goal, backstory, llm_role, prompt, expected):
    agent = Agent(role=role, goal=goal, backstory=backstory, llm=get_llm(llm_role),
                  allow_delegation=False, verbose=False, max_iter=2)
    task = Task(description=prompt, expected_output=expected, agent=agent)
    return str(Crew(agents=[agent], tasks=[task]).kickoff())


# ------------------------------------------------------------------ 1. requirements
@dataclass
class Req:
    id: str
    text: str
    must: bool
    status: str = "missing"
    evidence: list = field(default_factory=list)
    note: str = ""


def read_requirements(job: str) -> list:
    out = _run("Technical recruiter", "List exactly what a job post asks for",
               "You read job posts precisely and never add requirements that are not written.", "reader",
               f"Job post:\n\"\"\"\n{job[:6000]}\n\"\"\"\n\nList every distinct requirement (skills, tools, "
               "experience, education, soft skills). One per line in exactly this format:\n"
               "MUST | requirement\nNICE | requirement\nUse MUST for required / must have, NICE for nice or good "
               "to have. Merge duplicates. At most 16 lines. No other text.",
               "Lines of MUST | ... or NICE | ...")
    reqs = []
    for line in out.splitlines():
        m = re.match(r"\s*[-*]?\s*(MUST|NICE)\s*\|\s*(.+)", line, re.I)
        if m:
            reqs.append(Req(id=f"R{len(reqs) + 1}", text=m.group(2).strip(), must=m.group(1).upper() == "MUST"))
    return reqs[:16]


# ------------------------------------------------------------------ 2. matching with evidence
def match(reqs: list, lines: dict) -> list:
    req_txt = "\n".join(f"{r.id}: {r.text}" for r in reqs)
    out = _run("Hiring manager", "Judge honestly how well a CV meets each requirement, with evidence",
               "You are fair and strict. You only count what the CV actually says. A skills list alone is "
               "weaker evidence than a project or job line that shows the skill in use.", "matcher",
               f"CV, line by line:\n{as_prompt(lines)}\n\nRequirements:\n{req_txt}\n\nFor each requirement "
               "write one line in exactly this format:\nR1 | met | L5,L7 | short reason\nStatus is met, "
               "partial or missing. Cite the CV line ids that prove it (none if missing). A related but "
               "different skill is partial. No other text.",
               "One line per requirement")
    by_id = {r.id: r for r in reqs}
    for line in out.splitlines():
        m = re.match(r"\s*(R\d+)\s*\|\s*(met|partial|missing)\s*\|\s*([^|]*)\|\s*(.*)", line, re.I)
        if not m or m.group(1) not in by_id:
            continue
        r = by_id[m.group(1)]
        cited = re.findall(r"L\d+", m.group(3))
        r.evidence = [c for c in cited if c in lines]          # drop line ids that do not exist
        r.status, r.note = m.group(2).lower(), m.group(4).strip()
        if r.status != "missing" and not r.evidence:            # no proof, no credit
            r.status, r.note = "missing", "No CV line supports this. " + r.note
    return reqs


def score(reqs: list) -> int:
    w = {True: 2, False: 1}
    got = sum(w[r.must] * {"met": 1, "partial": 0.5}.get(r.status, 0) for r in reqs)
    tot = sum(w[r.must] for r in reqs) or 1
    return round(100 * got / tot)


# ------------------------------------------------------------------ 3. stronger bullets
def _nums(t):
    return set(re.findall(r"\d+(?:[.,]\d+)?", t))


def _missing_terms(reqs, cv_text):
    """Words from unmet requirements that appear nowhere in the CV: a rewrite must not add them."""
    low = cv_text.lower()
    terms = set()
    for r in reqs:
        if r.status == "met":
            continue
        for w in re.findall(r"[A-Za-z][A-Za-z+#.]{2,}", r.text):
            if w.lower() not in STOP and w.lower() not in low:
                terms.add(w.lower())
    return terms


VERBS = set("""built developed designed created led launched delivered improved increased reduced raised
automated authored wrote implemented deployed shipped engineered analysed analyzed cleaned joined
established optimised optimized streamlined enabled drove produced presented conducted managed
through using across within over while that which this their them they with resulting achieving
strategies strategy enhanced lift lifted boosted boosting cut grew scaled spearheaded
orchestrated architected accelerated""".split())


def improve_bullets(reqs, lines, job_title: str, job_words: str = "") -> list:
    """Returns [(line_id, before, after, ok, problem_or_warning)]."""
    cv_text = " ".join(lines.values())
    out = _run("CV coach", "Make real achievements read stronger for this job, without inventing anything",
               "You rewrite CV bullets with strong verbs, the job's own vocabulary and clear results. You never "
               "add a tool, number or achievement that the original line does not contain.", "writer",
               f"Target job: {job_title}\nRequirements: " + "; ".join(r.text for r in reqs) +
               f"\n\nCV:\n{as_prompt(lines)}\n\nPick the 4 achievement or project lines (not headings, job titles "
               "or skills lists) that matter most for this job and rewrite each one. Use only what that one line "
               "says: do not bring in facts from other lines. Keep every fact and number, add none. Format, one per line:\nL5 => rewritten bullet\nNo other text.",
               "Lines of Lx => rewritten bullet")
    banned = _missing_terms(reqs, cv_text)
    res = []
    for line in out.splitlines():
        m = re.match(r"\s*(L\d+)\s*=>\s*(.+)", line)
        if not m or m.group(1) not in lines:
            continue
        lid, after = m.group(1), m.group(2).strip()
        before = lines[lid]
        problem = ""
        new_nums = _nums(after) - _nums(before)
        if new_nums:
            problem = f"adds numbers not in your CV: {', '.join(sorted(new_nums))}"
        added = [t for t in banned if re.search(rf"\b{re.escape(t)}\b", after.lower())]
        if added:
            problem = (problem + "; " if problem else "") + f"adds skills not in your CV: {', '.join(added)}"
        # softer check: content words that are in neither the original line nor the job post
        vocab = set(re.findall(r"[a-z]+", (before + " " + job_words).lower()))
        stem = lambda w: w.lower().rstrip("s")
        vstem = {stem(v) for v in vocab}
        new = [w for w in re.findall(r"[A-Za-z]{4,}", after) if stem(w) not in vstem
               and w.lower() not in STOP and w.lower() not in VERBS]
        warn = f"check these added words are true: {', '.join(new[:5])}" if len(new) >= 2 else ""
        res.append((lid, before, after, not problem, problem or warn))
    return res[:4]


# ------------------------------------------------------------------ 4. interview
def interview_questions(reqs, lines, job_title: str) -> list:
    gaps = [r.text for r in reqs if r.status != "met"][:4]
    strong = [r.text for r in reqs if r.status == "met"][:4]
    out = _run("Interview coach", "Prepare a candidate for the questions they are most likely to get",
               "You have run hundreds of interviews and know where candidates get caught out.", "writer",
               f"Job: {job_title}\nCandidate's strengths: {strong}\nCandidate's gaps: {gaps}\nCV:\n"
               f"{as_prompt(lines)}\n\nWrite 5 interview questions this candidate is likely to face: 2 probing "
               "the gaps, 2 testing the strengths with a specific CV line, 1 behavioural. One per line, format:\n"
               "GAP | question\nSTRENGTH | question\nBEHAVIOURAL | question\nNo other text.",
               "5 lines")
    qs = []
    for line in out.splitlines():
        m = re.match(r"\s*[-*]?\s*(GAP|STRENGTH|BEHAVIOURAL|BEHAVIORAL)\s*\|\s*(.+)", line, re.I)
        if m:
            qs.append(f"[{m.group(1).capitalize()}] {m.group(2).strip()}")
    return qs[:5]


@dataclass
class Feedback:
    scores: dict
    good: list
    improve: list
    better: str
    better_ok: bool
    raw: str


def answer_feedback(question: str, answer: str, job_title: str) -> Feedback:
    out = _run("Interview coach", "Give specific, kind and honest feedback that makes the next answer better",
               "You use the STAR method (situation, task, action, result). You quote the candidate's own words "
               "and never put achievements in their mouth.", "coach",
               f"Job: {job_title}\nQuestion: {question}\nCandidate's answer: \"\"\"{answer[:3000]}\"\"\"\n\n"
               "Reply in exactly this format:\nSITUATION: 1-5\nTASK: 1-5\nACTION: 1-5\nRESULT: 1-5\nCLARITY: 1-5\n"
               "GOOD: one specific strength\nGOOD: another\nIMPROVE: one specific fix\nIMPROVE: another\n"
               "BETTER: a stronger version of the answer, under 120 words, using ONLY facts the candidate "
               "said (mark anything they should add as [add: ...])",
               "The feedback in the given format")
    sc = {k: int(v) for k, v in re.findall(r"(SITUATION|TASK|ACTION|RESULT|CLARITY)\s*:\s*([1-5])", out)}
    good = re.findall(r"GOOD\s*:\s*(.+)", out)
    imp = re.findall(r"IMPROVE\s*:\s*(.+)", out)
    m = re.search(r"BETTER\s*:\s*(.+)", out, re.S)
    better = m.group(1).strip() if m else ""
    # numbers in the model answer must come from the candidate (or sit in an [add: ...] hint)
    plain = re.sub(r"\[add:[^\]]*\]", "", better)
    ok = not (_nums(plain) - _nums(answer) - _nums(question))
    return Feedback(sc, good[:2], imp[:2], better, ok, out)
