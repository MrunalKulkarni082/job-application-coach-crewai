"""Publish the web demo to a free Hugging Face Space.

Needs HF_TOKEN (write access) and the key of the model provider in .env.
  .venv/bin/python deploy_space.py
"""
import os
import shutil
import tempfile
from pathlib import Path

from huggingface_hub import HfApi

from job_coach.llm import load_env

load_env()
api = HfApi(token=os.environ["HF_TOKEN"])
user = api.whoami()["name"]
repo = f"{user}/job-application-coach"
api.create_repo(repo, repo_type="space", space_sdk="gradio", exist_ok=True)

with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    for item in ["app.py", "job_coach", "data", "requirements.txt"]:
        src = Path(item)
        (shutil.copytree if src.is_dir() else shutil.copy)(src, d / item)
    shutil.rmtree(d / "job_coach" / "__pycache__", ignore_errors=True)
    (d / "README.md").write_text(
        "---\ntitle: Job Application Coach\nemoji: 🎯\ncolorFrom: indigo\ncolorTo: green\nsdk: gradio\nsdk_version: 6.33.0\npython_version: \"3.12\"\n"
        "app_file: app.py\npinned: false\nshort_description: CrewAI agents that match your CV to a job and run a mock interview\n---\n\n"
        "Code: https://github.com/MrunalKulkarni082/job-application-coach-crewai\n")
    api.upload_folder(folder_path=str(d), repo_id=repo, repo_type="space")

# the key goes in as a Space secret, never into the files
api.add_space_secret(repo, "GROQ_API_KEY", os.environ["GROQ_API_KEY"])
api.add_space_variable(repo, "HOST", "0.0.0.0")
api.add_space_variable(repo, "PORT", "7860")
print(f"https://huggingface.co/spaces/{repo}")
