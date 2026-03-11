// AURA Frontend Application

class AURAClient {
    constructor() {
        this.userId = null;
        this.socket = null;
        this.activeSession = null;
        this.currentPersona = 'balanced';
        this.init();
    }
    
    async init() {
        await this.startSession();
        this.initSocket();
        this.initEventListeners();
        this.loadUserData();
    }
    
    async startSession() {
        try {
            // Check if user exists in localStorage
            let userId = localStorage.getItem('aura_user_id');
            
            if (!userId) {
                userId = 'user_' + Math.random().toString(36).substr(2, 9);
                localStorage.setItem('aura_user_id', userId);
            }
            
            const response = await fetch('http://localhost:5000/api/start_session', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ user_id: userId })
            });
            
            const data = await response.json();
            this.userId = data.user_id;
            document.getElementById('userId').textContent = this.userId.substring(0, 8) + '...';
            
            console.log('AURA session started:', data);
        } catch (error) {
            console.error('Failed to start session:', error);
            this.showError('Could not connect to AURA. Please check if the server is running.');
        }
    }
    
    initSocket() {
        this.socket = io('http://localhost:5000');
        
        this.socket.on('connect', () => {
            console.log('Connected to AURA real-time support');
        });
        
        this.socket.on('stress_alert', (data) => {
            this.showNotification(data.message);
            this.addMessage(data.message, 'aura');
            
            // Suggest intervention
            if (data.suggested_intervention) {
                this.startExercise(data.suggested_intervention);
            }
        });
    }
    
    initEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.switchView(e));
        });
        
        // Chat
        const sendBtn = document.getElementById('sendBtn');
        const messageInput = document.getElementById('messageInput');
        
        sendBtn.addEventListener('click', () => this.sendMessage());
        messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Suggestions
        document.querySelectorAll('.suggestion-chip').forEach(chip => {
            chip.addEventListener('click', () => {
                messageInput.value = chip.textContent;
                this.sendMessage();
            });
        });
        
        // Persona selector
        const personaSelect = document.getElementById('persona');
        personaSelect.addEventListener('change', (e) => {
            this.currentPersona = e.target.value;
            this.updatePersona(e.target.value);
        });
        
        // Crisis button
        document.getElementById('crisisBtn').addEventListener('click', () => {
            document.getElementById('crisisModal').classList.add('active');
        });
        
        document.querySelector('.close-crisis').addEventListener('click', () => {
            document.getElementById('crisisModal').classList.remove('active');
        });
        
        // Exercise cards
        document.querySelectorAll('.exercise-card').forEach(card => {
            const btn = card.querySelector('.start-exercise');
            btn.addEventListener('click', () => {
                const exercise = card.dataset.exercise;
                this.startExercise(exercise);
            });
        });
        
        // Exercise modal
        document.querySelector('.close-modal').addEventListener('click', () => {
            document.getElementById('exerciseModal').classList.remove('active');
        });
        
        document.getElementById('nextStepBtn').addEventListener('click', () => {
            this.nextExerciseStep();
        });
        
        // Profile settings
        document.querySelector('.save-settings').addEventListener('click', () => {
            this.saveProfile();
        });
        
        // Profile persona selector
        document.getElementById('profilePersona').addEventListener('change', (e) => {
            this.updatePersona(e.target.value);
        });
    }
    
    switchView(event) {
        const btn = event.currentTarget;
        const viewName = btn.dataset.view;
        
        // Update active button
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        // Update active view
        document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
        document.getElementById(viewName + 'View').classList.add('active');
        
        // Load view-specific data
        if (viewName === 'insights') {
            this.loadInsights();
        }
    }
    
    async sendMessage() {
        const input = document.getElementById('messageInput');
        const message = input.value.trim();
        
        if (!message) return;
        
        // Add user message to chat
        this.addMessage(message, 'user');
        input.value = '';
        
        // Show typing indicator
        document.getElementById('typingIndicator').classList.add('active');
        
        try {
            // Check for crisis first
            const crisisCheck = await this.checkCrisis(message);
            if (crisisCheck.crisis_detected) {
                document.getElementById('typingIndicator').classList.remove('active');
                this.addMessage(crisisCheck.message, 'aura');
                document.getElementById('crisisModal').classList.add('active');
                return;
            }
            
            // Send to AURA backend
            const response = await fetch('http://localhost:5000/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_id: this.userId,
                    message: message
                })
            });
            
            const data = await response.json();
            
            // Hide typing indicator
            document.getElementById('typingIndicator').classList.remove('active');
            
            // Add AURA response
            this.addMessage(data.response, 'aura');
            
            // Update insights data
            this.updateQuickStats(data);
            
            // Check if intervention was suggested
            if (data.intervention) {
                this.showNotification(`Try the ${data.intervention} exercise`);
            }
            
        } catch (error) {
            console.error('Failed to send message:', error);
            document.getElementById('typingIndicator').classList.remove('active');
            this.addMessage("I'm having trouble connecting right now. Please try again.", 'aura');
        }
    }
    
    addMessage(text, sender) {
        const messagesDiv = document.getElementById('messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;
        
        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.textContent = sender === 'aura' ? '🌿' : '👤';
        
        const bubble = document.createElement('div');
        bubble.className = 'bubble';
        bubble.textContent = text;
        
        messageDiv.appendChild(avatar);
        messageDiv.appendChild(bubble);
        
        messagesDiv.appendChild(messageDiv);
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }
    
    async checkCrisis(message) {
        try {
            const response = await fetch('http://localhost:5000/api/check_crisis', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_id: this.userId,
                    message: message
                })
            });
            
            return await response.json();
        } catch (error) {
            console.error('Crisis check failed:', error);
            return { crisis_detected: false };
        }
    }
    
    async updatePersona(persona) {
        try {
            const response = await fetch('http://localhost:5000/api/set_persona', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_id: this.userId,
                    persona: persona
                })
            });
            
            const data = await response.json();
            this.showNotification(`Persona updated to ${persona}`);
            
            // Update both selectors
            document.getElementById('persona').value = persona;
            document.getElementById('profilePersona').value = persona;
            
        } catch (error) {
            console.error('Failed to update persona:', error);
        }
    }
    
    async startExercise(exerciseType) {
        try {
            const response = await fetch('http://localhost:5000/api/start_intervention', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_id: this.userId,
                    intervention_type: exerciseType
                })
            });
            
            const data = await response.json();
            
            this.activeSession = data.session_id;
            
            // Update modal with exercise data
            const modal = document.getElementById('exerciseModal');
            document.getElementById('exerciseTitle').textContent = data.intervention.type;
            
            // Display first step
            const steps = data.intervention.steps;
            this.currentStep = 0;
            this.totalSteps = steps.length;
            this.updateExerciseStep(steps[0]);
            
            modal.classList.add('active');
            
        } catch (error) {
            console.error('Failed to start exercise:', error);
        }
    }
    
    updateExerciseStep(step) {
        document.querySelector('.exercise-step h4').textContent = `Step ${step.step}/${this.totalSteps}`;
        document.querySelector('.instruction').textContent = step.instruction;
        document.querySelector('.prompt').textContent = step.prompt;
        
        // Update progress bar
        const progress = (step.step / this.totalSteps) * 100;
        document.getElementById('progressFill').style.width = `${progress}%`;
        
        // Start timer
        this.startTimer(step.duration_seconds);
    }
    
    async nextExerciseStep() {
        if (!this.activeSession) return;
        
        try {
            const response = await fetch(`http://localhost:5000/api/next_step/${this.activeSession}?user_id=${this.userId}`);
            const data = await response.json();
            
            if (data.completed) {
                // Exercise completed
                document.getElementById('exerciseModal').classList.remove('active');
                this.addMessage("Great job completing the exercise! How do you feel?", 'aura');
                this.activeSession = null;
            } else {
                // Move to next step
                this.updateExerciseStep(data);
            }
            
        } catch (error) {
            console.error('Failed to get next step:', error);
        }
    }
    
    startTimer(seconds) {
        if (this.timerInterval) {
            clearInterval(this.timerInterval);
        }
        
        const timerDisplay = document.getElementById('timer');
        let remaining = seconds;
        
        const updateTimer = () => {
            const mins = Math.floor(remaining / 60);
            const secs = remaining % 60;
            timerDisplay.textContent = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
            
            if (remaining <= 0) {
                clearInterval(this.timerInterval);
            }
            
            remaining--;
        };
        
        updateTimer();
        this.timerInterval = setInterval(updateTimer, 1000);
    }
    
    async loadInsights() {
        try {
            const response = await fetch(`http://localhost:5000/api/insights?user_id=${this.userId}`);
            const data = await response.json();
            
            // Update emotion gauge
            const sentiment = data.insights.average_sentiment_last_20 || 0;
            const gaugeFill = document.querySelector('.gauge-fill');
            gaugeFill.style.width = `${(sentiment + 1) * 50}%`; // Convert -1..1 to 0..100
            
            // Update stress meter (simulated)
            const stressMeter = document.querySelector('.meter-fill');
            stressMeter.style.width = `${Math.random() * 60 + 20}%`; // Placeholder
            
            // Update triggers
            const triggerList = document.getElementById('triggerList');
            triggerList.innerHTML = '';
            
            const triggers = data.insights.top_triggers || {};
            if (Object.keys(triggers).length > 0) {
                Object.entries(triggers).slice(0, 5).forEach(([trigger, count]) => {
                    const li = document.createElement('li');
                    li.textContent = `${trigger} (${count} times)`;
                    triggerList.appendChild(li);
                });
            } else {
                triggerList.innerHTML = '<li>No triggers identified yet</li>';
            }
            
            // Update patterns
            const patternsDiv = document.getElementById('patterns');
            if (data.patterns.patterns_detected) {
                patternsDiv.innerHTML = `
                    <p>📈 Trend: ${data.patterns.recent_trend}</p>
                    <p>🌅 Morning mood: ${data.patterns.morning_mood ? data.patterns.morning_mood.toFixed(2) : 'Not enough data'}</p>
                    <p>🌙 Evening mood: ${data.patterns.evening_mood ? data.patterns.evening_mood.toFixed(2) : 'Not enough data'}</p>
                `;
            } else {
                patternsDiv.innerHTML = '<p>Not enough data for pattern detection yet. Keep chatting with AURA!</p>';
            }
            
        } catch (error) {
            console.error('Failed to load insights:', error);
        }
    }
    
    updateQuickStats(data) {
        // Update mood
        const moodScore = data.sentiment?.sentiment_score || 0;
        const moodDisplay = moodScore > 0.3 ? 'Positive' : moodScore < -0.3 ? 'Challenging' : 'Balanced';
        document.getElementById('moodToday').textContent = moodDisplay;
        
        // Update stress
        const stressLevel = data.biometrics?.stress_indicator || 0.3;
        const stressDisplay = stressLevel > 0.7 ? 'High' : stressLevel > 0.4 ? 'Moderate' : 'Low';
        document.getElementById('stressToday').textContent = stressDisplay;
        
        // Update exercises count (increment)
        const exercisesEl = document.getElementById('exercisesToday');
        exercisesEl.textContent = parseInt(exercisesEl.textContent) + 1;
    }
    
    showNotification(message) {
        // Simple alert for now - could be replaced with toast notification
        console.log('AURA Notification:', message);
    }
    
    showError(message) {
        this.addMessage(message, 'aura');
    }
    
    async loadUserData() {
        // Load user preferences
        const savedPersona = localStorage.getItem('aura_persona') || 'balanced';
        this.currentPersona = savedPersona;
        document.getElementById('persona').value = savedPersona;
        document.getElementById('profilePersona').value = savedPersona;
    }
    
    saveProfile() {
        const persona = document.getElementById('profilePersona').value;
        const dailyCheckins = document.getElementById('dailyCheckins').checked;
        const stressAlerts = document.getElementById('stressAlerts').checked;
        const shareTherapist = document.getElementById('shareTherapist').checked;
        
        // Save to localStorage
        localStorage.setItem('aura_persona', persona);
        localStorage.setItem('aura_daily_checkins', dailyCheckins);
        localStorage.setItem('aura_stress_alerts', stressAlerts);
        localStorage.setItem('aura_share_therapist', shareTherapist);
        
        // Update persona
        this.updatePersona(persona);
        
        this.showNotification('Settings saved successfully!');
    }
}

// Initialize AURA when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.aura = new AURAClient();
});