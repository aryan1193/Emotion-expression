from django.db import models
from django.utils import timezone


class EmotionDetection(models.Model):
    """Model to store emotion detection results"""
    
    EMOTION_CHOICES = [
        ('happy', 'Happy'),
        ('sad', 'Sad'),
        ('angry', 'Angry'),
        ('surprise', 'Surprise'),
        ('fear', 'Fear'),
        ('disgust', 'Disgust'),
        ('neutral', 'Neutral'),
    ]
    
    image = models.ImageField(upload_to='emotion_images/')
    detected_emotion = models.CharField(max_length=20, choices=EMOTION_CHOICES)
    confidence_score = models.FloatField()
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.detected_emotion} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
