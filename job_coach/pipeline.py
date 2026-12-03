"""Full coaching report for one job post and one CV."""
import time
from dataclasses import dataclass, field

from .crew import read_requirements, match, score, improve_bullets, interview_questions
from .cv import number_lines


@dataclass
class Report:
    title: str
    lines: dict
    reqs: list = field(default_factory=list)
    score: int = 0
    bullets: list = field(default_factory=list)
    questions: list = field(default_factory=list)
    seconds: float = 0.0


def job_title(job: str) -> str:
    first = next((l.strip() for l in job.splitlines() if l.strip()), "the role")
    return first[:120]


def coach(job: str, cv_text: str) -> Report:
    t0 = time.time()
    rep = Report(title=job_title(job), lines=number_lines(cv_text))
    rep.reqs = match(read_requirements(job), rep.lines)
    rep.score = score(rep.reqs)
    rep.bullets = improve_bullets(rep.reqs, rep.lines, rep.title, job)
    rep.questions = interview_questions(rep.reqs, rep.lines, rep.title)
    rep.seconds = time.time() - t0
    return rep
