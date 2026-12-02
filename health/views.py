"""JSON health views. Database errors are reported, never raised."""

from django.http import JsonResponse

from database import check_database


def _payload():
    db = check_database()
    return {
        "server": "running",
        "stack": "django",
        "message": "Server is running",
        "env_configured": db["env_configured"],
        "database_connected": db["connected"],
        "database": db,
    }


def root(request):
    return JsonResponse(_payload())


def health(request):
    """Lightweight health check for deploy platforms / load balancers."""
    body = _payload()
    body["status"] = "ok"
    return JsonResponse(body)


def db_status(request):
    """Explicit database probe endpoint."""
    return JsonResponse(check_database())
