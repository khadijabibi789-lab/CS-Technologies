"""Root URL configuration."""
import os

from django.conf import settings
from django.contrib import admin
from django.http import HttpResponse, Http404
from django.urls import include, path
from django.views.decorators.csrf import csrf_exempt

# Project root is two levels up from this package (where index.html lives)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))


@csrf_exempt
def serve_frontend(request, path=""):
    """Serve the static frontend (index.html, css/, js/) from the project root.

    Only used in DEBUG mode. In production, serve these via Nginx/CDN instead.
    """
    if not settings.DEBUG:
        raise Http404

    # Default to index.html for directory-ish requests
    if path == "" or path.endswith("/"):
        path = (path + "index.html").lstrip("/")

    file_path = os.path.join(PROJECT_ROOT, path)

    # Prevent path traversal
    if not os.path.abspath(file_path).startswith(os.path.abspath(PROJECT_ROOT)):
        raise Http404

    if not os.path.isfile(file_path):
        # SPA-style fallback to index.html for unknown routes
        file_path = os.path.join(PROJECT_ROOT, "index.html")
        if not os.path.isfile(file_path):
            raise Http404

    ext = os.path.splitext(file_path)[1].lower()
    content_types = {
        ".html": "text/html; charset=utf-8",
        ".css":  "text/css; charset=utf-8",
        ".js":   "text/javascript; charset=utf-8",
        ".svg":  "image/svg+xml",
        ".png":  "image/png",
        ".jpg":  "image/jpeg",
        ".jpeg": "image/jpeg",
        ".ico":  "image/x-icon",
        ".json": "application/json",
    }
    content_type = content_types.get(ext, "application/octet-stream")

    with open(file_path, "rb") as f:
        response = HttpResponse(f.read(), content_type=content_type)
    # Prevent browser from caching stale JS/CSS during development
    response["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response["Pragma"] = "no-cache"
    return response


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
    # Frontend: serve index.html at "/" and css/js assets
    path("", serve_frontend, {"path": ""}, name="home"),
    path("<path:path>", serve_frontend, name="frontend-asset"),
]