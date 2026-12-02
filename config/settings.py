"""Django settings for the HostCry health app.

The process always boots. Postgres is used when DATABASE_URL or
POSTGRES_* is set; otherwise Django falls back to in-memory SQLite
so a missing database never stops the server.
"""

import os
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
DEBUG = os.getenv("DEBUG", "true").lower() in {"1", "true", "yes"}
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "health",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": []},
    }
]


def _database_from_env() -> dict:
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        parsed = urlparse(url)
        options = {"connect_timeout": 5}
        sslmode = parse_qs(parsed.query).get("sslmode")
        if sslmode:
            options["sslmode"] = sslmode[0]
        return {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": unquote((parsed.path or "").lstrip("/")),
            "USER": unquote(parsed.username or ""),
            "PASSWORD": unquote(parsed.password or ""),
            "HOST": parsed.hostname or "",
            "PORT": str(parsed.port or 5432),
            "CONN_MAX_AGE": 0,
            "OPTIONS": options,
        }

    host = os.getenv("POSTGRES_HOST", "").strip()
    user = os.getenv("POSTGRES_USER", "").strip()
    name = os.getenv("POSTGRES_DB", "").strip()
    if host and user and name:
        return {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": name,
            "USER": user,
            "PASSWORD": os.getenv("POSTGRES_PASSWORD", ""),
            "HOST": host,
            "PORT": os.getenv("POSTGRES_PORT", "5432").strip() or "5432",
            "CONN_MAX_AGE": 0,
            "OPTIONS": {"connect_timeout": 5},
        }

    return {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }


DATABASES = {
    "default": _database_from_env(),
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
