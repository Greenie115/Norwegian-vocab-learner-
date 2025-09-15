#!/usr/bin/env python3
"""
Add realistic Norwegian listening content to the enhanced vocabulary data
"""

import json

def create_listening_content():
    """Create realistic Norwegian listening content"""
    
    listening_content = [
        # News & Current Events
        {
            "id": 1,
            "title": "NRK Dagsnytt - Daily News",
            "type": "news",
            "difficulty": "intermediate", 
            "duration": 20,
            "topic": "news",
            "url": "https://radio.nrk.no/direkte/p2",
            "description": "Daily Norwegian news from NRK in clear, standard Norwegian",
            "keywords": ["current events", "politics", "society", "Norway"],
            "recommendedLevel": "300+ words",
            "category": "news",
            "isLive": True
        },
        {
            "id": 2,
            "title": "Slow Norwegian - Klar Tale",
            "type": "podcast",
            "difficulty": "beginner",
            "duration": 15,
            "topic": "culture",
            "url": "https://www.cleartalknorwegian.com/",
            "description": "Slow, clear Norwegian for learners with cultural topics",
            "keywords": ["slow speech", "culture", "learning", "beginner"],
            "recommendedLevel": "100+ words",
            "category": "culture",
            "isLive": False
        },
        {
            "id": 3,
            "title": "P3 Radio - Youth Content",
            "type": "radio",
            "difficulty": "advanced",
            "duration": 30,
            "topic": "entertainment",
            "url": "https://radio.nrk.no/direkte/p3",
            "description": "Modern Norwegian youth radio with music and talk",
            "keywords": ["music", "youth", "modern language", "entertainment"],
            "recommendedLevel": "1000+ words",
            "category": "entertainment",
            "isLive": True
        },
        {
            "id": 4,
            "title": "Språkteigen - Language Learning",
            "type": "podcast",
            "difficulty": "intermediate",
            "duration": 25,
            "topic": "education",
            "url": "https://www.nrk.no/skole/spraakteigen/",
            "description": "Educational content about Norwegian language and grammar",
            "keywords": ["language", "grammar", "education", "learning"],
            "recommendedLevel": "500+ words",
            "category": "education",
            "isLive": False
        },
        {
            "id": 5,
            "title": "Norwegian Weather Reports",
            "type": "news",
            "difficulty": "intermediate",
            "duration": 5,
            "topic": "weather",
            "url": "https://www.yr.no/",
            "description": "Daily weather forecasts in Norwegian",
            "keywords": ["weather", "forecast", "practical", "daily"],
            "recommendedLevel": "200+ words",
            "category": "practical",
            "isLive": True
        },
        {
            "id": 6,
            "title": "Historier fra Norge - Norwegian Stories",
            "type": "storytelling",
            "difficulty": "intermediate",
            "duration": 20,
            "topic": "history",
            "url": "https://www.nb.no/",
            "description": "Historical stories and legends from Norway",
            "keywords": ["history", "stories", "culture", "heritage"],
            "recommendedLevel": "400+ words", 
            "category": "culture",
            "isLive": False
        },
        {
            "id": 7,
            "title": "Business News - E24",
            "type": "news",
            "difficulty": "advanced",
            "duration": 15,
            "topic": "business",
            "url": "https://e24.no/",
            "description": "Norwegian business and economy news",
            "keywords": ["business", "economy", "finance", "professional"],
            "recommendedLevel": "800+ words",
            "category": "business",
            "isLive": False
        },
        {
            "id": 8,
            "title": "Learn Norwegian Naturally",
            "type": "podcast",
            "difficulty": "beginner",
            "duration": 12,
            "topic": "language-learning",
            "url": "https://www.learnnorwegiannaturally.com/",
            "description": "Natural approach to learning Norwegian through listening",
            "keywords": ["natural learning", "comprehensible input", "beginner"],
            "recommendedLevel": "50+ words",
            "category": "education",
            "isLive": False
        }
    ]
    
    return listening_content

def update_enhanced_vocabulary_with_listening():
    """Update the enhanced vocabulary file with realistic listening content"""
    
    # Load current enhanced vocabulary
    with open('data/enhanced-vocabulary.json', 'r', encoding='utf-8') as f:
        enhanced_data = json.load(f)
    
    # Replace listening content with realistic options
    enhanced_data['listeningContent'] = create_listening_content()
    
    # Also add some additional shadowing sentences with better variety
    enhanced_shadowing = [
        {
            "id": 1,
            "norwegian": "Hei, jeg heter Maria og kommer fra Oslo.",
            "english": "Hi, I'm called Maria and I come from Oslo.",
            "difficulty": "beginner",
            "topic": "introductions",
            "audioUrl": "/audio/shadowing/intro_1.mp3",
            "focusArea": "pronunciation",
            "repetitionTarget": 8
        },
        {
            "id": 2,
            "norwegian": "Hvor mye koster denne jakka?",
            "english": "How much does this jacket cost?",
            "difficulty": "beginner",
            "topic": "shopping",
            "audioUrl": "/audio/shadowing/shopping_1.mp3",
            "focusArea": "intonation",
            "repetitionTarget": 10
        },
        {
            "id": 3,
            "norwegian": "Jeg vil gjerne ha en kaffe, takk.",
            "english": "I would like a coffee, please.",
            "difficulty": "beginner",
            "topic": "ordering",
            "audioUrl": "/audio/shadowing/cafe_1.mp3",
            "focusArea": "politeness",
            "repetitionTarget": 6
        },
        {
            "id": 4,
            "norwegian": "Kommunikasjon er nøkkelen til suksess i forretninger.",
            "english": "Communication is the key to success in business.",
            "difficulty": "advanced",
            "topic": "business",
            "audioUrl": "/audio/shadowing/business_1.mp3",
            "focusArea": "rhythm",
            "repetitionTarget": 15
        },
        {
            "id": 5,
            "norwegian": "Det regner mye i Bergen om vinteren.",
            "english": "It rains a lot in Bergen during winter.",
            "difficulty": "intermediate",
            "topic": "weather",
            "audioUrl": "/audio/shadowing/weather_1.mp3",
            "focusArea": "vowels",
            "repetitionTarget": 12
        }
    ]
    
    enhanced_data['shadowingSentences'] = enhanced_shadowing
    
    # Write back to file
    with open('data/enhanced-vocabulary.json', 'w', encoding='utf-8') as f:
        json.dump(enhanced_data, f, ensure_ascii=False, indent=2)
    
    print("Updated enhanced vocabulary with realistic listening content!")
    print(f"Added {len(enhanced_data['listeningContent'])} listening items")
    print(f"Added {len(enhanced_data['shadowingSentences'])} shadowing sentences")

if __name__ == "__main__":
    update_enhanced_vocabulary_with_listening()