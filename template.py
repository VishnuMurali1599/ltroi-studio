import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="[%(asctime)s]: %(message)s")

PROJECT_NAME = "ltroi-studio"

list_of_files = [
    f"backend/app/__init__.py",
    f"backend/app/main.py",
    f"backend/app/api/__init__.py",
    f"backend/app/api/v1/__init__.py",
    f"backend/app/api/v1/routes/__init__.py",
    f"backend/app/api/v1/routes/health.py",
    f"backend/app/core/__init__.py",
    f"backend/app/core/config.py",
    f"backend/app/schemas/__init__.py",
    f"backend/app/services/__init__.py",
    f"backend/app/agents/__init__.py",
    f"backend/app/workflows/__init__.py",
    f"backend/app/tools/__init__.py",
    f"backend/tests/.gitkeep",
    f"backend/.env",
    f"backend/.env.example",
    f"backend/requirements.txt",
    f"frontend/.gitkeep",
    f"docs/.gitkeep",
    f".gitignore",
    f"README.md",
    f"backend/app/api/v1/endpoints/__init__.py",
    f"backend/app/api/v1/endpoints/conversations.py",

    f"backend/app/agents/base_agent.py",
    f"backend/app/agents/roi_agent.py",
    f"backend/app/agents/prompts.py",
    f"backend/app/tools/roI_tools.py",
    f"backend/app/schemas/agent.py",
    f"backend/app/core/llm.py",
]


def create_project_structure() -> None:
    for filepath in list_of_files:
        path = Path(filepath)
        filedir = path.parent

        if filedir != Path("."):
            filedir.mkdir(parents=True, exist_ok=True)
            logging.info(f"Ensured directory: {filedir}")

        if not path.exists() or path.stat().st_size == 0:
            path.touch(exist_ok=True)
            logging.info(f"Created empty file: {path}")
        else:
            logging.info(f"File already exists and is non-empty: {path}")


if __name__ == "__main__":
    create_project_structure()
