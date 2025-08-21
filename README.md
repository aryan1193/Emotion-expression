# Emotion Detector App

A Django web application that detects human emotions from facial expressions using computer vision and machine learning techniques.

## Features

- **Image Upload**: Upload photos to analyze emotions
- **Webcam Capture**: Use your camera to capture and analyze emotions in real-time
- **Emotion Detection**: Detects 7 basic emotions (Happy, Sad, Angry, Surprise, Fear, Disgust, Neutral)
- **Confidence Scoring**: Provides confidence levels for each emotion detection
- **History Tracking**: Stores and displays all previous emotion detections
- **Modern UI**: Beautiful, responsive interface built with Bootstrap

## Technology Stack

- **Backend**: Django 4.2.7
- **Computer Vision**: OpenCV (Open Source Computer Vision Library)
- **Image Processing**: PIL (Python Imaging Library)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: SQLite (can be easily changed to PostgreSQL/MySQL)

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd emotion-detector

# Or simply download and extract the project files
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Step 6: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

1. **Home Page**: Overview of the application and recent detections
2. **Detect Page**: Upload images or use webcam to detect emotions
3. **History Page**: View all previous emotion detection results
4. **About Page**: Information about the application

## How It Works

1. **Face Detection**: Uses OpenCV's Haar Cascade Classifier to detect faces in images
2. **Feature Extraction**: Extracts facial features and normalizes them for analysis
3. **Emotion Classification**: Currently uses a simplified approach (can be replaced with trained models)
4. **Result Processing**: Saves results to database and displays them with confidence scores

## Customization

### Adding Real Emotion Detection Models

The current implementation uses a simplified approach. To add real emotion detection:

1. Replace the `predict_emotion` method in `emotion_app/emotion_detector.py`
2. Load pre-trained models (e.g., FER2013, VGG-Face, or custom CNN models)
3. Update the model loading in `_load_emotion_model` method

### Example with a Real Model

```python
def _load_emotion_model(self):
    """Load a pre-trained emotion detection model"""
    model_path = 'path/to/your/model.h5'
    self.emotion_model = load_model(model_path)
    return self.emotion_model

def predict_emotion(self, face_features):
    """Predict emotion using the loaded model"""
    predictions = self.emotion_model.predict(face_features)
    emotion_idx = np.argmax(predictions[0])
    confidence = predictions[0][emotion_idx]
    emotion = self.emotions[emotion_idx]
    return emotion, confidence
```

## Project Structure

```
emotion_detector/
├── emotion_detector/          # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── emotion_app/               # Main application
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── emotion_detector.py   # Core emotion detection logic
├── templates/                 # HTML templates
│   ├── base.html
│   └── emotion_app/
│       ├── home.html
│       ├── detect.html
│       ├── history.html
│       └── about.html
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User uploaded files
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## API Endpoints

- `GET /` - Home page
- `GET /detect/` - Emotion detection page
- `POST /process/` - Process image and detect emotions (JSON API)
- `GET /history/` - View detection history
- `GET /about/` - About page
- `GET /admin/` - Django admin interface

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions or support, please open an issue in the repository.

## Future Enhancements

- Real-time video emotion detection
- Multiple face detection and emotion analysis
- Emotion trend analysis over time
- Integration with social media platforms
- Mobile app development
- Advanced machine learning models
- API for third-party integrations
