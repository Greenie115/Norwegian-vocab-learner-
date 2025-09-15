// Norwegian Comprehensive Language Learning System
// 4-Step Daily Routine: Vocabulary + Listening + Shadowing + Language Islands = Fluency

class ComprehensiveLanguageLearner {
    constructor() {
        // Core data structures
        this.vocabulary = [];
        this.listeningContent = [];
        this.shadowingSentences = [];
        this.languageIslands = {};
        this.userProgress = {};
        this.dailyRoutineState = {
            vocabulary: { completed: false, progress: 0, timeSpent: 0 },
            listening: { completed: false, progress: 0, timeSpent: 0 },
            shadowing: { completed: false, progress: 0, timeSpent: 0 },
            islands: { completed: false, progress: 0, timeSpent: 0 }
        };

        // Session tracking
        this.currentSession = {
            type: null,
            startTime: null,
            data: null,
            index: 0
        };

        // Learning configuration
        this.config = {
            dailyWordTarget: 30,
            newWordsDaily: 20,
            reviewWordsDaily: 7,
            challengeWordsDaily: 3,
            listeningTimeTarget: 20, // minutes
            shadowingSentenceTarget: 5,
            languageIslandSentenceTarget: 20
        };

        // Timers and intervals
        this.timers = {
            routine: null,
            listening: null,
            shadowing: null
        };

        // Initialize Text-to-Speech
        this.initializeTextToSpeech();

        this.init();
    }

    async init() {
        this.showLoading(true);

        try {
            await this.loadEnhancedData();
            this.loadUserProgress();
            this.setupEventListeners();
            this.initializeTabs();
            this.updateDashboard();
            this.registerServiceWorker();
        } catch (error) {
            console.error('Initialization failed:', error);
            this.showError('Failed to load the comprehensive learning system.');
        } finally {
            this.showLoading(false);
        }
    }

    // ========== DATA LOADING ==========
    async loadEnhancedData() {
        try {
            const response = await fetch('./data/enhanced-vocabulary.json');
            if (!response.ok) throw new Error('Failed to load enhanced data');

            const data = await response.json();
            this.vocabulary = data.words;
            this.listeningContent = data.listeningContent || [];
            this.shadowingSentences = data.shadowingSentences || [];
            this.languageIslands = data.languageIslands || {};
            this.config = { ...this.config, ...data.learningConfig };

            console.log(`Loaded comprehensive system:`, {
                vocabulary: this.vocabulary.length,
                listening: this.listeningContent.length,
                shadowing: this.shadowingSentences.length,
                islands: Object.keys(this.languageIslands).length
            });
        } catch (error) {
            console.error('Error loading enhanced data:', error);
            // Fallback to original vocabulary
            await this.loadFallbackVocabulary();
        }
    }

    async loadFallbackVocabulary() {
        try {
            const response = await fetch('./data/vocabulary.json');
            if (response.ok) {
                const data = await response.json();
                this.vocabulary = data.words || [];
            }
        } catch (error) {
            console.error('Fallback loading failed:', error);
        }
    }

    loadUserProgress() {
        // Load existing progress
        const savedProgress = localStorage.getItem('norwegianVocabProgress');
        this.userProgress = savedProgress ? JSON.parse(savedProgress) : {};

        // Load daily routine state
        const savedRoutine = localStorage.getItem('dailyRoutineState');
        if (savedRoutine) {
            const saved = JSON.parse(savedRoutine);
            const today = new Date().toDateString();
            if (saved.date === today) {
                this.dailyRoutineState = { ...this.dailyRoutineState, ...saved.state };
            }
        }

        // Initialize progress for new words
        this.vocabulary.forEach(word => {
            if (!this.userProgress[word.id]) {
                this.userProgress[word.id] = {
                    rating: 0,
                    masteryLevel: 1, // 1-4: recognition, recall, production, fluent
                    reviewCount: 0,
                    lastReviewed: null,
                    nextReview: new Date().toISOString(),
                    consecutiveCorrect: 0,
                    averageTime: 0,
                    totalTime: 0,
                    personalAssociation: '',
                    strengths: [],
                    weaknesses: []
                };
            }
        });

        this.saveUserProgress();
    }

    saveUserProgress() {
        localStorage.setItem('norwegianVocabProgress', JSON.stringify(this.userProgress));

        // Save daily routine state with date
        const routineData = {
            date: new Date().toDateString(),
            state: this.dailyRoutineState
        };
        localStorage.setItem('dailyRoutineState', JSON.stringify(routineData));
    }

    // ========== SMART WORD SELECTION ALGORITHM ==========
    selectDailyWords() {
        const now = new Date();

        // Get words due for review (spaced repetition)
        const dueWords = this.vocabulary.filter(word => {
            const progress = this.userProgress[word.id];
            const nextReview = new Date(progress.nextReview);
            return nextReview <= now;
        });

        // Separate into categories
        const newWords = dueWords.filter(word => this.userProgress[word.id].reviewCount === 0);
        const reviewWords = dueWords.filter(word =>
            this.userProgress[word.id].reviewCount > 0 &&
            this.userProgress[word.id].masteryLevel < 4
        );
        const challengeWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].masteryLevel === 1 &&
            this.userProgress[word.id].reviewCount > 3
        );

        // Smart selection algorithm
        const selectedWords = [];

        // Add new words (prioritize by frequency and difficulty)
        const sortedNewWords = newWords
            .sort((a, b) => (b.frequency || 1) - (a.frequency || 1))
            .sort((a, b) => (a.difficulty || 3) - (b.difficulty || 3));
        selectedWords.push(...sortedNewWords.slice(0, this.config.newWordsDaily));

        // Add review words (prioritize by lowest mastery level and longest time since review)
        const sortedReviewWords = reviewWords
            .sort((a, b) => {
                const progressA = this.userProgress[a.id];
                const progressB = this.userProgress[b.id];

                if (progressA.masteryLevel !== progressB.masteryLevel) {
                    return progressA.masteryLevel - progressB.masteryLevel;
                }

                const timeA = progressA.lastReviewed ? new Date(progressA.lastReviewed) : new Date(0);
                const timeB = progressB.lastReviewed ? new Date(progressB.lastReviewed) : new Date(0);
                return timeA - timeB;
            });
        selectedWords.push(...sortedReviewWords.slice(0, this.config.reviewWordsDaily));

        // Add challenge words (words that need extra attention)
        const sortedChallengeWords = challengeWords
            .sort((a, b) => this.userProgress[a.id].consecutiveCorrect - this.userProgress[b.id].consecutiveCorrect);
        selectedWords.push(...sortedChallengeWords.slice(0, this.config.challengeWordsDaily));

        return selectedWords.slice(0, this.config.dailyWordTarget);
    }

    // ========== SPACED REPETITION ALGORITHM ==========
    calculateNextReviewDate(masteryLevel, consecutiveCorrect = 0, previousInterval = 1) {
        const now = new Date();

        // Base intervals for each mastery level (in days)
        const baseIntervals = {
            1: 1,    // Recognition: 1 day
            2: 3,    // Recall: 3 days
            3: 7,    // Production: 1 week
            4: 21    // Fluent: 3 weeks
        };

        let interval = baseIntervals[masteryLevel] || 1;

        // Increase interval based on consecutive correct answers
        if (consecutiveCorrect > 0) {
            interval = Math.min(interval * Math.pow(1.3, consecutiveCorrect), 90);
        }

        // Add randomization (±15%) to prevent clustering
        const randomFactor = 0.85 + (Math.random() * 0.3);
        const finalInterval = Math.round(interval * randomFactor);

        const nextReview = new Date(now.getTime() + (finalInterval * 24 * 60 * 60 * 1000));
        return nextReview.toISOString();
    }

    // ========== DAILY ROUTINE DASHBOARD ==========
    updateDashboard() {
        this.updateRoutineProgress();
        this.updateFluencyMetrics();
        this.updateProgressCircle();
    }

    updateRoutineProgress() {
        const steps = ['vocabulary', 'listening', 'shadowing', 'islands'];

        steps.forEach(step => {
            const stepElement = document.querySelector(`[data-step="${step}"]`);
            const checkbox = document.getElementById(`step-${step}`);
            const statElement = stepElement?.querySelector('.stat');

            if (stepElement && checkbox) {
                const state = this.dailyRoutineState[step];
                checkbox.checked = state.completed;

                if (state.completed) {
                    stepElement.classList.add('completed');
                } else {
                    stepElement.classList.remove('completed');
                }

                // Update progress display
                if (statElement) {
                    switch(step) {
                        case 'vocabulary':
                            statElement.textContent = `${state.progress}/${this.config.dailyWordTarget} words`;
                            break;
                        case 'listening':
                            statElement.textContent = `${state.timeSpent}/${this.config.listeningTimeTarget} minutes`;
                            break;
                        case 'shadowing':
                            statElement.textContent = `${state.progress}/${this.config.shadowingSentenceTarget} sentences`;
                            break;
                        case 'islands':
                            statElement.textContent = `${state.progress}/1 script`;
                            break;
                    }
                }
            }
        });
    }

    updateFluencyMetrics() {
        // Calculate comprehensive metrics
        const totalWords = this.vocabulary.length;
        const masteredWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].masteryLevel >= 3
        ).length;

        const listeningHours = this.getTotalListeningHours();
        const conversationReadiness = this.calculateConversationReadiness();
        const estimatedFluencyDate = this.calculateFluencyDate();

        // Update display
        this.updateElement('words-learned', masteredWords);
        this.updateElement('listening-hours', listeningHours.toFixed(1));
        this.updateElement('conversation-readiness', conversationReadiness);
        this.updateElement('estimated-fluency', estimatedFluencyDate);
    }

    updateProgressCircle() {
        const completedSteps = Object.values(this.dailyRoutineState)
            .filter(step => step.completed).length;
        const totalSteps = 4;
        const percentage = (completedSteps / totalSteps) * 100;

        const circle = document.getElementById('progress-circle');
        const percentageElement = document.querySelector('.progress-percentage');

        if (circle && percentageElement) {
            const circumference = 2 * Math.PI * 54; // radius = 54
            const offset = circumference - (percentage / 100) * circumference;

            circle.style.strokeDashoffset = offset;
            percentageElement.textContent = `${Math.round(percentage)}%`;
        }
    }

    // ========== VOCABULARY SYSTEM ==========
    startVocabularySession() {
        const dailyWords = this.selectDailyWords();

        if (dailyWords.length === 0) {
            this.showNotification('Great! You\'ve completed all vocabulary for today!', 'success');
            this.dailyRoutineState.vocabulary.completed = true;
            this.saveUserProgress();
            this.updateDashboard();
            return;
        }

        this.currentSession = {
            type: 'vocabulary',
            startTime: new Date(),
            data: dailyWords,
            index: 0
        };

        this.showVocabularyCard();
        this.updateVocabularyProgress();
    }

    showVocabularyCard() {
        const { data, index } = this.currentSession;
        const word = data[index];

        if (!word) {
            this.completeVocabularySession();
            return;
        }

        const progress = this.userProgress[word.id];

        // Hide start screen, show card
        document.getElementById('vocabulary-start').style.display = 'none';
        document.getElementById('enhanced-word-card').style.display = 'block';

        // Update card content
        this.updateElement('current-word-num', index + 1);
        this.updateElement('total-word-count', data.length);
        this.updateElement('word-category', word.category);
        this.updateElement('word-english', word.english);
        this.updateElement('word-norwegian', word.norwegian);
        this.updateElement('word-pronunciation', word.pronunciation || '');

        // Update associations
        if (word.associations) {
            this.updateElement('phonetic-association', word.associations.phonetic || '');
            this.updateElement('visual-association', word.associations.visual || '');
            this.updateElement('story-association', word.associations.story || '');
        }

        // Update personal association
        const personalAssociation = document.getElementById('personal-association');
        if (personalAssociation) {
            personalAssociation.value = progress.personalAssociation || '';
        }

        // Update example sentences
        this.updateExampleSentences(word.exampleSentences || []);

        // Update mastery indicator
        this.updateMasteryIndicator(progress.masteryLevel);

        // Add text-to-speech buttons
        setTimeout(() => {
            const norwegianElement = document.getElementById('word-norwegian');
            if (norwegianElement && this.synth) {
                this.addSpeakButtonToElement(norwegianElement, 'speak-word-btn');
            }
        }, 100);

        // Update progress bar
        this.updateVocabularyProgress();
    }

    updateExampleSentences(sentences) {
        const container = document.getElementById('sentence-list');
        if (!container) return;

        container.innerHTML = sentences.map(sentence => `
            <div class="example-sentence">
                <div class="norwegian-example">${sentence.norwegian}</div>
                <div class="english-example">${sentence.english}</div>
                <button class="play-audio" data-audio="${sentence.audioUrl || ''}">🔊</button>
            </div>
        `).join('');
    }

    updateMasteryIndicator(level) {
        const indicator = document.getElementById('mastery-level');
        if (!indicator) return;

        const levels = {
            1: { name: 'Recognition', color: '#ff3838' },
            2: { name: 'Recall', color: '#feca57' },
            3: { name: 'Production', color: '#48dbfb' },
            4: { name: 'Fluent', color: '#0be881' }
        };

        const levelData = levels[level] || levels[1];
        indicator.textContent = levelData.name;
        indicator.style.color = levelData.color;
    }

    updateVocabularyProgress() {
        const { data, index } = this.currentSession;
        const percentage = data.length > 0 ? ((index + 1) / data.length) * 100 : 0;

        const progressFill = document.getElementById('vocabulary-progress');
        if (progressFill) {
            progressFill.style.width = `${percentage}%`;
        }
    }

    rateWordMastery(level) {
        const { data, index } = this.currentSession;
        const word = data[index];
        const progress = this.userProgress[word.id];
        const wordStartTime = this.currentWordTime || new Date();
        const timeSpent = new Date() - wordStartTime;

        // Update progress with new mastery system
        progress.masteryLevel = level;
        progress.reviewCount++;
        progress.lastReviewed = new Date().toISOString();
        progress.nextReview = this.calculateNextReviewDate(level, progress.consecutiveCorrect);
        progress.totalTime += timeSpent;
        progress.averageTime = progress.totalTime / progress.reviewCount;

        // Update consecutive correct count
        if (level >= 3) {
            progress.consecutiveCorrect++;
        } else {
            progress.consecutiveCorrect = 0;
        }

        // Save personal association if provided
        const personalInput = document.getElementById('personal-association');
        if (personalInput && personalInput.value.trim()) {
            progress.personalAssociation = personalInput.value.trim();
        }

        // Update session state
        this.dailyRoutineState.vocabulary.progress = index + 1;
        this.saveUserProgress();

        this.nextVocabularyWord();
    }

    nextVocabularyWord() {
        this.currentSession.index++;
        this.currentWordTime = new Date();
        this.showVocabularyCard();
    }

    completeVocabularySession() {
        const timeSpent = this.currentSession.startTime ?
            Math.round((new Date() - this.currentSession.startTime) / 1000 / 60) : 0;

        this.dailyRoutineState.vocabulary.completed = true;
        this.dailyRoutineState.vocabulary.timeSpent = timeSpent;

        // Hide card, show completion
        document.getElementById('enhanced-word-card').style.display = 'none';
        document.getElementById('vocabulary-complete').style.display = 'block';

        // Update completion stats
        this.updateElement('words-studied', this.currentSession.data.length);
        this.updateElement('session-time', `${timeSpent}m`);

        this.saveUserProgress();
        this.updateDashboard();

        this.showNotification('Vocabulary session complete! 🎉', 'success');
    }

    // ========== LISTENING HUB ==========
    startListeningTimer() {
        const timerDisplay = document.getElementById('listening-timer');
        let timeRemaining = this.config.listeningTimeTarget * 60; // Convert to seconds

        this.timers.listening = setInterval(() => {
            const minutes = Math.floor(timeRemaining / 60);
            const seconds = timeRemaining % 60;

            if (timerDisplay) {
                timerDisplay.textContent = `${minutes}:${seconds.toString().padStart(2, '0')}`;
            }

            // Update progress
            const elapsed = (this.config.listeningTimeTarget * 60) - timeRemaining;
            const progressMinutes = Math.floor(elapsed / 60);
            this.dailyRoutineState.listening.timeSpent = progressMinutes;
            this.updateListeningProgress();

            timeRemaining--;

            if (timeRemaining < 0) {
                this.completeListeningSession();
            }
        }, 1000);
    }

    updateListeningProgress() {
        const spent = this.dailyRoutineState.listening.timeSpent;
        const target = this.config.listeningTimeTarget;
        const percentage = (spent / target) * 100;

        const progressFill = document.getElementById('listening-progress');
        const timeSpentDisplay = document.querySelector('.time-spent');

        if (progressFill) {
            progressFill.style.width = `${Math.min(percentage, 100)}%`;
        }

        if (timeSpentDisplay) {
            timeSpentDisplay.textContent = `${spent} min / ${target} min`;
        }
    }

    completeListeningSession() {
        if (this.timers.listening) {
            clearInterval(this.timers.listening);
            this.timers.listening = null;
        }

        this.dailyRoutineState.listening.completed = true;
        this.saveUserProgress();
        this.updateDashboard();

        this.showNotification('Listening goal achieved! 🎧', 'success');
    }

    // ========== UTILITY FUNCTIONS ==========
    updateElement(id, content) {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = content;
        }
    }

    getTotalListeningHours() {
        const dailyStats = JSON.parse(localStorage.getItem('dailyStats') || '{}');
        let totalMinutes = 0;

        Object.values(dailyStats).forEach(day => {
            totalMinutes += day.listeningTime || 0;
        });

        return totalMinutes / 60;
    }

    calculateConversationReadiness() {
        const masteredWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].masteryLevel >= 3
        ).length;

        const listeningHours = this.getTotalListeningHours();
        const completedIslands = Object.keys(this.languageIslands).length;

        // Weighted calculation
        const wordReadiness = Math.min((masteredWords / 1000) * 40, 40);
        const listeningReadiness = Math.min((listeningHours / 50) * 30, 30);
        const islandReadiness = Math.min(completedIslands * 10, 30);

        return Math.round(wordReadiness + listeningReadiness + islandReadiness);
    }

    calculateFluencyDate() {
        const masteredWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].masteryLevel >= 3
        ).length;

        const wordsPerMonth = 900; // Conservative estimate
        const wordsRemaining = Math.max(10000 - masteredWords, 0);
        const monthsRemaining = Math.ceil(wordsRemaining / wordsPerMonth);

        const fluencyDate = new Date();
        fluencyDate.setMonth(fluencyDate.getMonth() + monthsRemaining);

        return fluencyDate.toLocaleDateString('en-US', {
            month: 'short',
            year: 'numeric'
        });
    }

    // ========== EVENT LISTENERS ==========
    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-tab').forEach(tab => {
            tab.addEventListener('click', (e) => this.switchTab(e.target.dataset.tab));
        });

        // Daily routine step buttons
        document.querySelectorAll('.step-start-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const tab = e.target.dataset.tab;
                this.switchTab(tab);
            });
        });

        // Vocabulary system
        document.getElementById('start-vocabulary')?.addEventListener('click',
            () => this.startVocabularySession());

        document.querySelectorAll('.mastery-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const level = parseInt(e.currentTarget.dataset.level);
                this.rateWordMastery(level);
            });
        });

        // Listening system
        document.getElementById('timer-start')?.addEventListener('click',
            () => this.startListeningTimer());

        document.getElementById('timer-pause')?.addEventListener('click',
            () => this.pauseListeningTimer());

        document.getElementById('timer-reset')?.addEventListener('click',
            () => this.resetListeningTimer());

        // Theme toggle
        document.getElementById('theme-toggle')?.addEventListener('click',
            () => this.toggleTheme());

        // Add more event listeners for other systems...
    }

    initializeTabs() {
        this.switchTab('dashboard');
    }

    switchTab(tabName) {
        // Update nav tabs
        document.querySelectorAll('.nav-tab').forEach(tab => {
            tab.classList.toggle('active', tab.dataset.tab === tabName);
        });

        // Update tab content
        document.querySelectorAll('.tab-content').forEach(content => {
            content.classList.toggle('active', content.id === `${tabName}-tab`);
        });

        // Initialize tab-specific content
        switch(tabName) {
            case 'dashboard':
                this.updateDashboard();
                break;
            case 'vocabulary':
                // Initialize vocabulary interface
                break;
            case 'listening':
                this.updateListeningProgress();
                break;
            case 'shadowing':
                // Initialize shadowing interface
                break;
            case 'islands':
                // Initialize language islands interface
                break;
            case 'progress':
                setTimeout(() => this.updateCharts(), 100);
                break;
        }
    }

    // ========== TEXT-TO-SPEECH SYSTEM ==========
    initializeTextToSpeech() {
        if (!('speechSynthesis' in window)) {
            console.warn('Text-to-speech not supported in this browser');
            return;
        }

        this.synth = window.speechSynthesis;
        this.norwegianVoice = null;
        
        const loadVoices = () => {
            const voices = this.synth.getVoices();
            
            // Look for Norwegian voices
            this.norwegianVoice = voices.find(voice => 
                voice.lang.startsWith('nb') || 
                voice.lang.startsWith('nn') || 
                voice.lang.startsWith('no')
            );

            // Fallback to English UK voice for similar pronunciation
            if (!this.norwegianVoice) {
                this.norwegianVoice = voices.find(voice => 
                    voice.lang.startsWith('en') && voice.name.includes('UK')
                ) || voices.find(voice => voice.lang.startsWith('en'));
            }
        };

        if (this.synth.getVoices().length) {
            loadVoices();
        } else {
            this.synth.addEventListener('voiceschanged', loadVoices);
        }
    }

    speakText(text, options = {}) {
        if (!text || !this.synth) return;

        this.synth.cancel();
        const utterance = new SpeechSynthesisUtterance(text);
        
        if (this.norwegianVoice) {
            utterance.voice = this.norwegianVoice;
        }
        
        utterance.rate = options.rate || 0.8;
        utterance.pitch = options.pitch || 1.0;
        utterance.volume = options.volume || 1.0;

        if (options.onEnd) utterance.onend = options.onEnd;
        if (options.onError) utterance.onerror = options.onError;

        this.synth.speak(utterance);
    }

    addSpeakButtonToElement(textElement, buttonClass = 'speak-btn') {
        if (!textElement || textElement.querySelector('.' + buttonClass)) return;

        const speakBtn = document.createElement('button');
        speakBtn.className = `${buttonClass} icon-btn`;
        speakBtn.innerHTML = '🔊';
        speakBtn.title = 'Pronounce';
        speakBtn.style.cssText = 'margin-left: 8px; padding: 4px 8px; border: none; background: #f0f0f0; border-radius: 4px; cursor: pointer;';
        
        speakBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            const text = textElement.textContent.trim();
            if (text) {
                speakBtn.innerHTML = '⏸️';
                this.speakText(text, {
                    rate: 0.7,
                    onEnd: () => speakBtn.innerHTML = '🔊',
                    onError: () => speakBtn.innerHTML = '🔊'
                });
            }
        });
        
        textElement.appendChild(speakBtn);
    }

    // ========== UTILITY METHODS ==========
    showLoading(show) {
        const loading = document.getElementById('loading');
        if (loading) {
            loading.style.display = show ? 'flex' : 'none';
        }
    }

    showError(message) {
        this.showNotification(message, 'error');
    }

    showNotification(message, type = 'info') {
        // Create notification element if it doesn't exist
        let notification = document.getElementById('notification');
        if (!notification) {
            notification = document.createElement('div');
            notification.id = 'notification';
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                padding: 1rem 1.5rem;
                border-radius: 0.5rem;
                color: white;
                font-weight: 600;
                z-index: 10000;
                opacity: 0;
                transform: translateX(100%);
                transition: all 0.3s ease-in-out;
                max-width: 300px;
            `;
            document.body.appendChild(notification);
        }

        // Set colors based on type
        const colors = {
            success: '#10ac84',
            error: '#ff3838',
            warning: '#feca57',
            info: '#54a0ff'
        };

        notification.style.backgroundColor = colors[type] || colors.info;
        notification.textContent = message;

        // Show notification
        notification.style.opacity = '1';
        notification.style.transform = 'translateX(0)';

        // Hide after 4 seconds
        setTimeout(() => {
            notification.style.opacity = '0';
            notification.style.transform = 'translateX(100%)';
        }, 4000);
    }

    toggleTheme() {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

        document.documentElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);

        const themeIcon = document.getElementById('theme-icon');
        if (themeIcon) {
            themeIcon.textContent = newTheme === 'dark' ? '☀️' : '🌙';
        }
    }

    // PWA Features
    async registerServiceWorker() {
        if ('serviceWorker' in navigator) {
            try {
                await navigator.serviceWorker.register('./sw.js');
                console.log('Service Worker registered successfully');
            } catch (error) {
                console.log('Service Worker registration failed:', error);
            }
        }
    }

    updateCharts() {
        // Implement chart updates for progress tab
        this.updateMasteryChart();
        this.updateProgressChart();
    }

    updateMasteryChart() {
        const ctx = document.getElementById('mastery-chart');
        if (!ctx) return;

        const levels = [1, 2, 3, 4];
        const counts = levels.map(level =>
            this.vocabulary.filter(word =>
                this.userProgress[word.id].masteryLevel === level
            ).length
        );

        // Add unlearned words (0 reviews)
        const unlearned = this.vocabulary.filter(word =>
            this.userProgress[word.id].reviewCount === 0
        ).length;

        if (this.charts?.mastery) {
            this.charts.mastery.destroy();
        }

        this.charts = this.charts || {};
        this.charts.mastery = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Unlearned', 'Recognition', 'Recall', 'Production', 'Fluent'],
                datasets: [{
                    data: [unlearned, ...counts],
                    backgroundColor: [
                        '#e9ecef',
                        '#ff3838',
                        '#feca57',
                        '#48dbfb',
                        '#0be881'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    updateProgressChart() {
        const ctx = document.getElementById('progress-chart');
        if (!ctx) return;

        const dailyStats = JSON.parse(localStorage.getItem('dailyStats') || '{}');
        const last7Days = [];
        const wordsStudied = [];

        for (let i = 6; i >= 0; i--) {
            const date = new Date();
            date.setDate(date.getDate() - i);
            const dateStr = date.toDateString();

            last7Days.push(date.toLocaleDateString('en-US', { weekday: 'short' }));
            wordsStudied.push(dailyStats[dateStr] ? dailyStats[dateStr].wordsStudied : 0);
        }

        if (this.charts?.progress) {
            this.charts.progress.destroy();
        }

        this.charts = this.charts || {};
        this.charts.progress = new Chart(ctx, {
            type: 'line',
            data: {
                labels: last7Days,
                datasets: [{
                    label: 'Words Studied',
                    data: wordsStudied,
                    borderColor: '#e30613',
                    backgroundColor: 'rgba(227, 6, 19, 0.1)',
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            stepSize: 1
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }
}

// Initialize the comprehensive learning system
document.addEventListener('DOMContentLoaded', () => {
    // Set theme from localStorage
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    const themeIcon = document.getElementById('theme-icon');
    if (themeIcon) {
        themeIcon.textContent = savedTheme === 'dark' ? '☀️' : '🌙';
    }

    // Initialize the comprehensive learning system
    window.languageLearner = new ComprehensiveLanguageLearner();
});

// Handle install prompt for PWA
let deferredPrompt;

window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    console.log('Norwegian Learning System can be installed');
});

window.addEventListener('appinstalled', () => {
    console.log('Norwegian Learning System was installed');
    deferredPrompt = null;
});