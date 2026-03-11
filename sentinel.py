import numpy as np
import random
from datetime import datetime, timedelta
from collections import deque
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class Sentinel:
    """
    The Sentinel - AURA's multimodal input hub
    Processes: Text sentiment, simulated biometrics, contextual data
    """
    
    def __init__(self, user_id="default_user"):
        self.user_id = user_id
        self.vader = SentimentIntensityAnalyzer()
        
        # Emotional memory buffer (last 100 interactions)
        self.emotional_buffer = deque(maxlen=100)
        
        # User's baseline metrics (would be learned over time)
        self.baseline_hrv = 65  # Heart rate variability baseline
        self.baseline_hr = 72    # Resting heart rate
        
        # Trigger patterns database
        self.trigger_patterns = {}
        
    def analyze_text_sentiment(self, text):
        """Analyze text for emotional content using multiple methods"""
        
        # VADER sentiment (good for social media/text)
        vader_scores = self.vader.polarity_scores(text)
        
        # TextBlob sentiment
        blob = TextBlob(text)
        textblob_polarity = blob.sentiment.polarity
        
        # Emotion classification (simple keyword-based)
        emotions = self._classify_emotions(text)
        
        # Combine scores
        sentiment_score = (vader_scores['compound'] + textblob_polarity) / 2
        
        return {
            'sentiment_score': sentiment_score,
            'vader': vader_scores,
            'emotions': emotions,
            'intensity': abs(sentiment_score) * 10,  # Scale 0-10
            'timestamp': datetime.now().isoformat()
        }
    
    def _classify_emotions(self, text):
        """Simple emotion classification from text"""
        text_lower = text.lower()
        
        emotion_keywords = {
            'anger': ['angry', 'mad', 'furious', 'hate', 'annoyed', 'frustrated'],
            'anxiety': ['anxious', 'worried', 'nervous', 'scared', 'fear', 'panic'],
            'sadness': ['sad', 'depressed', 'down', 'unhappy', 'grief', 'hopeless'],
            'joy': ['happy', 'glad', 'joy', 'excited', 'wonderful', 'great'],
            'calm': ['calm', 'relaxed', 'peaceful', 'serene', 'centered'],
            'stress': ['stressed', 'overwhelmed', 'pressure', 'burnout', 'tense']
        }
        
        detected_emotions = {}
        for emotion, keywords in emotion_keywords.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            if count > 0:
                detected_emotions[emotion] = count
        
        return detected_emotions
    
    def simulate_biometrics(self, stress_level=0.3):
        """
        Simulate wearable device data
        In production, this would connect to actual APIs (Apple Health, Fitbit, etc.)
        """
        
        # Simulate heart rate (increases with stress)
        heart_rate = self.baseline_hr + (stress_level * 20)
        
        # Simulate HRV (decreases with stress)
        hrv = self.baseline_hrv - (stress_level * 15)
        hrv = max(30, hrv)  # Minimum realistic HRV
        
        # Simulate galvanic skin response (GSR)
        gsr = 0.5 + (stress_level * 1.5)  # Microsiemens
        
        # Simulate typing speed/cadence (erratic when stressed)
        typing_speed = random.uniform(30, 80)  # WPM
        typing_cadence_variance = stress_level * 2  # Higher variance when stressed
        
        return {
            'heart_rate': round(heart_rate, 1),
            'hrv': round(hrv, 1),
            'gsr': round(gsr, 2),
            'typing_speed': round(typing_speed, 1),
            'typing_variance': round(typing_cadence_variance, 2),
            'stress_indicator': round(stress_level, 2),
            'timestamp': datetime.now().isoformat()
        }
    
    def get_context(self, calendar_events=None):
        """Get contextual data (time, upcoming events, etc.)"""
        
        now = datetime.now()
        
        # Determine time of day context
        hour = now.hour
        if 5 <= hour < 12:
            time_context = "morning"
        elif 12 <= hour < 17:
            time_context = "afternoon"
        elif 17 <= hour < 22:
            time_context = "evening"
        else:
            time_context = "night"
        
        # Check for upcoming stressful events (simulated)
        if calendar_events:
            upcoming_stress = self._assess_calendar_stress(calendar_events)
        else:
            upcoming_stress = None
        
        return {
            'time_of_day': time_context,
            'day_of_week': now.strftime("%A"),
            'hour': hour,
            'upcoming_stress': upcoming_stress,
            'timestamp': now.isoformat()
        }
    
    def _assess_calendar_stress(self, events):
        """Simple algorithm to assess if upcoming events might be stressful"""
        stressful_keywords = ['meeting', 'presentation', 'deadline', 'interview', 'exam']
        stress_score = 0
        
        for event in events:
            if any(keyword in event['title'].lower() for keyword in stressful_keywords):
                stress_score += 0.2  # Each stressful event adds stress
        
        return min(1.0, stress_score)
    
    def update_emotional_memory(self, interaction_data):
        """Store interaction in emotional buffer for pattern recognition"""
        self.emotional_buffer.append({
            'timestamp': datetime.now().isoformat(),
            'data': interaction_data
        })
    
    def detect_patterns(self):
        """Analyze emotional buffer for patterns"""
        if len(self.emotional_buffer) < 10:
            return {"patterns_detected": False, "message": "Insufficient data"}
        
        # Extract sentiment scores over time
        sentiments = [entry['data'].get('sentiment_score', 0) 
                     for entry in self.emotional_buffer 
                     if 'sentiment_score' in entry['data']]
        
        if not sentiments:
            return {"patterns_detected": False}
        
        # Calculate trend
        if len(sentiments) >= 5:
            recent_trend = np.mean(sentiments[-5:]) - np.mean(sentiments[:5])
        else:
            recent_trend = 0
        
        # Detect time-based patterns (simplified)
        morning_scores = []
        evening_scores = []
        
        for entry in self.emotional_buffer:
            timestamp = datetime.fromisoformat(entry['timestamp'])
            if 5 <= timestamp.hour < 12:  # Morning
                if 'sentiment_score' in entry['data']:
                    morning_scores.append(entry['data']['sentiment_score'])
            elif 17 <= timestamp.hour < 22:  # Evening
                if 'sentiment_score' in entry['data']:
                    evening_scores.append(entry['data']['sentiment_score'])
        
        morning_avg = np.mean(morning_scores) if morning_scores else None
        evening_avg = np.mean(evening_scores) if evening_scores else None
        
        return {
            "patterns_detected": True,
            "recent_trend": "improving" if recent_trend > 0.1 else "declining" if recent_trend < -0.1 else "stable",
            "morning_mood": morning_avg,
            "evening_mood": evening_avg,
            "data_points": len(self.emotional_buffer)
        }