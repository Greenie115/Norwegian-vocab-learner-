# 🇳🇴 Norwegian Vocabulary Learner

A comprehensive Norwegian vocabulary learning website with intelligent spaced repetition, built with vanilla JavaScript and designed to be deployed on GitHub Pages.

![Norwegian Vocab Learner](https://img.shields.io/badge/Language-Norwegian-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)
![PWA](https://img.shields.io/badge/PWA-Enabled-green?style=for-the-badge)

## ✨ Features

### 🎯 Core Learning Features
- **Spaced Repetition Algorithm**: Words appear based on your ratings and time since last study
- **Daily Study Sessions**: 30 words per day optimized for your learning progress
- **Smart Rating System**: 1-5 star system that determines when you'll see words again
- **Memory Associations**: Each word includes helpful memory techniques
- **Progress Tracking**: Comprehensive statistics and streak tracking

### 🎨 User Experience
- **Norwegian Flag Theme**: Beautiful red, white, and blue color scheme
- **Responsive Design**: Perfect on desktop, tablet, and mobile devices
- **Flip Card Animation**: Interactive cards with smooth animations
- **Dark/Light Mode**: Toggle between themes for comfortable studying
- **Keyboard Shortcuts**: Study efficiently with keyboard navigation

### 📊 Progress & Analytics
- **Visual Charts**: See your learning progress with beautiful graphs
- **Mastery Distribution**: Track how many words you've mastered at each level
- **Weekly Progress**: View your daily study habits over time
- **Streak Tracking**: Maintain your daily study streaks
- **Export/Import**: Backup and restore your progress

### 🔧 Advanced Features
- **PWA Support**: Install as an app on your device
- **Offline Capability**: Study even without internet connection
- **Custom Words**: Add your own vocabulary to the learning system
- **Search & Filter**: Find specific words by category, rating, or search term
- **Local Storage**: All progress saved securely in your browser

## 🚀 Quick Start

### Option 1: Use on GitHub Pages (No Setup Required!)
This app is designed to work perfectly on GitHub Pages with zero configuration.

### Option 2: Run Locally
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/norwegian-vocab-learner.git
   cd norwegian-vocab-learner
   ```

2. Open `index.html` in your browser or serve with a local server:
   ```bash
   # Using Python
   python -m http.server 8000

   # Using Node.js
   npx serve .

   # Using PHP
   php -S localhost:8000
   ```

3. Navigate to `http://localhost:8000` in your browser

### Option 3: Deploy on GitHub Pages (Recommended)
1. Fork this repository to your GitHub account
2. Go to your forked repository's Settings → Pages
3. Under "Source", select "Deploy from a branch" 
4. Choose `main` branch and `/ (root)` folder
5. Click "Save"
6. Your site will be available at `https://yourusername.github.io/norwegian-vocab-learner` (may take a few minutes)

**✅ GitHub Pages Ready**: This app works perfectly on GitHub Pages with no additional setup needed!

## 📖 How to Use

### Getting Started
1. **Start Learning**: Click "Start Studying" on the Today's Words tab
2. **Study Cards**: Click cards to flip and reveal Norwegian translations
3. **Rate Your Knowledge**: Use the 1-5 star system to rate how well you know each word
4. **Build Streaks**: Study daily to maintain your learning streak

### Rating System
- ⭐ **1 Star**: Don't know → Review in 1 day
- ⭐⭐ **2 Stars**: Hard to remember → Review in 2 days
- ⭐⭐⭐ **3 Stars**: Okay → Review in 4 days
- ⭐⭐⭐⭐ **4 Stars**: Easy → Review in 1 week
- ⭐⭐⭐⭐⭐ **5 Stars**: Perfect → Review in 2 weeks

### Keyboard Shortcuts
- **Space/Enter**: Flip the current card
- **1-5**: Rate the word (when card is flipped)
- **Esc**: Close modal dialogs

### Tabs Overview
- **Today's Words**: Your daily study session
- **All Vocabulary**: Browse and search all words
- **Progress**: View statistics and manage your data

## 🎯 Learning Strategy

### Daily Routine
1. **Consistency**: Study every day, even if just for 10 minutes
2. **Honest Rating**: Rate words based on how easily you remembered them
3. **Review**: Don't skip words you've rated poorly in the past
4. **Association**: Use the memory associations to create mental links

### Memory Techniques
Each word includes a memory association to help you remember:
- **Sound associations**: "jeg" (I) → "YEG airport code"
- **Visual connections**: "bil" (car) → "BILL for the car"
- **Contextual links**: "mat" (food) → "food on a MAT"

## 🛠 Technical Details

### Architecture
- **Frontend**: Vanilla JavaScript (ES6+), CSS3, HTML5
- **Storage**: localStorage for offline persistence
- **Charts**: Chart.js for progress visualization
- **PWA**: Service Worker for offline functionality

### File Structure
```
norwegian-vocab-learner/
├── index.html              # Main application page
├── enhanced-script.js      # Enhanced learning system with TTS
├── style.css              # All styling and themes
├── sw.js                  # Service worker for PWA
├── manifest.json          # PWA manifest
├── data/
│   ├── vocabulary.json         # Basic vocabulary (100 words)
│   └── enhanced-vocabulary.json # Enhanced system (50+ detailed words)
├── assets/                 # PWA icons, screenshots, audio placeholders
└── dev-tools/             # Development utilities (not needed for GitHub Pages)
```

### Data Structure
The vocabulary data is stored in `data/vocabulary.json`:
```json
{
  "words": [
    {
      "id": 1,
      "english": "I",
      "norwegian": "jeg",
      "association": "YEG (like the airport code) - I fly from YEG",
      "category": "pronouns",
      "difficulty": 1,
      "frequency": 1
    }
  ],
  "categories": ["pronouns", "verbs", "nouns", ...],
  "metadata": { ... }
}
```

### User Progress Structure
Progress is stored in localStorage:
```json
{
  "1": {
    "rating": 3,
    "reviewCount": 5,
    "lastReviewed": "2025-01-13T10:30:00Z",
    "nextReview": "2025-01-17T10:30:00Z",
    "consecutiveCorrect": 2,
    "averageTime": 4500,
    "totalTime": 22500
  }
}
```

## 🎨 Customization

### Adding New Words
1. Use the "Add Word" button in the All Vocabulary tab
2. Fill in English, Norwegian, memory association, category, and difficulty
3. The word will be immediately added to your learning queue

### Modifying Vocabulary
Edit `data/vocabulary.json` to add, remove, or modify words:
- Keep the same JSON structure
- Assign unique IDs to new words
- Use existing categories or add new ones

### Styling Customization
Modify CSS custom properties in `style.css`:
```css
:root {
    --primary-red: #e30613;    /* Norwegian flag red */
    --primary-blue: #003087;   /* Norwegian flag blue */
    --primary-white: #ffffff;  /* Norwegian flag white */
}
```

## 📱 Progressive Web App (PWA)

This application is a full PWA with:
- **Offline functionality**: Study without internet connection
- **Install prompt**: Add to home screen on mobile devices
- **App-like experience**: Runs in standalone mode
- **Automatic updates**: Service worker handles caching

### Installing as App
1. **Mobile (Chrome/Safari)**: Tap "Add to Home Screen" when prompted
2. **Desktop (Chrome/Edge)**: Click the install icon in the address bar
3. **Manual**: Use browser menu → "Install Norwegian Vocab Learner"

## 📊 Progress Management

### Export Your Progress
- Click "Export Progress" to download a JSON file
- Includes all ratings, statistics, and custom words
- Use for backup or transferring to another device

### Import Progress
- Click "Import Progress" to upload a previously exported file
- Merges with existing progress (doesn't overwrite)
- Perfect for syncing across devices

### Reset Progress
- "Reset Progress" clears all learning data
- Use with caution - this cannot be undone
- Consider exporting first as a backup

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Adding Vocabulary
1. Fork the repository
2. Edit `data/vocabulary.json`
3. Follow the existing format and include memory associations
4. Submit a pull request

### Improving Features
1. Check the issues page for feature requests
2. Create a new branch for your feature
3. Follow the existing code style
4. Test thoroughly on different devices
5. Submit a pull request with a clear description

### Reporting Issues
- Use the GitHub Issues page
- Include browser/device information
- Describe steps to reproduce problems
- Screenshots are helpful for UI issues

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Norwegian vocabulary** compiled from various language learning resources
- **Memory associations** inspired by popular memorization techniques
- **Design inspiration** from the Norwegian flag and modern language learning apps
- **Chart.js** for beautiful progress visualizations

## 🔗 Links

- **Live Demo**: [Your GitHub Pages URL]
- **Issues**: [GitHub Issues Page]
- **Contributing**: [CONTRIBUTING.md]
- **Changelog**: [CHANGELOG.md]

## 📞 Support

- **Documentation**: This README and inline code comments
- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Discussions**: Use GitHub Discussions for questions and community support

---

**Happy Learning! 🇳🇴 Lykke til!**

*Start your Norwegian learning journey today with intelligent spaced repetition and beautiful, responsive design.*