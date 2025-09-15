#!/usr/bin/env python3
"""
Expand enhanced-vocabulary.json with data from vocabulary.json
Adds pronunciation guides and comprehensive mnemonic associations
"""

import json

def get_ipa_pronunciation(norwegian_word):
    """
    Get IPA pronunciation for Norwegian words
    This is a simplified mapping - in a real app you'd use a pronunciation API
    """
    # Common Norwegian pronunciation patterns
    pronunciation_map = {
        # Pronouns
        'jeg': '/jæɪ/', 'du': '/duː/', 'han': '/hɑːn/', 'hun': '/huːn/',
        'den': '/deːn/', 'det': '/deː/', 'vi': '/viː/', 'dere': '/ˈdeː.rə/', 'de': '/diː/',
        
        # Common verbs
        'være': '/ˈvæː.rə/', 'ha': '/hɑː/', 'gjøre': '/ˈjøː.rə/', 'si': '/siː/',
        'gå': '/goː/', 'komme': '/ˈkɔm.mə/', 'se': '/seː/', 'vite': '/ˈviː.tə/',
        'få': '/foː/', 'ta': '/tɑː/', 'gi': '/jiː/', 'tenke': '/ˈteŋ.kə/',
        
        # Nouns
        'hus': '/huːs/', 'hjem': '/jɛm/', 'bil': '/biːl/', 'mat': '/mɑːt/',
        'vann': '/vɑnː/', 'brød': '/brøː/', 'melk': '/mɛlk/', 'kaffe': '/ˈkɑf.fə/',
        'te': '/teː/', 'øl': '/øːl/', 'fisk': '/fisk/', 'kjøtt': '/ʃøtː/',
        
        # Family
        'mor': '/muːr/', 'far': '/fɑːr/', 'sønn': '/sønː/', 'datter': '/ˈdɑt.tər/',
        'bror': '/bruːr/', 'søster': '/ˈsøs.tər/', 'barn': '/bɑːn/', 'baby': '/ˈbeː.bi/',
        
        # Colors
        'rød': '/røː/', 'blå': '/bloː/', 'grønn': '/grønː/', 'gul': '/guːl/',
        'svart': '/svɑːt/', 'hvit': '/viːt/', 'brun': '/bruːn/', 'rosa': '/ˈruː.sɑ/',
        
        # Numbers
        'en': '/eːn/', 'ett': '/ɛtː/', 'to': '/tuː/', 'tre': '/treː/', 'fire': '/ˈfiː.rə/',
        'fem': '/fɛm/', 'seks': '/sɛks/', 'syv': '/siːv/', 'åtte': '/ˈoːt.tə/', 'ni': '/niː/', 'ti': '/tiː/',
        
        # Common phrases
        'hei': '/haɪ/', 'takk': '/tɑkː/', 'ja': '/jɑː/', 'nei': '/naɪ/',
        'unnskyld': '/ˈuːn.ʃil/', 'beklager': '/bəˈklɑː.gər/',
        
        # Adjectives
        'bra': '/brɑː/', 'stor': '/stuːr/', 'liten': '/ˈliː.tən/', 'ny': '/nyː/',
        'gammel': '/ˈgɑm.məl/', 'ung': '/ʊŋ/', 'varm': '/vɑːm/', 'kald': '/kɑl/',
        'glad': '/glɑː/', 'trist': '/trist/', 'vakker': '/ˈvɑk.kər/', 'stygg': '/stygː/'
    }
    
    return pronunciation_map.get(norwegian_word.lower(), f'/Unknown/')

def create_associations(english, norwegian, original_association=""):
    """Create comprehensive mnemonic associations"""
    # Use original association as story if provided
    story_association = original_association if original_association else f"Connect {english} with {norwegian} through personal experience"
    
    # Simple phonetic patterns (this would be more sophisticated in a real app)
    phonetic_patterns = {
        'jeg': "YEG - sounds like YEG airport code, where 'I' travel from",
        'du': "DOO - You DO things", 
        'han': "HAN Solo - HE is a famous character",
        'hun': "HUN-ey - SHE is sweet like honey",
        'vi': "WE - sounds like 'vee' in English, WE form a V formation",
        'hus': "HOOS - sounds like 'whose house?'",
        'bil': "BILL - my car costs a lot of bills",
        'mat': "MAT - food served on a mat",
        'vann': "VAN - water delivery van",
        'kaffe': "CAFE - coffee in a cafe",
        'hei': "HEY - hello sounds like hey",
        'takk': "TACK - thank you, tack on gratitude"
    }
    
    # Visual imagery patterns
    visual_patterns = {
        'jeg': "Picture yourself pointing to your chest saying 'I'",
        'hus': "Imagine a cozy Norwegian wooden house with red roof",
        'bil': "Visualize a car with 'BILL' written on the license plate",
        'mat': "See delicious food laid out on a picnic mat",
        'kaffe': "Picture steam rising from a warm coffee cup",
        'rød': "Imagine a bright red Norwegian flag",
        'blå': "Picture the deep blue Norwegian fjords"
    }
    
    phonetic = phonetic_patterns.get(norwegian.lower(), f"Find a sound-alike word that reminds you of {norwegian}")
    visual = visual_patterns.get(norwegian.lower(), f"Create a mental image connecting {english} with {norwegian}")
    
    return {
        "phonetic": phonetic,
        "visual": visual, 
        "story": story_association,
        "personal": f"[Create your own meaningful association with '{english}']"
    }

def create_example_sentences(english, norwegian):
    """Generate example sentences for words"""
    # This would ideally use a proper Norwegian corpus or translation API
    sentence_patterns = {
        'jeg': [
            {"norwegian": "Jeg liker norsk mat.", "english": "I like Norwegian food."},
            {"norwegian": "Jeg bor i Norge.", "english": "I live in Norway."}
        ],
        'du': [
            {"norwegian": "Hvor kommer du fra?", "english": "Where do you come from?"},
            {"norwegian": "Du snakker godt norsk.", "english": "You speak Norwegian well."}
        ],
        'hus': [
            {"norwegian": "Dette er mitt hus.", "english": "This is my house."},
            {"norwegian": "Huset er stort og fint.", "english": "The house is big and nice."}
        ],
        'bil': [
            {"norwegian": "Jeg kjører bil til jobben.", "english": "I drive a car to work."},
            {"norwegian": "Bilen min er rød.", "english": "My car is red."}
        ]
    }
    
    default_sentences = [
        {"norwegian": f"Dette er {norwegian}.", "english": f"This is {english}."},
        {"norwegian": f"Jeg liker {norwegian}.", "english": f"I like {english}."}
    ]
    
    sentences = sentence_patterns.get(norwegian.lower(), default_sentences)
    
    # Add audio URL placeholders
    for i, sentence in enumerate(sentences):
        sentence["audioUrl"] = f"/audio/sentences/{norwegian.lower()}_{i+1}.mp3"
    
    return sentences

def convert_category(original_category):
    """Convert original categories to enhanced categories"""
    category_mapping = {
        'pronouns': 'core-essential',
        'verbs': 'core-essential', 
        'nouns': 'daily-life',
        'common': 'core-essential',
        'food': 'daily-life',
        'family': 'social-casual',
        'colors': 'daily-life',
        'numbers': 'core-essential',
        'time': 'daily-life',
        'adjectives': 'daily-life'
    }
    return category_mapping.get(original_category, 'daily-life')

def expand_vocabulary():
    """Main function to expand vocabulary data"""
    
    # Load original vocabulary
    with open('data/vocabulary.json', 'r', encoding='utf-8') as f:
        original_data = json.load(f)
    
    # Load current enhanced vocabulary  
    with open('data/enhanced-vocabulary.json', 'r', encoding='utf-8') as f:
        enhanced_data = json.load(f)
    
    # Keep existing words and add new ones
    existing_ids = {word['id'] for word in enhanced_data['words']}
    new_words = []
    
    # Process first 50 words from original vocabulary (manageable expansion)
    for word in original_data['words'][:50]:
        if word['id'] in existing_ids:
            continue  # Skip already existing words
            
        enhanced_word = {
            "id": word['id'],
            "english": word['english'],
            "norwegian": word['norwegian'],
            "pronunciation": get_ipa_pronunciation(word['norwegian']),
            "category": convert_category(word.get('category', 'daily-life')),
            "difficulty": word.get('difficulty', 2),
            "frequency": word.get('frequency', 50) + 100,  # Boost frequency scores
            "associations": create_associations(
                word['english'], 
                word['norwegian'], 
                word.get('association', '')
            ),
            "contexts": ["daily", "conversation", "essential"],
            "exampleSentences": create_example_sentences(word['english'], word['norwegian']),
            "relatedWords": [],  # Would be populated by semantic analysis
            "audioUrl": f"/audio/words/{word['norwegian'].lower().replace('/', '_')}.mp3",
            "imageUrl": f"/images/words/{word['norwegian'].lower().replace('/', '_')}.jpg",
            "tags": ["essential", "common"]
        }
        
        new_words.append(enhanced_word)
    
    # Add new words to enhanced data
    enhanced_data['words'].extend(new_words)
    
    # Update metadata
    enhanced_data['metadata']['totalWords'] = len(enhanced_data['words'])
    enhanced_data['metadata']['lastUpdated'] = "2025-01-13"
    
    # Write back to file
    with open('data/enhanced-vocabulary.json', 'w', encoding='utf-8') as f:
        json.dump(enhanced_data, f, ensure_ascii=False, indent=2)
    
    print(f"Expanded vocabulary! Added {len(new_words)} new words.")
    print(f"Total words now: {len(enhanced_data['words'])}")
    
    return len(new_words)

if __name__ == "__main__":
    expand_vocabulary()