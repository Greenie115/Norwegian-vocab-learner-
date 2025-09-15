# Contributing to Norwegian Vocabulary Learner

Thank you for your interest in contributing to the Norwegian Vocabulary Learner! This document provides guidelines and instructions for contributors.

## 🤝 How to Contribute

### 1. Adding Vocabulary

The most valuable contribution is expanding our Norwegian vocabulary database:

#### Adding Individual Words
1. Use the "Add Word" feature in the app to add words during your study sessions
2. Export your custom words and share them via GitHub Issues
3. Include proper memory associations for each word

#### Bulk Vocabulary Addition
1. Fork the repository
2. Edit `data/vocabulary.json`
3. Follow the existing data structure:

```json
{
  "id": 101,
  "english": "house",
  "norwegian": "hus",
  "association": "HOOS - House sounds like 'whose house?'",
  "category": "nouns",
  "difficulty": 1,
  "frequency": 1
}
```

4. Ensure unique IDs (use the next available number)
5. Include memory associations that help learners remember
6. Submit a pull request with a clear description

#### Memory Association Guidelines
- Make associations memorable and logical
- Use sound similarities when possible
- Create visual or contextual connections
- Keep them appropriate for all ages
- Test them yourself - do they actually help you remember?

### 2. Reporting Issues

Help us improve by reporting:
- Bugs or unexpected behavior
- Incorrect Norwegian translations
- Poor memory associations
- UI/UX problems
- Performance issues

#### When Reporting Issues:
- Use the GitHub Issues page
- Include your browser and device information
- Describe steps to reproduce the problem
- Add screenshots for UI issues
- Suggest improvements if possible

### 3. Feature Requests

We welcome ideas for new features! Please:
- Check existing issues first to avoid duplicates
- Describe the feature clearly
- Explain why it would be valuable
- Consider how it fits with the existing app design
- Be patient - we review all suggestions

### 4. Code Contributions

#### Setting Up Development Environment
1. Fork and clone the repository
2. Make sure you have a modern web browser
3. Serve the files locally using any HTTP server
4. Make your changes and test thoroughly

#### Code Style Guidelines
- Use vanilla JavaScript (no frameworks)
- Follow existing naming conventions
- Write clear, readable code
- Add comments for complex logic
- Test on multiple browsers and devices

#### Pull Request Process
1. Create a feature branch from main
2. Make your changes with clear commit messages
3. Test thoroughly on different screen sizes
4. Update documentation if needed
5. Submit a pull request with:
   - Clear description of changes
   - Screenshots for UI changes
   - List of tested browsers/devices

### 5. Translation & Localization

Want to adapt this app for other languages?
- Norwegian → Other Language pairs are welcome
- UI translations to other languages
- Cultural adaptations of memory associations

## 🎯 Priority Contributions

We especially need help with:

1. **Vocabulary Expansion**
   - More Norwegian words (aim for 2000+ total)
   - Better memory associations for existing words
   - Specialized vocabulary (medical, technical, etc.)

2. **Memory Associations**
   - Review and improve existing associations
   - Add associations for words that don't have them
   - Test associations with real learners

3. **Audio Features**
   - Norwegian pronunciation recordings
   - Text-to-speech integration improvements

4. **Accessibility**
   - Screen reader compatibility
   - High contrast mode improvements
   - Keyboard navigation enhancements

5. **Mobile Experience**
   - Touch gesture improvements
   - Better responsive design
   - PWA functionality enhancements

## 📋 Vocabulary Categories

When adding words, use these existing categories:
- `pronouns` - I, you, he, she, etc.
- `verbs` - to be, to have, to go, etc.
- `nouns` - house, car, food, etc.
- `adjectives` - big, small, good, bad, etc.
- `common` - hello, goodbye, please, thank you
- `food` - bread, milk, coffee, etc.
- `family` - mother, father, brother, etc.
- `colors` - red, blue, green, etc.
- `numbers` - one, two, three, etc.
- `time` - today, yesterday, now, etc.

Feel free to suggest new categories if needed!

## ⚡ Quick Tips for Contributors

### For Vocabulary:
- Focus on high-frequency words first
- Ensure Norwegian spelling is correct
- Use dictionaries like Bokmålsordboka for verification
- Consider both Bokmål and Nynorsk when relevant

### For Code:
- Test on mobile devices - many users study on phones
- Keep the app fast and lightweight
- Maintain offline functionality
- Preserve user progress in all changes

### For Documentation:
- Use clear, simple language
- Include examples and screenshots
- Keep installation instructions up to date
- Test all code examples

## 🚫 What We Don't Accept

- Inappropriate or offensive content
- Copyrighted material without permission
- Features that require server-side infrastructure
- Complex dependencies that break offline functionality
- Changes that significantly increase load time

## 🎉 Recognition

Contributors will be recognized in:
- The main README file
- Release notes for significant contributions
- The app's about section (if we add one)

## 📞 Getting Help

- **Questions about contributing**: Open a GitHub Discussion
- **Technical issues**: Create a GitHub Issue
- **Vocabulary questions**: Ask in the Discussions section

## 📜 Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/) code of conduct. By participating, you agree to uphold this code.

### Our Standards
- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Gracefully accept constructive criticism
- Focus on what's best for the community
- Show empathy towards other community members

---

**Thank you for helping make Norwegian learning accessible to everyone! 🇳🇴**