from django.contrib import admin
from .models import EmotionDetection


@admin.register(EmotionDetection)
class EmotionDetectionAdmin(admin.ModelAdmin):
    list_display = ('detected_emotion', 'confidence_score', 'created_at', 'image_preview')
    list_filter = ('detected_emotion', 'created_at')
    search_fields = ('detected_emotion',)
    readonly_fields = ('created_at',)
    
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="max-height: 50px; max-width: 50px;" />'
        return "No image"
    
    image_preview.short_description = 'Image Preview'
    image_preview.allow_tags = True
