import json
import random
from datetime import datetime
from typing import Dict, List, Any

class Nexus:
    """
    The Nexus - AURA's Generative AI Core with Dynamic Memory
    Manages conversations, emotional memory, and intervention selection
    """
    
    def __init__(self, user_id="default_user"):
        self.user_id = user_id
        
        # Dynamic Emotional Graph (simplified as dict for prototype)
        self.emotional_graph = {
            'triggers': {},      # Trigger -> frequency mapping
            'effective_interventions': {},  # Intervention -> success rate
            'user_preferences': {
                'preferred_persona': 'balanced',  # calm, direct, compassionate, balanced
                'communication_style': 'standard'
            },
            'interaction_history': []
        }
        
        # Intervention library
        self.interventions = self._load_interventions()
        
        # Persona definitions
        self.personas = {
            'calm': {
                'greeting_prefix': ['Hey there', 'Hello', 'Hi'],
                'tone': 'gentle and soothing',
                'response_style': 'uses calming metaphors, speaks slowly',
                'emojis': ['😊', '🌿', '💙', '🌸']
            },
            'direct': {
                'greeting_prefix': ['Let\'s get started', 'Okay', 'Alright'],
                'tone': 'clear and straightforward',
                'response_style': 'gives direct advice, uses bullet points',
                'emojis': ['💪', '✅', '🔍', '🎯']
            },
            'compassionate': {
                'greeting_prefix': ['I hear you', 'I understand', 'It\'s okay'],
                'tone': 'warm and nurturing',
                'response_style': 'validates feelings first, offers support',
                'emojis': ['❤️', '🤗', '🫂', '💞']
            },
            'balanced': {
                'greeting_prefix': ['Hi there', 'Hello', 'Good to see you'],
                'tone': 'warm and professional',
                'response_style': 'balances empathy with practical advice',
                'emojis': ['😊', '💫', '🌟', '✨']
            }
        }
        
        # Load previous state if exists
        self._load_state()
    
    def _load_interventions(self):
        """Load therapeutic interventions library"""
        return {
            'cognitive_reappraisal': {
                'name': 'Cognitive Reappraisal',
                'description': 'Reframe negative thoughts',
                'technique': 'CBT',
                'duration': '5 minutes',
                'prompts': [
                    "What's another way to look at this situation?",
                    "If a friend told you this, what would you tell them?",
                    "What evidence supports this thought? What contradicts it?",
                    "Is this thought 100% true, or is there another perspective?"
                ]
            },
            'ninety_second_rule': {
                'name': '90-Second Reset',
                'description': 'Let emotional waves pass',
                'technique': 'Neuroscience',
                'duration': '90 seconds',
                'prompts': [
                    "Let's pause for 90 seconds. Focus on your breath.",
                    "Emotions last 90 seconds. Let's ride this wave together.",
                    "Close your eyes. Notice the sensation. Watch it pass."
                ]
            },
            'distress_tolerance': {
                'name': 'Distress Tolerance',
                'description': 'TIP skills for crisis',
                'technique': 'DBT',
                'duration': '3 minutes',
                'prompts': [
                    "Temperature change: Splash cold water on your face",
                    "Intense exercise: Do 20 jumping jacks",
                    "Paced breathing: Breathe in for 4, out for 6",
                    "Paired muscle relaxation: Tense and release"
                ]
            },
            'mindfulness_scan': {
                'name': 'Body Scan',
                'description': 'Reconnect with physical sensations',
                'technique': 'Mindfulness',
                'duration': '5 minutes',
                'prompts': [
                    "Notice your feet on the ground. Feel the contact.",
                    "Scan up to your legs... abdomen... chest...",
                    "Notice any tension without judgment",
                    "Breathe into areas of tightness"
                ]
            },
            'gratitude_reframe': {
                'name': 'Gratitude Practice',
                'description': 'Shift focus to positive elements',
                'technique': 'Positive Psychology',
                'duration': '3 minutes',
                'prompts': [
                    "What's one thing going well right now?",
                    "Name one small thing you're grateful for",
                    "What strength did you show today?",
                    "Who or what supported you recently?"
                ]
            }
        }
    
    def process_input(self, user_input: str, sentiment_data: Dict, biometrics: Dict) -> Dict:
        """Process user input and generate appropriate response"""
        
        # Analyze for crisis language (simplified)
        crisis_keywords = ['suicide', 'kill myself', 'end it all', 'want to die', 'harm myself']
        is_crisis = any(keyword in user_input.lower() for keyword in crisis_keywords)
        
        if is_crisis:
            return self._handle_crisis(user_input)
        
        # Determine emotional state
        emotional_state = self._assess_emotional_state(sentiment_data, biometrics)
        
        # Select appropriate intervention
        intervention = self._select_intervention(emotional_state, user_input)
        
        # Generate response with selected persona
        response = self._generate_response(user_input, emotional_state, intervention)
        
        # Update emotional graph
        self._update_graph(user_input, emotional_state, intervention)
        
        return {
            'response': response,
            'emotional_state': emotional_state,
            'intervention': intervention['name'] if intervention else None,
            'timestamp': datetime.now().isoformat()
        }
    
    def _assess_emotional_state(self, sentiment_data: Dict, biometrics: Dict) -> Dict:
        """Combine multimodal data to assess emotional state"""
        
        sentiment_score = sentiment_data.get('sentiment_score', 0)
        stress_indicator = biometrics.get('stress_indicator', 0.3)
        
        # Determine primary emotion
        emotions = sentiment_data.get('emotions', {})
        primary_emotion = max(emotions.items(), key=lambda x: x[1])[0] if emotions else 'neutral'
        
        # Determine intensity
        if abs(sentiment_score) > 0.7 or stress_indicator > 0.7:
            intensity = 'high'
        elif abs(sentiment_score) > 0.3 or stress_indicator > 0.4:
            intensity = 'medium'
        else:
            intensity = 'low'
        
        # Determine need for intervention
        needs_support = (
            sentiment_score < -0.3 or 
            stress_indicator > 0.6 or
            primary_emotion in ['anger', 'anxiety', 'sadness']
        )
        
        return {
            'primary_emotion': primary_emotion,
            'sentiment': sentiment_score,
            'stress_level': stress_indicator,
            'intensity': intensity,
            'needs_support': needs_support,
            'crisis_detected': False
        }
    
    def _select_intervention(self, emotional_state: Dict, user_input: str) -> Dict:
        """Choose the most appropriate intervention based on state"""
        
        if not emotional_state['needs_support']:
            return None
        
        # Map emotional states to interventions
        emotion_intervention_map = {
            'anger': ['ninety_second_rule', 'distress_tolerance'],
            'anxiety': ['mindfulness_scan', 'ninety_second_rule'],
            'sadness': ['cognitive_reappraisal', 'gratitude_reframe'],
            'stress': ['distress_tolerance', 'mindfulness_scan'],
            'default': ['cognitive_reappraisal']
        }
        
        primary_emotion = emotional_state['primary_emotion']
        intervention_keys = emotion_intervention_map.get(
            primary_emotion, 
            emotion_intervention_map['default']
        )
        
        # Select based on effectiveness history if available
        intervention_key = intervention_keys[0]  # Default to first
        best_success_rate = -1
        
        for key in intervention_keys:
            if key in self.emotional_graph['effective_interventions']:
                success_rate = self.emotional_graph['effective_interventions'][key]
                if success_rate > best_success_rate:
                    best_success_rate = success_rate
                    intervention_key = key
        
        return self.interventions.get(intervention_key)
    
    def _generate_response(self, user_input: str, emotional_state: Dict, intervention: Dict) -> str:
        """Generate contextual response with persona adaptation"""
        
        persona = self.personas[self.emotional_graph['user_preferences']['preferred_persona']]
        
        # Select greeting based on context
        greeting = random.choice(persona['greeting_prefix'])
        emoji = random.choice(persona['emojis'])
        
        # Build response components
        if emotional_state['needs_support']:
            # Validate feelings first
            validation = self._get_validation(emotional_state['primary_emotion'])
            
            if intervention:
                # Suggest intervention
                intervention_prompt = random.choice(intervention['prompts'])
                response = f"{greeting} {emoji}\n\n{validation}\n\nI have an exercise that might help. It's called the **{intervention['name']}** ({intervention['technique']}, {intervention['duration']}).\n\n{intervention_prompt}\n\nWould you like to try this together?"
            else:
                # General support
                response = f"{greeting} {emoji}\n\n{validation}\n\nI'm here with you. What would be most helpful right now?"
        else:
            # Positive or neutral state
            if emotional_state['sentiment'] > 0.5:
                response = f"{greeting}! {emoji} I'm glad to hear things are going well! What's contributing to this positive feeling?"
            else:
                response = f"{greeting} {emoji} Thanks for checking in. How can I support you today?"
        
        return response
    
    def _get_validation(self, emotion: str) -> str:
        """Generate validating response for emotional state"""
        validations = {
            'anger': "It's completely normal to feel angry. Anger tells us something matters to us.",
            'anxiety': "Anxiety is your mind trying to protect you. It's uncomfortable, but it's not dangerous.",
            'sadness': "Sadness is a natural response. It's okay to not be okay sometimes.",
            'stress': "Stress is your body's way of rising to meet a challenge. Let's work through this together.",
            'neutral': "Thank you for sharing where you're at right now.",
            'joy': "Joy is beautiful. Let's savor this moment together."
        }
        return validations.get(emotion, "I hear you, and your feelings are completely valid.")
    
    def _handle_crisis(self, user_input: str) -> Dict:
        """Handle potential crisis situation with AVERT protocol"""
        
        crisis_response = {
            'response': """I'm very concerned about what you're sharing, and your safety is the most important thing right now. 

**Please reach out for immediate support:**
• **988 Suicide & Crisis Lifeline:** Call or text 988 (US)
• **Crisis Text Line:** Text HOME to 741741
• **Emergency Services:** Call 911 if you're in immediate danger

Would you like me to help you connect with one of these resources? I'm here and I care about your safety.""",
            'emotional_state': {
                'crisis_detected': True,
                'severity': 'high'
            },
            'crisis_protocol_activated': True,
            'timestamp': datetime.now().isoformat()
        }
        
        return crisis_response
    
    def _update_graph(self, user_input: str, emotional_state: Dict, intervention: Dict):
        """Update emotional memory graph"""
        
        # Store interaction
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'input_preview': user_input[:50] + '...' if len(user_input) > 50 else user_input,
            'emotional_state': emotional_state,
            'intervention_used': intervention['name'] if intervention else None
        }
        
        self.emotional_graph['interaction_history'].append(interaction)
        
        # Keep only last 1000 interactions
        if len(self.emotional_graph['interaction_history']) > 1000:
            self.emotional_graph['interaction_history'] = self.emotional_graph['interaction_history'][-1000:]
        
        # Update trigger patterns (simplified)
        if emotional_state['needs_support']:
            # Extract potential trigger keywords
            words = user_input.lower().split()
            for word in words:
                if len(word) > 4:  # Only consider significant words
                    if word in self.emotional_graph['triggers']:
                        self.emotional_graph['triggers'][word] += 1
                    else:
                        self.emotional_graph['triggers'][word] = 1
        
        # Save state
        self._save_state()
    
    def set_persona(self, persona_name: str):
        """Set user's preferred AI persona"""
        if persona_name in self.personas:
            self.emotional_graph['user_preferences']['preferred_persona'] = persona_name
            self._save_state()
            return True
        return False
    
    def get_insights(self) -> Dict:
        """Generate insights from emotional graph"""
        
        # Get top triggers
        top_triggers = sorted(
            self.emotional_graph['triggers'].items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:5]
        
        # Calculate mood trend
        recent_interactions = self.emotional_graph['interaction_history'][-20:]
        if recent_interactions:
            avg_sentiment = np.mean([
                i['emotional_state']['sentiment'] 
                for i in recent_interactions 
                if 'sentiment' in i['emotional_state']
            ]) if recent_interactions else 0
        else:
            avg_sentiment = 0
        
        return {
            'top_triggers': dict(top_triggers),
            'current_persona': self.emotional_graph['user_preferences']['preferred_persona'],
            'average_sentiment_last_20': round(avg_sentiment, 2),
            'total_interactions': len(self.emotional_graph['interaction_history']),
            'effective_interventions': self.emotional_graph['effective_interventions']
        }
    
    def _load_state(self):
        """Load user state from storage"""
        try:
            with open(f'user_data/{self.user_id}_graph.json', 'r') as f:
                self.emotional_graph = json.load(f)
        except:
            pass  # Use defaults
    
    def _save_state(self):
        """Save user state to storage"""
        import os
        os.makedirs('user_data', exist_ok=True)
        with open(f'user_data/{self.user_id}_graph.json', 'w') as f:
            json.dump(self.emotional_graph, f, indent=2)