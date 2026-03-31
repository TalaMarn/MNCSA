from django.shortcuts import get_object_or_404, render

from .models import Activity, Announcement, GalleryItem, Member


SITE_NAME = "Mon National College Students Association"


def home(request):
    featured_activities = Activity.objects.filter(is_published=True, is_featured=True)[:3]
    latest_activities = Activity.objects.filter(is_published=True).order_by("event_date")[:3]
    latest_announcements = Announcement.objects.filter(is_published=True)[:3]
    context = {
        "site_name": SITE_NAME,
        "featured_activities": featured_activities,
        "latest_activities": latest_activities,
        "latest_announcements": latest_announcements,
    }
    return render(request, "website/home.html", context)


def about(request):
    context = {
        "site_name": SITE_NAME,
        "members": Member.objects.filter(is_active=True),
    }
    return render(request, "website/about.html", context)


def activities(request):
    context = {
        "site_name": SITE_NAME,
        "activities": Activity.objects.filter(is_published=True),
    }
    return render(request, "website/activities.html", context)


def activity_detail(request, slug):
    activity = get_object_or_404(Activity, slug=slug, is_published=True)
    return render(
        request,
        "website/activity_detail.html",
        {"site_name": SITE_NAME, "activity": activity},
    )


def announcements(request):
    context = {
        "site_name": SITE_NAME,
        "announcements": Announcement.objects.filter(is_published=True),
    }
    return render(request, "website/announcements.html", context)


def gallery(request):
    context = {
        "site_name": SITE_NAME,
        "gallery_items": GalleryItem.objects.filter(is_visible=True),
    }
    return render(request, "website/gallery.html", context)


def contact(request):
    return render(request, "website/contact.html", {"site_name": SITE_NAME})

# Create your views here.
