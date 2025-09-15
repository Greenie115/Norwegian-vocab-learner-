// Norwegian Vocabulary Learner - Main JavaScript
class NorwegianVocabApp {
    constructor() {
        this.vocabulary = [];
        this.userProgress = {};
        this.currentSession = [];
        this.currentWordIndex = 0;
        this.sessionStartTime = null;
        this.sessionStats = { wordsStudied: 0, timeSpent: 0 };
        this.searchDebounceTimer = null;
        this.charts = {};

        this.init();
    }

    async init() {
        this.showLoading(true);

        try {
            await this.loadVocabulary();
            this.loadUserProgress();
            this.setupEventListeners();
            this.initializeTabs();
            this.updateUI();
            this.registerServiceWorker();
        } catch (error) {
            console.error('Initialization failed:', error);
            this.showError('Failed to load the application. Please refresh the page.');
        } finally {
            this.showLoading(false);
        }
    }

    // Data Loading and Management
    async loadVocabulary() {
        try {
            const response = await fetch('./data/vocabulary.json');
            if (!response.ok) throw new Error('Failed to load vocabulary');

            const data = await response.json();
            this.vocabulary = data.words;
            this.categories = data.categories;

            // Populate category filters
            this.populateCategorySelects();

            console.log(`Loaded ${this.vocabulary.length} words`);
        } catch (error) {
            console.error('Error loading vocabulary:', error);
            throw error;
        }
    }

    populateCategorySelects() {
        const categoryFilter = document.getElementById('category-filter');
        const categoryInput = document.getElementById('category-input');

        this.categories.forEach(category => {
            const option1 = new Option(
                category.charAt(0).toUpperCase() + category.slice(1),
                category
            );
            const option2 = option1.cloneNode(true);

            categoryFilter.appendChild(option1);
            categoryInput.appendChild(option2);
        });
    }

    loadUserProgress() {
        const saved = localStorage.getItem('norwegianVocabProgress');
        this.userProgress = saved ? JSON.parse(saved) : {};

        // Initialize progress for new words
        this.vocabulary.forEach(word => {
            if (!this.userProgress[word.id]) {
                this.userProgress[word.id] = {
                    rating: 0,
                    reviewCount: 0,
                    lastReviewed: null,
                    nextReview: new Date().toISOString(),
                    consecutiveCorrect: 0,
                    averageTime: 0,
                    totalTime: 0
                };
            }
        });

        this.saveUserProgress();
    }

    saveUserProgress() {
        localStorage.setItem('norwegianVocabProgress', JSON.stringify(this.userProgress));
    }

    // Spaced Repetition Algorithm
    calculateNextReviewDate(rating, currentStreak = 0) {
        const now = new Date();
        const intervals = {
            1: 1,      // 1 day - don't know
            2: 2,      // 2 days - hard to remember
            3: 4,      // 4 days - okay
            4: 7,      // 1 week - easy
            5: 14      // 2 weeks - perfect
        };

        let baseInterval = intervals[rating] || 1;

        // Increase interval based on consecutive correct answers
        if (rating >= 4 && currentStreak > 0) {
            baseInterval = Math.min(baseInterval * Math.pow(1.5, currentStreak), 90);
        }

        // Add some randomization (±20%)
        const randomFactor = 0.8 + (Math.random() * 0.4);
        const finalInterval = Math.round(baseInterval * randomFactor);

        const nextReview = new Date(now.getTime() + (finalInterval * 24 * 60 * 60 * 1000));
        return nextReview.toISOString();
    }

    getDailyWords() {
        const now = new Date();
        const todayStr = now.toDateString();

        // Get words due for review
        const dueWords = this.vocabulary.filter(word => {
            const progress = this.userProgress[word.id];
            const nextReview = new Date(progress.nextReview);
            return nextReview <= now;
        });

        // Sort by priority (lower ratings first, then by due date)
        dueWords.sort((a, b) => {
            const progressA = this.userProgress[a.id];
            const progressB = this.userProgress[b.id];

            if (progressA.rating !== progressB.rating) {
                return progressA.rating - progressB.rating;
            }

            return new Date(progressA.nextReview) - new Date(progressB.nextReview);
        });

        // Limit to 30 words per day
        return dueWords.slice(0, 30);
    }

    getNewWords() {
        return this.vocabulary.filter(word => {
            const progress = this.userProgress[word.id];
            return progress.reviewCount === 0;
        });
    }

    getReviewWords() {
        return this.vocabulary.filter(word => {
            const progress = this.userProgress[word.id];
            return progress.reviewCount > 0;
        });
    }

    // Session Management
    startStudySession() {
        this.currentSession = this.getDailyWords();
        this.currentWordIndex = 0;
        this.sessionStartTime = new Date();
        this.sessionStats = { wordsStudied: 0, timeSpent: 0 };

        if (this.currentSession.length === 0) {
            this.showSessionComplete();
            return;
        }

        this.showCurrentWord();
        this.updateSessionUI();
    }

    showCurrentWord() {
        if (this.currentWordIndex >= this.currentSession.length) {
            this.showSessionComplete();
            return;
        }

        const word = this.currentSession[this.currentWordIndex];
        const wordCard = document.getElementById('word-card');
        const studyStart = document.getElementById('study-start');

        // Update card content
        document.getElementById('card-category').textContent = word.category;
        document.getElementById('card-category-back').textContent = word.category;
        document.getElementById('card-english').textContent = word.english;
        document.getElementById('card-norwegian').textContent = word.norwegian;
        document.getElementById('card-association').textContent = word.association;

        // Reset card state
        wordCard.classList.remove('flipped');

        // Show card, hide start screen
        studyStart.style.display = 'none';
        wordCard.style.display = 'block';

        this.updateSessionUI();
    }

    rateWord(rating) {
        const word = this.currentSession[this.currentWordIndex];
        const progress = this.userProgress[word.id];
        const wordStartTime = this.currentWordTime || new Date();
        const timeSpent = new Date() - wordStartTime;

        // Update progress
        progress.rating = rating;
        progress.reviewCount++;
        progress.lastReviewed = new Date().toISOString();
        progress.nextReview = this.calculateNextReviewDate(rating, progress.consecutiveCorrect);
        progress.totalTime += timeSpent;
        progress.averageTime = progress.totalTime / progress.reviewCount;

        if (rating >= 4) {
            progress.consecutiveCorrect++;
        } else {
            progress.consecutiveCorrect = 0;
        }

        // Update session stats
        this.sessionStats.wordsStudied++;

        this.saveUserProgress();
        this.nextWord();
    }

    nextWord() {
        this.currentWordIndex++;
        this.currentWordTime = new Date();

        if (this.currentWordIndex >= this.currentSession.length) {
            this.showSessionComplete();
        } else {
            this.showCurrentWord();
        }
    }

    showSessionComplete() {
        const wordCard = document.getElementById('word-card');
        const studyComplete = document.getElementById('study-complete');
        const studyStart = document.getElementById('study-start');

        // Calculate session stats
        if (this.sessionStartTime) {
            this.sessionStats.timeSpent = Math.round((new Date() - this.sessionStartTime) / 1000 / 60);
        }

        // Update completion UI
        document.getElementById('session-words').textContent = this.sessionStats.wordsStudied;
        document.getElementById('session-time').textContent = `${this.sessionStats.timeSpent}m`;

        // Show completion screen
        wordCard.style.display = 'none';
        studyStart.style.display = 'none';
        studyComplete.style.display = 'block';

        // Update daily stats and streak
        this.updateDailyProgress();
        this.updateUI();
    }

    updateDailyProgress() {
        const today = new Date().toDateString();
        const dailyStats = JSON.parse(localStorage.getItem('dailyStats') || '{}');

        if (!dailyStats[today]) {
            dailyStats[today] = { wordsStudied: 0, timeSpent: 0 };
        }

        dailyStats[today].wordsStudied += this.sessionStats.wordsStudied;
        dailyStats[today].timeSpent += this.sessionStats.timeSpent;

        localStorage.setItem('dailyStats', JSON.stringify(dailyStats));
        this.updateStreak();
    }

    updateStreak() {
        const dailyStats = JSON.parse(localStorage.getItem('dailyStats') || '{}');
        const today = new Date();
        let streak = 0;

        for (let i = 0; i < 365; i++) {
            const date = new Date(today.getTime() - (i * 24 * 60 * 60 * 1000));
            const dateStr = date.toDateString();

            if (dailyStats[dateStr] && dailyStats[dateStr].wordsStudied > 0) {
                streak++;
            } else if (i > 0) {
                break;
            }
        }

        localStorage.setItem('currentStreak', streak.toString());
        document.getElementById('streak-number').textContent = streak;
        document.getElementById('current-streak').textContent = streak;
    }

    // UI Updates
    updateUI() {
        this.updateDailySummary();
        this.updateProgressStats();
        this.updateVocabularyList();
        this.updateStreak();
    }

    updateDailySummary() {
        const dailyWords = this.getDailyWords();
        const newWords = this.getNewWords();
        const reviewWords = dailyWords.filter(word => this.userProgress[word.id].reviewCount > 0);

        document.getElementById('daily-new').textContent = Math.min(newWords.length, 10);
        document.getElementById('daily-review').textContent = reviewWords.length;
        document.getElementById('daily-completed').textContent = this.sessionStats.wordsStudied;
        document.getElementById('words-remaining').textContent = dailyWords.length;
    }

    updateProgressStats() {
        const totalWords = this.vocabulary.length;
        const learnedWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].reviewCount > 0
        ).length;
        const masteredWords = this.vocabulary.filter(word =>
            this.userProgress[word.id].rating >= 4
        ).length;

        document.getElementById('total-words').textContent = totalWords;
        document.getElementById('learned-words').textContent = learnedWords;
        document.getElementById('mastered-words').textContent = masteredWords;

        this.updateCharts();
    }

    updateCharts() {
        this.updateMasteryChart();
        this.updateProgressChart();
    }

    updateMasteryChart() {
        const ctx = document.getElementById('mastery-chart');
        if (!ctx) return;

        const ratings = [0, 1, 2, 3, 4, 5];
        const counts = ratings.map(rating =>
            this.vocabulary.filter(word =>
                this.userProgress[word.id].rating === rating
            ).length
        );

        if (this.charts.mastery) {
            this.charts.mastery.destroy();
        }

        this.charts.mastery = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Not Rated', '1 Star', '2 Stars', '3 Stars', '4 Stars', '5 Stars'],
                datasets: [{
                    data: counts,
                    backgroundColor: [
                        '#e9ecef',
                        '#ff3838',
                        '#feca57',
                        '#48dbfb',
                        '#0be881',
                        '#ffd700'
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

        if (this.charts.progress) {
            this.charts.progress.destroy();
        }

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

    updateVocabularyList() {
        const container = document.getElementById('vocabulary-list');
        const searchTerm = document.getElementById('search-input').value.toLowerCase();
        const categoryFilter = document.getElementById('category-filter').value;
        const ratingFilter = document.getElementById('rating-filter').value;

        let filteredWords = this.vocabulary.filter(word => {
            const progress = this.userProgress[word.id];

            const matchesSearch = !searchTerm ||
                word.english.toLowerCase().includes(searchTerm) ||
                word.norwegian.toLowerCase().includes(searchTerm) ||
                word.association.toLowerCase().includes(searchTerm);

            const matchesCategory = !categoryFilter || word.category === categoryFilter;

            const matchesRating = !ratingFilter ||
                (ratingFilter === '0' ? progress.rating === 0 : progress.rating.toString() === ratingFilter);

            return matchesSearch && matchesCategory && matchesRating;
        });

        // Sort by rating (lowest first) then by English word
        filteredWords.sort((a, b) => {
            const ratingA = this.userProgress[a.id].rating;
            const ratingB = this.userProgress[b.id].rating;

            if (ratingA !== ratingB) {
                return ratingA - ratingB;
            }

            return a.english.localeCompare(b.english);
        });

        container.innerHTML = filteredWords.map(word => this.createVocabularyItem(word)).join('');
    }

    createVocabularyItem(word) {
        const progress = this.userProgress[word.id];
        const stars = Array.from({ length: 5 }, (_, i) =>
            `<span class="star ${i < progress.rating ? 'filled' : ''}">★</span>`
        ).join('');

        const lastReviewed = progress.lastReviewed
            ? new Date(progress.lastReviewed).toLocaleDateString()
            : 'Never';

        return `
            <div class="vocab-item">
                <div class="vocab-header">
                    <div class="vocab-english">${word.english}</div>
                    <div class="vocab-category">${word.category}</div>
                </div>
                <div class="vocab-norwegian">${word.norwegian}</div>
                <div class="vocab-association">${word.association}</div>
                <div class="vocab-stats">
                    <div class="vocab-rating">${stars}</div>
                    <div>Reviews: ${progress.reviewCount} | Last: ${lastReviewed}</div>
                </div>
            </div>
        `;
    }

    updateSessionUI() {
        const totalWords = this.currentSession.length;
        const currentIndex = this.currentWordIndex;

        // Update progress if there's a progress bar element
        const progressBar = document.querySelector('.session-progress');
        if (progressBar) {
            const percentage = totalWords > 0 ? (currentIndex / totalWords) * 100 : 0;
            progressBar.style.width = `${percentage}%`;
        }
    }

    // Event Listeners
    setupEventListeners() {
        // Theme toggle
        document.getElementById('theme-toggle').addEventListener('click', this.toggleTheme.bind(this));

        // Tab navigation
        document.querySelectorAll('.nav-tab').forEach(tab => {
            tab.addEventListener('click', (e) => this.switchTab(e.target.dataset.tab));
        });

        // Study session
        document.getElementById('start-studying').addEventListener('click', this.startStudySession.bind(this));
        document.getElementById('continue-studying').addEventListener('click', this.startStudySession.bind(this));

        // Word card
        const wordCard = document.getElementById('word-card');
        wordCard.addEventListener('click', this.flipCard.bind(this));

        // Rating buttons
        document.querySelectorAll('.rating-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                this.rateWord(parseInt(e.target.dataset.rating));
            });
        });

        // Search and filters
        document.getElementById('search-input').addEventListener('input', this.debounceSearch.bind(this));
        document.getElementById('search-btn').addEventListener('click', () => this.updateVocabularyList());
        document.getElementById('category-filter').addEventListener('change', () => this.updateVocabularyList());
        document.getElementById('rating-filter').addEventListener('change', () => this.updateVocabularyList());

        // Add word modal
        document.getElementById('add-word-btn').addEventListener('click', this.showAddWordModal.bind(this));
        document.getElementById('close-modal').addEventListener('click', this.hideAddWordModal.bind(this));
        document.getElementById('cancel-add').addEventListener('click', this.hideAddWordModal.bind(this));
        document.getElementById('add-word-form').addEventListener('submit', this.addNewWord.bind(this));

        // Progress actions
        document.getElementById('export-progress').addEventListener('click', this.exportProgress.bind(this));
        document.getElementById('import-progress').addEventListener('click', () => {
            document.getElementById('import-file').click();
        });
        document.getElementById('import-file').addEventListener('change', this.importProgress.bind(this));
        document.getElementById('reset-progress').addEventListener('click', this.resetProgress.bind(this));

        // Modal click outside to close
        document.getElementById('add-word-modal').addEventListener('click', (e) => {
            if (e.target.id === 'add-word-modal') {
                this.hideAddWordModal();
            }
        });

        // Keyboard shortcuts
        document.addEventListener('keydown', this.handleKeyboard.bind(this));
    }

    initializeTabs() {
        this.switchTab('today');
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

        // Update content based on tab
        if (tabName === 'vocabulary') {
            this.updateVocabularyList();
        } else if (tabName === 'progress') {
            setTimeout(() => this.updateCharts(), 100); // Allow DOM to update
        }
    }

    flipCard() {
        const wordCard = document.getElementById('word-card');
        wordCard.classList.toggle('flipped');
    }

    debounceSearch() {
        clearTimeout(this.searchDebounceTimer);
        this.searchDebounceTimer = setTimeout(() => {
            this.updateVocabularyList();
        }, 300);
    }

    toggleTheme() {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

        document.documentElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);

        const themeIcon = document.getElementById('theme-icon');
        themeIcon.textContent = newTheme === 'dark' ? '☀️' : '🌙';
    }

    // Modal Management
    showAddWordModal() {
        document.getElementById('add-word-modal').style.display = 'flex';
        document.getElementById('english-input').focus();
    }

    hideAddWordModal() {
        document.getElementById('add-word-modal').style.display = 'none';
        document.getElementById('add-word-form').reset();
    }

    addNewWord(e) {
        e.preventDefault();

        const formData = new FormData(e.target);
        const newWord = {
            id: Math.max(...this.vocabulary.map(w => w.id)) + 1,
            english: formData.get('english'),
            norwegian: formData.get('norwegian'),
            association: formData.get('association') || '',
            category: formData.get('category'),
            difficulty: parseInt(formData.get('difficulty')),
            frequency: 3 // Default frequency for custom words
        };

        this.vocabulary.push(newWord);
        this.userProgress[newWord.id] = {
            rating: 0,
            reviewCount: 0,
            lastReviewed: null,
            nextReview: new Date().toISOString(),
            consecutiveCorrect: 0,
            averageTime: 0,
            totalTime: 0
        };

        this.saveUserProgress();
        this.hideAddWordModal();
        this.updateUI();

        this.showNotification('Word added successfully!', 'success');
    }

    // Data Import/Export
    exportProgress() {
        const data = {
            progress: this.userProgress,
            dailyStats: JSON.parse(localStorage.getItem('dailyStats') || '{}'),
            customWords: this.vocabulary.filter(word => word.id > 1000), // Assuming custom words have ID > 1000
            exportDate: new Date().toISOString(),
            version: '1.0'
        };

        const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `norwegian-vocab-progress-${new Date().toISOString().split('T')[0]}.json`;
        a.click();

        URL.revokeObjectURL(url);
        this.showNotification('Progress exported successfully!', 'success');
    }

    importProgress(e) {
        const file = e.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = (event) => {
            try {
                const data = JSON.parse(event.target.result);

                if (data.progress) {
                    this.userProgress = { ...this.userProgress, ...data.progress };
                    this.saveUserProgress();
                }

                if (data.dailyStats) {
                    const currentStats = JSON.parse(localStorage.getItem('dailyStats') || '{}');
                    const mergedStats = { ...currentStats, ...data.dailyStats };
                    localStorage.setItem('dailyStats', JSON.stringify(mergedStats));
                }

                if (data.customWords) {
                    // Add custom words that don't already exist
                    data.customWords.forEach(word => {
                        if (!this.vocabulary.find(w => w.id === word.id)) {
                            this.vocabulary.push(word);
                        }
                    });
                }

                this.updateUI();
                this.showNotification('Progress imported successfully!', 'success');
            } catch (error) {
                console.error('Import failed:', error);
                this.showNotification('Failed to import progress. Please check the file format.', 'error');
            }
        };

        reader.readAsText(file);
        e.target.value = ''; // Reset file input
    }

    resetProgress() {
        if (!confirm('Are you sure you want to reset all progress? This action cannot be undone.')) {
            return;
        }

        localStorage.removeItem('norwegianVocabProgress');
        localStorage.removeItem('dailyStats');
        localStorage.removeItem('currentStreak');

        this.loadUserProgress();
        this.updateUI();

        this.showNotification('Progress reset successfully!', 'success');
    }

    // Keyboard Shortcuts
    handleKeyboard(e) {
        const activeTab = document.querySelector('.tab-content.active');

        // Only handle shortcuts on the today tab with visible word card
        if (!activeTab || activeTab.id !== 'today-tab') return;

        const wordCard = document.getElementById('word-card');
        if (wordCard.style.display === 'none') return;

        switch(e.key) {
            case ' ':
            case 'Enter':
                e.preventDefault();
                this.flipCard();
                break;
            case '1':
            case '2':
            case '3':
            case '4':
            case '5':
                if (wordCard.classList.contains('flipped')) {
                    e.preventDefault();
                    this.rateWord(parseInt(e.key));
                }
                break;
            case 'Escape':
                if (document.getElementById('add-word-modal').style.display === 'flex') {
                    this.hideAddWordModal();
                }
                break;
        }
    }

    // Utility Functions
    showLoading(show) {
        const loading = document.getElementById('loading');
        loading.style.display = show ? 'flex' : 'none';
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

        // Hide after 3 seconds
        setTimeout(() => {
            notification.style.opacity = '0';
            notification.style.transform = 'translateX(100%)';
        }, 3000);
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
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    // Set theme from localStorage
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    const themeIcon = document.getElementById('theme-icon');
    if (themeIcon) {
        themeIcon.textContent = savedTheme === 'dark' ? '☀️' : '🌙';
    }

    // Initialize the app
    window.vocabApp = new NorwegianVocabApp();
});

// Handle install prompt for PWA
let deferredPrompt;

window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;

    // Show install button or notification
    console.log('App can be installed');
});

window.addEventListener('appinstalled', () => {
    console.log('App was installed');
    deferredPrompt = null;
});