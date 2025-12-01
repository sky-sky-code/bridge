import environ
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
ROOT_DIR = APP_DIR.parent

env = environ.Env(
    **{
        "DATABASE_URL": (str, "postgresql+asyncpg://dev:dev@localhost:5432/bridge"),
    }
)

environ.Env.read_env(APP_DIR / ".env")

DATABASE_URL = env("DATABASE_URL")

MELTANO_DIR = APP_DIR / 'meltano'
