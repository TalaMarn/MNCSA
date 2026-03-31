from django.contrib import admin

from .models import Activity, Announcement, GalleryItem, Member

admin.site.site_header = "MNCSA Admin"
admin.site.site_title = "MNCSA Admin"
admin.site.index_title = "Manage members, activities, announcements, and gallery"


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "role")
    ordering = ("order", "name")


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("title", "event_date", "location", "is_featured", "is_published")
    list_filter = ("is_featured", "is_published")
    search_fields = ("title", "summary", "location")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "tag", "published_on", "is_published")
    list_filter = ("tag", "is_published")
    search_fields = ("title", "body")


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_visible")
    list_filter = ("is_visible",)
    search_fields = ("title", "caption")
    ordering = ("order",)

# Register your models here.
