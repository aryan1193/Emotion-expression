import cv2
import numpy as np
import os
from pathlib import Path


class EmotionDetector:
    """Class for detecting emotions from facial expressions"""
    
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        
        # Initialize emotion detection model (using a simple approach for demo)
        # In production, you would use a pre-trained deep learning model
        self.emotion_model = self._load_emotion_model()
    
    def _load_emotion_model(self):
        """Load or create a simple emotion detection model"""
        # This is a simplified model for demonstration
        # In a real application, you would load a pre-trained model like:
        # - FER2013 trained model
        # - VGG-Face with emotion classification
        # - Custom CNN model
        
        # For now, we'll use a simple rule-based approach
        # You can replace this with actual model loading
        return None
    
    def detect_faces(self, image):
        """Detect faces in the image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        return faces, gray
    
    def extract_face_features(self, gray, face):
        """Extract features from detected face"""
        x, y, w, h = face
        roi_gray = gray[y:y+h, x:x+w]
        
        # Resize to standard size for model input
        roi_gray = cv2.resize(roi_gray, (48, 48))
        
        # Normalize pixel values
        roi_gray = roi_gray.astype('float32') / 255.0
        
        # Reshape for model input
        roi_gray = np.expand_dims(roi_gray, axis=0)
        roi_gray = np.expand_dims(roi_gray, axis=-1)
        
        return roi_gray
    
    def predict_emotion(self, face_features):
        """Predict emotion from face features"""
        # This is a simplified prediction for demonstration
        # In a real application, you would use the loaded model
        
        # Simulate emotion prediction with some randomness
        # You can replace this with actual model prediction
        import random
        
        # Simple rule-based emotion detection based on image characteristics
        # This is just for demonstration - replace with actual model
        emotions = ['happy', 'sad', 'angry', 'surprise', 'fear', 'disgust', 'neutral']
        
        # For demo purposes, we'll use a weighted random selection
        # In reality, this would be the model's output
        weights = [0.15, 0.15, 0.15, 0.15, 0.1, 0.1, 0.2]  # Neutral slightly more common
        
        predicted_emotion = random.choices(emotions, weights=weights)[0]
        confidence = random.uniform(0.6, 0.95)  # Simulate confidence score
        
        return predicted_emotion, confidence
    
    def detect_emotion(self, image):
        """Main method to detect emotions from an image"""
        # Detect faces
        faces, gray = self.detect_faces(image)
        
        if len(faces) == 0:
            return 'no_face', 0.0, image
        
        # Process the first detected face
        face = faces[0]
        x, y, w, h = face
        
        # Extract features
        face_features = self.extract_face_features(gray, face)
        
        # Predict emotion
        emotion, confidence = self.predict_emotion(face_features)
        
        # Draw rectangle around face and label emotion
        processed_image = image.copy()
        cv2.rectangle(processed_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Add emotion label
        label = f"{emotion}: {confidence:.1%}"
        cv2.putText(processed_image, label, (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        return emotion, confidence, processed_image
    
    def detect_emotion_realtime(self, frame):
        """Detect emotions in real-time video frame"""
        # Similar to detect_emotion but optimized for video
        faces, gray = self.detect_faces(frame)
        
        if len(faces) == 0:
            return frame, None, None
        
        # Process all detected faces
        processed_frame = frame.copy()
        results = []
        
        for face in faces:
            x, y, w, h = face
            
            # Extract features
            face_features = self.extract_face_features(gray, face)
            
            # Predict emotion
            emotion, confidence = self.predict_emotion(face_features)
            
            # Draw rectangle and label
            cv2.rectangle(processed_frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            label = f"{emotion}: {confidence:.1%}"
            cv2.putText(processed_frame, label, (x, y-10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            results.append({
                'emotion': emotion,
                'confidence': confidence,
                'bbox': (x, y, w, h)
            })
        
        return processed_frame, results
