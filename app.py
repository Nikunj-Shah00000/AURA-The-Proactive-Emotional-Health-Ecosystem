from flask import Flask, request, jsonify, session
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import numpy as np
from datetime import datetime
import uuid

from sentinel import Sentinel
from nexus import Nexus
from guide import Guide

app = Flask(__name__)
app.config['SECRET_KEY'] = 'aura-secret-key-change-in-production'
CORS(app, origins=["http://localhost:3000", "http://127.0.0.1:5500"])
socketio = SocketIO(app, cors_allowed_origins="*")

# Store user sessions
user_sessions = {}

@app.route('/api/start_session', methods=['POST'])
def start_session():
    """Initialize a new AURA session for a user"""
    data = request.json
    user_id = data.get('user_id', str(uuid.uuid4()))
    
    # Initialize AURA components
    user_sessions[user_id] = {
        'sentinel': Sentinel(user_id),
        'nexus': Nexus(user_id),
        'guide': Guide(user_id),
        'created_at': datetime.now().isoformat()
    }
    
    return jsonify({
        'user_id': user_id,
        'message': 'AURA session started successfully',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint - process user message and return AURA response"""
    data = request.json
    user_id = data.get('user_id')
    message = data.get('message', '')
    
    if user_id not in user_sessions:
        return jsonify({'error': 'Session not found. Please start a session first.'}), 400
    
    aura = user_sessions[user_id]
    
    # Step 1: Sentinel analyzes input
    sentiment_data = aura['sentinel'].analyze_text_sentiment(message)
    
    # Step 2: Simulate biometrics based on sentiment
    stress_level = abs(sentiment_data['sentiment_score']) * 0.8 + 0.2
    biometrics = aura['sentinel'].simulate_biometrics(stress_level)
    
    # Step 3: Get context
    context = aura['sentinel'].get_context()
    
    # Step 4: Nexus processes and generates response
    nexus_response = aura['nexus'].process_input(message, sentiment_data, biometrics)
    
    # Step 5: Update Sentinel's emotional memory
    aura['sentinel'].update_emotional_memory({
        'sentiment_score': sentiment_data['sentiment_score'],
        'message': message[:100]
    })
    
    return jsonify({
        'response': nexus_response['response'],
        'emotional_state': nexus_response['emotional_state'],
        'intervention': nexus_response.get('intervention'),
        'biometrics': biometrics,
        'sentiment': sentiment_data,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/start_intervention', methods=['POST'])
def start_intervention():
    """Start a guided therapeutic intervention"""
    data = request.json
    user_id = data.get('user_id')
    intervention_type = data.get('intervention_type', 'mindfulness_scan')
    
    if user_id not in user_sessions:
        return jsonify({'error': 'Session not found'}), 400
    
    aura = user_sessions[user_id]
    session_data = aura['guide'].start_intervention(intervention_type)
    
    # Get AR visualization
    ar_visual = aura['guide'].generate_ar_visual(intervention_type)
    
    return jsonify({
        'session_id': session_data['id'],
        'intervention': session_data,
        'ar_visual': ar_visual
    })

@app.route('/api/next_step/<session_id>', methods=['GET'])
def next_step(session_id):
    """Get next step in an active intervention"""
    user_id = request.args.get('user_id')
    
    if user_id not in user_sessions:
        return jsonify({'error': 'Session not found'}), 400
    
    aura = user_sessions[user_id]
    next_step_data = aura['guide'].get_next_step(session_id)
    
    return jsonify(next_step_data)

@app.route('/api/insights', methods=['GET'])
def get_insights():
    """Get emotional insights and patterns"""
    user_id = request.args.get('user_id')
    
    if user_id not in user_sessions:
        return jsonify({'error': 'Session not found'}), 400
    
    aura = user_sessions[user_id]
    
    # Get patterns from Sentinel
    patterns = aura['sentinel'].detect_patterns()
    
    # Get insights from Nexus
    insights = aura['nexus'].get_insights()
    
    return jsonify({
        'patterns': patterns,
        'insights': insights,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/set_persona', methods=['POST'])
def set_persona():
    """Set preferred AI therapist persona"""
    data = request.json
    user_id = data.get('user_id')
    persona = data.get('persona', 'balanced')
    
    if user_id not in user_sessions:
        return jsonify({'error': 'Session not found'}), 400
    
    aura = user_sessions[user_id]
    success = aura['nexus'].set_persona(persona)
    
    if success:
        return jsonify({'message': f'Persona set to {persona}', 'persona': persona})
    else:
        return jsonify({'error': 'Invalid persona'}), 400

@app.route('/api/check_crisis', methods=['POST'])
def check_crisis():
    """Explicit crisis check endpoint"""
    data = request.json
    user_id = data.get('user_id')
    message = data.get('message', '')
    
    crisis_keywords = ['suicide', 'kill myself', 'end it all', 'want to die', 'harm myself']
    is_crisis = any(keyword in message.lower() for keyword in crisis_keywords)
    
    if is_crisis:
        return jsonify({
            'crisis_detected': True,
            'message': "I'm very concerned about what you're sharing. Please reach out for immediate support: Call or text 988 (US) or text HOME to 741741.",
            'resources': [
                {'name': '988 Suicide & Crisis Lifeline', 'contact': 'Call or text 988'},
                {'name': 'Crisis Text Line', 'contact': 'Text HOME to 741741'},
                {'name': 'Emergency Services', 'contact': 'Call 911 if in immediate danger'}
            ]
        })
    
    return jsonify({'crisis_detected': False})

@socketio.on('connect')
def handle_connect():
    """Handle WebSocket connection for real-time updates"""
    emit('connected', {'message': 'Connected to AURA real-time emotional support'})

@socketio.on('biometrics_update')
def handle_biometrics(data):
    """Receive real-time biometric updates from frontend"""
    user_id = data.get('user_id')
    heart_rate = data.get('heart_rate')
    
    if user_id in user_sessions:
        # Process biometrics in real-time
        aura = user_sessions[user_id]
        
        # Check for stress spike
        if heart_rate and heart_rate > 100:  # Example threshold
            emit('stress_alert', {
                'message': 'I notice your heart rate is elevated. Would you like to try a quick grounding exercise?',
                'suggested_intervention': 'ninety_second_rule'
            }, room=request.sid)

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)