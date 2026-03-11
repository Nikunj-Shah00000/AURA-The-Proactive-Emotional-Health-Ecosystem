import random
import time
from datetime import datetime

class Guide:
    """
    The Guide - AURA's immersive intervention layer
    Manages exercises, tracking, and progress
    """
    
    def __init__(self, user_id="default_user"):
        self.user_id = user_id
        self.active_sessions = {}
        self.completed_exercises = []
        
    def start_intervention(self, intervention_type: str, duration_minutes: int = 5):
        """Start a guided intervention session"""
        
        session_id = f"{user_id}_{int(time.time())}"
        
        session = {
            'id': session_id,
            'type': intervention_type,
            'started_at': datetime.now().isoformat(),
            'duration': duration_minutes,
            'steps': self._get_intervention_steps(intervention_type),
            'current_step': 0,
            'completed': False
        }
        
        self.active_sessions[session_id] = session
        return session
    
    def _get_intervention_steps(self, intervention_type: str):
        """Get step-by-step guide for intervention"""
        
        interventions = {
            'cognitive_reappraisal': [
                {
                    'step': 1,
                    'instruction': "Identify the automatic thought",
                    'prompt': "What's going through your mind right now? Write it down.",
                    'duration_seconds': 60
                },
                {
                    'step': 2,
                    'instruction': "Challenge the thought",
                    'prompt': "What evidence supports this thought? What contradicts it?",
                    'duration_seconds': 90
                },
                {
                    'step': 3,
                    'instruction': "Create a balanced thought",
                    'prompt': "What's a more balanced way to look at this?",
                    'duration_seconds': 90
                },
                {
                    'step': 4,
                    'instruction': "Reflection",
                    'prompt': "How do you feel now compared to when you started?",
                    'duration_seconds': 60
                }
            ],
            'ninety_second_rule': [
                {
                    'step': 1,
                    'instruction': "Acknowledge the emotion",
                    'prompt': "Name the emotion you're feeling. Just notice it.",
                    'duration_seconds': 10
                },
                {
                    'step': 2,
                    'instruction': "Breathe",
                    'prompt': "Take a deep breath. The emotion will peak and pass.",
                    'duration_seconds': 20
                },
                {
                    'step': 3,
                    'instruction': "Observe sensations",
                    'prompt': "Where do you feel this in your body? Just watch it.",
                    'duration_seconds': 30
                },
                {
                    'step': 4,
                    'instruction': "Let it pass",
                    'prompt': "Notice how the intensity changes. You're riding the wave.",
                    'duration_seconds': 30
                }
            ],
            'mindfulness_scan': [
                {
                    'step': 1,
                    'instruction': "Get comfortable",
                    'prompt': "Sit comfortably with your back straight. Close your eyes.",
                    'duration_seconds': 20
                },
                {
                    'step': 2,
                    'instruction': "Focus on breath",
                    'prompt': "Bring attention to your breath. Feel the air moving in and out.",
                    'duration_seconds': 60
                },
                {
                    'step': 3,
                    'instruction': "Body scan",
                    'prompt': "Slowly move attention from your feet up through your body.",
                    'duration_seconds': 120
                },
                {
                    'step': 4,
                    'instruction': "Return",
                    'prompt': "Gently bring awareness back to the room. Open your eyes.",
                    'duration_seconds': 30
                }
            ]
        }
        
        return interventions.get(intervention_type, interventions['mindfulness_scan'])
    
    def get_next_step(self, session_id: str):
        """Get next step in active session"""
        if session_id not in self.active_sessions:
            return None
        
        session = self.active_sessions[session_id]
        
        if session['current_step'] >= len(session['steps']):
            session['completed'] = True
            session['completed_at'] = datetime.now().isoformat()
            self.completed_exercises.append(session)
            return {'completed': True, 'message': "Great job completing this exercise!"}
        
        step = session['steps'][session['current_step']]
        session['current_step'] += 1
        
        return {
            'step': step['step'],
            'instruction': step['instruction'],
            'prompt': step['prompt'],
            'duration_seconds': step['duration_seconds'],
            'progress': f"{session['current_step']}/{len(session['steps'])}"
        }
    
    def generate_ar_visual(self, intervention_type: str):
        """Generate AR visualization instructions (for frontend)"""
        
        visuals = {
            'ninety_second_rule': {
                'type': 'wave_animation',
                'colors': ['#4A90E2', '#50E3C2', '#F5A623'],
                'instructions': 'Display a calming wave that peaks and subsides over 90 seconds'
            },
            'mindfulness_scan': {
                'type': 'body_heatmap',
                'colors': ['#FF6B6B', '#4ECDC4', '#45B7D1'],
                'instructions': 'Show body outline with glowing areas to focus attention'
            },
            'cognitive_reappraisal': {
                'type': 'thought_bubbles',
                'colors': ['#9B59B6', '#3498DB', '#E74C3C'],
                'instructions': 'Display negative thought transforming into balanced thought'
            }
        }
        
        return visuals.get(intervention_type, {
            'type': 'calm_scene',
            'colors': ['#87CEEB', '#98FB98'],
            'instructions': 'Display peaceful nature scene'
        })