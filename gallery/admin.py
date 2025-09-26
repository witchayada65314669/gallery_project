from django.contrib import admin
from django.utils.html import format_html
from .models import Photo

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'thumbnail', 'created_at')
    readonly_fields = ('thumbnail',)

    def thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:80px;"/>', obj.image.url)
        return "-"
    thumbnail.short_description = "รูปตัวอย่าง"
