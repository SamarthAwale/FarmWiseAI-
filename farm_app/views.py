"""
farm_app/views.py

Clean, modular Django views for FarmWise AI.

Responsibilities
----------------
- Serve the landing page, dashboard, and AI pathologist pages.
- Handle farm plot CRUD operations via JSON endpoints.
- Accept leaf image uploads, delegate inference to farm_pathology.CropPredictor,
  and return structured JSON or an HTML report page.
"""
import os
import json

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.conf import settings
from django.core.files.storage import default_storage
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from .models import FarmPlot, LeafScan
from farm_pathology import CropPredictor

# ── Module-level singleton ────────────────────────────────────────────────────
# Instantiated once when Django loads the view module; model weights are
# lazy-loaded on the first actual predict() call.
_predictor = CropPredictor()


# ─────────────────────────────────────────────────────────────────────────────
# Static / Page Views
# ─────────────────────────────────────────────────────────────────────────────

def index(request):
    """Landing page."""
    return render(request, "farm_app/index.html")


def pathologist(request):
    """AI Pathologist upload page."""
    return render(request, "farm_app/pathologist.html")


def dashboard(request):
    """Main command-centre dashboard."""
    plots = FarmPlot.objects.all()
    return render(request, "farm_app/dashboard.html", {"plots": plots})




# ─────────────────────────────────────────────────────────────────────────────
# Farm Plot CRUD
# ─────────────────────────────────────────────────────────────────────────────

def save_plot(request):
    """POST – create a new FarmPlot from JSON body."""
    if request.method == "POST":
        data = json.loads(request.body)
        FarmPlot.objects.create(
            name=data["name"],
            crop_type=data["crop"],
            boundary_geojson=json.dumps(data["geojson"]),
        )
        return JsonResponse({"status": "success"})
    return JsonResponse({"status": "method not allowed"}, status=405)


def delete_plot(request, plot_id):
    """DELETE – remove a FarmPlot by primary key."""
    if request.method == "DELETE":
        plot = get_object_or_404(FarmPlot, id=plot_id)
        plot.delete()
        return JsonResponse({"status": "success"})
    return JsonResponse({"status": "method not allowed"}, status=405)


# ─────────────────────────────────────────────────────────────────────────────
# AI Pathology – Crop Disease Detection
# ─────────────────────────────────────────────────────────────────────────────

def analyze_crop(request):
    """
    POST /analyze-crop/

    Accepts a multipart/form-data upload with field ``crop_image``.

    Query / POST params
    -------------------
    source : str (optional)
        Pass ``source=web`` from the standalone /pathologist/ form to receive
        a full HTML report page.  Omit (or use ``source=api``) to receive a
        JSON response suitable for the dashboard AJAX call.

    Returns
    -------
    JSON  { status, report }   – when source != "web"
    HTML  farm_app/report.html – when source == "web"
    """
    if request.method != "POST":
        return JsonResponse({"status": "error", "message": "POST required."}, status=405)

    uploaded = request.FILES.get("crop_image")
    if not uploaded:
        return JsonResponse(
            {"status": "error", "message": "No image provided."},
            status=400,
        )

    # ── 1. Persist upload ─────────────────────────────────────────────
    ext = os.path.splitext(uploaded.name)[1].lower()
    if ext not in ['.jpg', '.jpeg', '.png']:
        return JsonResponse(
            {"status": "error", "message": "Unsupported file type. Please upload a JPG or PNG image."},
            status=400,
        )
    
    save_name = f"pathology_scan{ext}"
    
    # Clear existing to avoid duplicate filenames (e.g. pathology_scan_1.jpg)
    for existing in ["pathology_scan.jpg", "pathology_scan.jpeg", "pathology_scan.png"]:
        if default_storage.exists(existing):
            default_storage.delete(existing)

    saved_path = default_storage.save(save_name, uploaded)
    full_path  = os.path.join(settings.MEDIA_ROOT, saved_path)


    # ── 2. Run inference ──────────────────────────────────────────────
    report = _predictor.predict(full_path)

    # ── 3. Return response ────────────────────────────────────────────
    if request.POST.get("source") == "web":
        context = {
            "report":    report,
            "image_url": f"/media/{save_name}",
            "confidence": report.get("confidence", "0.0"),
            "lang":      request.POST.get("lang", "en"),
        }
        return render(request, "farm_app/report.html", context)

    return JsonResponse({"status": "success", "report": report})
