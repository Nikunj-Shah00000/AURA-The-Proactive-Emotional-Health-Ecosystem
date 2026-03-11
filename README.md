# AURA-The-Proactive-Emotional-Health-Ecosystem
"AURA" (Adaptive, Universal Regulator for Affect) To move from reactive support to predictive and preventative emotional fitness. AURA acts as a personal trainer for your mind, building resilience before a crisis hits.
---

### AURA: The Proactive Emotional Health Ecosystem

**Core Philosophy:** To move from reactive support to **predictive and preventative emotional fitness**. AURA acts as a personal trainer for your mind, building resilience before a crisis hits.

### 1. Novel Architecture: The "Trifecta of Emotional Intelligence"

AURA's functionality rests on three core, continuously interacting engines:

- **The Sentinel (Multimodal Input Hub):** This is AURA's data-gathering layer. It goes beyond simple analysis to create a "stress fingerprint" for the user.
    - **Passive Biometrics (Wearable Integration):** Continuously monitors HRV, galvanic skin response (GSR), and sleep patterns via a smartwatch. It learns your unique physiological baseline.
    - **Active Micro-Scans:** The user can opt for a 30-second "check-in" where the phone's camera measures micro-expressions (for emotional state) and the microphone analyzes voice biomarkers (like jitter and shimmer, which correlate with stress levels).
    - **Contextual Awareness:** With permission, AURA accesses your calendar (to anticipate stressful meetings), location (to note places associated with anxiety), and digital footprint (typing speed/cadence on your keyboard as a proxy for agitation).

- **The Nexus (Generative AI Core with Dynamic Memory):** This is the brain, powered by a specialized LLM.
    - **Dynamic Emotional Memory:** Unlike standard memory, AURA builds a "Dynamic Emotional Graph." It doesn't just remember you had a bad day on Tuesday; it links that you were triggered by a specific topic (e.g., "work deadlines"), your Sentinel data showed elevated stress, and the "cognitive reframe" about perfectionism was most effective afterward.
    - **Persona Morphing:** Based on the user's state and the Dynamic Graph, the Nexus can subtly shift its persona. If you're in a high-stress state, it becomes calm, gentle, and uses more soothing language. If you're feeling apathetic and need motivation, it becomes more direct and encouraging, while remaining empathetic.

- **The Guide (Immersive Intervention Layer):** This is the action arm, moving beyond text.
    - **Micro-Interventions:** Instead of a full therapy session, AURA offers "nudges." Feeling a spike in stress from your wearable? AURA might suggest a 90-second "Breathe & Release" AR exercise on your phone, overlaying a calming visual that guides your breathing.
    - **VR-Enhanced Skill Building:** For deeper work, AURA connects to a VR headset. It doesn't just create a generic beach; it builds a **"Personalized Safe Haven"** based on your descriptions. If you describe a childhood treehouse, AURA's generative AI can create that space for you to practice DBT distress tolerance skills within it.

### 2. How AURA Works: A Day in the Life

**Scenario:** Sarah has a history of social anxiety and a big presentation at work.

- **Morning (Preventative):** Sarah's smartwatch shows elevated resting HR. The **Sentinel** detects this and flags it to the **Nexus**. AURA initiates a proactive check-in via a gentle notification: "Good morning, Sarah. I noticed you might be a bit on edge. Your presentation is at 2 PM. We've planned a 5-minute pre-game routine. Ready to review your 'anchor thoughts'?" Sarah goes through a quick CBT exercise tailored by the Nexus based on her past successes.

- **Pre-Trigger (Real-time Intervention):** 15 minutes before the presentation, as Sarah sits at her desk, her Sentinel data (heart rate spiking, typing becoming erratic) suggests a panic attack is building. AURA bypasses text and activates a **haptic-guided 90-second reset** on her watch, synced with a low-frequency audio pulse only she can hear, designed to down-regulate the nervous system. The watch screen simply says, "Ride the wave. It will pass in 60 seconds. You've got this."

- **Post-Event (Reflection & Learning):** After the presentation, AURA asks for a voice note check-in. It analyzes the tone for residual stress. "That sounded great! You seemed confident. How did the reality compare to the fear?" As Sarah journals, the **Nexus** updates her Dynamic Emotional Graph, noting that the "pre-game routine" was highly effective, reinforcing it for the future.

- **Evening (Immersive Decompression):** To unwind, Sarah puts on her VR headset. AURA has generated a serene, starlit version of her childhood treehouse. Inside, a gentle guide leads her through a 10-minute session of "loving-kindness" meditation, specifically tailored to counteract the harsh self-criticism she often feels after work stress.

### 3. Key Innovations Making AURA Novel and Functional

- **Predictive Trigger Identification:** By analyzing the Dynamic Emotional Graph, AURA can say, "Sarah, I've noticed a pattern: the combination of a poor night's sleep and a calendar invite with 'Alex' often precedes a difficult emotional evening. Would you like to schedule a proactive check-in for tomorrow afternoon?" This is preventative care in action.
- **Generative Safe Spaces:** The ability to co-create and persistently inhabit a personalized, generative VR environment for therapy is a leap beyond static, pre-built worlds. It increases user engagement and the feeling of safety.
- **Blended Care Bridge:** AURA is designed to be a "supervisor-augmented" tool. With consent, it can generate a "Therapeutic Insights Report" for Sarah's human therapist. This report isn't just a log; it's an analyzed summary highlighting triggers, successful interventions, and potential areas for the therapist to focus on in their next session. This positions AURA as an indispensable tool for the professional, not a replacement.
- **Ethical Core & Crisis AVERT System:** AURA has a built-in **Autonomous Verification & Emergency Response Triage (AVERT)** system. If crisis language is detected, it doesn't just offer a hotline number. It first deploys a specialized de-escalation protocol from the Nexus. If the risk threshold is crossed, it verifies the user's location (with pre-set emergency contacts) and can, with a clear, cancelable 60-second countdown, alert a human-in-the-loop or emergency services, providing them with the context and transcript. This addresses the critical safety gap in current bots.

**Conclusion:** AURA is novel because it's not just an app; it's an emotionally intelligent, proactive companion that learns your unique emotional language. It weaves together cutting-edge tech—from biometrics to generative VR—into a cohesive, safe, and deeply personalized system for building genuine emotional resilience. It doesn't just help you control your emotions in the moment; it helps you build a life where you are less controlled by them.

Project Structure
aura/
├── backend/
│   ├── app.py
│   ├── sentinel.py
│   ├── nexus.py
│   ├── guide.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
└── README.md

Backend Implementation
flask==2.3.3
flask-cors==4.0.0
flask-socketio==5.3.4
transformers==4.35.0
torch==2.1.0
numpy==1.24.3
scikit-learn==1.3.0
pandas==2.0.3
textblob==0.17.1
vaderSentiment==3.3.2
sentence-transformers==2.2.2
schedule==1.2.0
redis==5.0.1
celery==5.3.4

# AURA - Adaptive Universal Regulator for Affect

AURA is an innovative emotional health ecosystem that combines multimodal emotion detection, generative AI, and therapeutic interventions to provide personalized emotional support.

## Features

- **Real-time Emotion Detection**: Analyzes text sentiment, simulates biometrics, and tracks emotional patterns
- **Generative AI Core**: Contextual conversations with persona adaptation
- **Therapeutic Interventions**: Guided CBT, DBT, and mindfulness exercises
- **Emotional Memory**: Learns from interactions to provide personalized support
- **Crisis Detection**: AVERT system for emergency situations
- **Multi-persona AI**: Choose between different therapist styles

## Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend

Install Python dependencies:
pip install -r requirements.txt

Create a user_data directory for storing user states:
mkdir user_data

Start the Flask server:
python app.py // The backend will run on http://localhost:5000


### Frontend Setup
Navigate to the frontend directory:
cd frontend

Serve the frontend files using any static server. For example, using Python:
python -m http.server 3000

Or using live-server:
npx live-server

Open your browser and navigate to http://localhost:3000

Usage
Start Chatting: Type your message and press Enter or click send

Try Exercises: Navigate to Exercises tab and start guided interventions

View Insights: Check the Insights tab for emotional patterns

Customize: Choose your preferred AI therapist persona

Emergency: Click "Need Help Now" for crisis resources

Architecture
Sentinel: Multimodal input processor (text, biometrics, context)

Nexus: Generative AI core with emotional memory

Guide: Intervention layer for therapeutic exercises

API Endpoints
POST /api/start_session - Initialize user session

POST /api/chat - Send message to AURA

POST /api/start_intervention - Begin guided exercise

GET /api/next_step/<session_id> - Get next exercise step

GET /api/insights - Get emotional insights

POST /api/set_persona - Set AI persona

POST /api/check_crisis - Check for crisis language

Safety Features
Crisis detection with resource provision

No medical advice - encourages professional help

Privacy-focused local storage

Emergency contact integration

Future Enhancements
Real wearable device integration (Apple Health, Fitbit)

Voice analysis for emotion detection

VR environment generation

Therapist dashboard for blended care

Mobile apps (iOS/Android)

Group therapy support

Novel
Full-stack implementation - Working backend with Flask and Socket.IO, frontend with modern JavaScript
Dynamic Emotional Memory - The Nexus component learns from interactions
Multi-modal fusion - Combines text sentiment with simulated biometrics
Persona adaptation - AI adjusts its communication style based on user preference
Guided interventions - Step-by-step therapeutic exercises with timers
Pattern detection - Identifies emotional patterns over time
Crisis AVERT system - Specialized protocol for emergencies
Real-time updates - WebSocket connection for stress alerts
AR visualization - Visual elements for exercises (simulated)
