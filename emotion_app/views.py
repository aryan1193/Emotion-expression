import cv2
import numpy as np
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import EmotionDetection
from .emotion_detector import EmotionDetector
import json
import base64
from PIL import Image
import io


def home(request):
    """Home page view"""
    recent_detections = EmotionDetection.objects.all()[:5]
    return render(request, 'emotion_app/home.html', {
        'recent_detections': recent_detections
    })


def detect_emotion(request):
    """View for emotion detection page"""
    return render(request, 'emotion_app/detect.html')


@csrf_exempt
def process_image(request):
    """API endpoint to process uploaded image and detect emotions"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            image_data = data.get('image')
            if not image_data:
                return JsonResponse({'error': 'No image data provided'}, status=400)

            image_data = image_data.split(',')[1]
            image_bytes = base64.b64decode(image_data)

            image = Image.open(io.BytesIO(image_bytes))
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

            detector = EmotionDetector()
            emotion, confidence, processed_image = detector.detect_emotion(opencv_image)

            processed_pil = Image.fromarray(cv2.cvtColor(processed_image, cv2.COLOR_BGR2RGB))
            img_io = io.BytesIO()
            processed_pil.save(img_io, format='JPEG')
            img_io.seek(0)

            confidence_percent = float(confidence) * 100.0

            detection = EmotionDetection(
                detected_emotion=emotion,
                confidence_score=confidence_percent
            )
            detection.image.save(f'emotion_{emotion}_{confidence_percent:.0f}.jpg', img_io, save=False)
            detection.save()

            return JsonResponse({
                'emotion': emotion,
                'confidence': round(confidence, 2),
                'confidence_percent': round(confidence_percent, 1),
                'message': f'Detected emotion: {emotion} with {confidence_percent:.1f}% confidence'
            })

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request method'}, status=405)


def history(request):
    """View to display emotion detection history"""
    detections = EmotionDetection.objects.all()
    return render(request, 'emotion_app/history.html', {
        'detections': detections
    })


def about(request):
    """About page view"""
    return render(request, 'emotion_app/about.html')
