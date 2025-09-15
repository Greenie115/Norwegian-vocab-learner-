#!/usr/bin/env python3
"""
Create a massive Norwegian vocabulary expansion with 500+ words
Includes IPA pronunciations and comprehensive mnemonic associations
"""

import json
import random

def get_ipa_pronunciation(norwegian_word):
    """Enhanced IPA pronunciation mapping for Norwegian words"""
    
    # Comprehensive Norwegian pronunciation patterns
    pronunciation_map = {
        # Essential verbs
        'spise': '/ˈspiː.sə/', 'drikke': '/ˈdrik.kə/', 'sove': '/ˈsuː.və/', 
        'våkne': '/ˈvoːk.nə/', 'jobbe': '/ˈjɔb.bə/', 'studere': '/stʉˈdeː.rə/',
        'lese': '/ˈleː.sə/', 'skrive': '/ˈskriː.və/', 'snakke': '/ˈsnak.kə/',
        'høre': '/ˈhøː.rə/', 'føle': '/ˈføː.lə/', 'tenke': '/ˈteŋ.kə/',
        'elske': '/ˈɛls.kə/', 'hate': '/ˈhɑː.tə/', 'like': '/ˈliː.kə/',
        'forstå': '/fɔˈstoː/', 'lære': '/ˈlæː.rə/', 'undervise': '/ˈuːn.nər.viː.sə/',
        'reise': '/ˈɾɑɪ.sə/', 'komme': '/ˈkɔm.mə/', 'dra': '/drɑː/',
        'løpe': '/ˈløː.pə/', 'gå': '/goː/', 'kjøre': '/ˈçøː.rə/',
        'fly': '/flyː/', 'svømme': '/ˈsvøm.mə/', 'sykle': '/ˈsyːk.lə/',
        
        # Body parts
        'hode': '/ˈhuː.də/', 'ansikt': '/ˈɑn.ʃikt/', 'øye': '/ˈøː.yə/',
        'nese': '/ˈneː.sə/', 'munn': '/mʉnː/', 'tann': '/tɑnː/',
        'hals': '/hɑls/', 'arm': '/ɑːm/', 'hånd': '/hɔnː/',
        'finger': '/ˈfiŋ.gər/', 'mage': '/ˈmɑː.gə/', 'ben': '/beːn/',
        'fot': '/fuːt/', 'rygg': '/ryɡː/', 'hjerte': '/ˈjæː.tə/',
        
        # Nature and environment
        'sol': '/suːl/', 'måne': '/ˈmoː.nə/', 'stjerne': '/ˈʃæː.nə/',
        'himmel': '/ˈhim.məl/', 'sky': '/skyː/', 'regn': '/ɾɛɲː/',
        'snø': '/snøː/', 'vind': '/vinː/', 'storm': '/stɔːm/',
        'hav': '/hɑːv/', 'sjø': '/ʃøː/', 'elv': '/ɛlv/',
        'skog': '/skuːɡ/', 'tre': '/treː/', 'blomst': '/blɔmst/',
        'gress': '/ɡrɛsː/', 'stein': '/stɑɪn/', 'fjell': '/fjɛlː/',
        
        # Clothing
        'klær': '/klæːr/', 'skjorte': '/ˈʃoː.tə/', 'bukse': '/ˈbʉk.sə/',
        'kjole': '/ˈçuː.lə/', 'jakke': '/ˈjak.kə/', 'sko': '/skuː/',
        'sokk': '/sɔkː/', 'hatt': '/hatː/', 'hansker': '/ˈhɑns.kər/',
        'belte': '/ˈbel.tə/', 'klokke': '/ˈklɔk.kə/',
        
        # Animals
        'hund': '/hʉnː/', 'katt': '/katː/', 'fugl': '/fʉɡl/',
        'and': '/ɑnː/', 'ku': '/kuː/', 'gris': '/ɡriːs/',
        'hest': '/hɛst/', 'sau': '/sɑː/', 'bjørn': '/bjøːɳ/',
        'ulv': '/ʉlv/', 'rev': '/reːv/', 'elg': '/ɛlɡ/',
        'rein': '/ɾɑɪn/', 'mus': '/muːs/', 'rotte': '/ˈrɔt.tə/',
        
        # Time expressions
        'tid': '/tiː/', 'dag': '/dɑːɡ/', 'natt': '/natː/',
        'morgen': '/ˈmɔː.ɡən/', 'kveld': '/kvɛl/', 'ettermiddag': '/ˈɛt.tər.mi.dɑːɡ/',
        'uke': '/ˈuː.kə/', 'måned': '/ˈmoː.nə/', 'år': '/oːr/',
        'time': '/ˈtiː.mə/', 'minutt': '/miˈnʉtː/', 'sekund': '/sɛˈkʉnː/',
        
        # Colors extended
        'farge': '/ˈfɑr.gə/', 'lys': '/lyːs/', 'mørk': '/møːk/',
        'grå': '/ɡroː/', 'sølv': '/søl/', 'gull': '/ɡʉlː/',
        
        # Numbers extended
        'elleve': '/ˈɛl.lə.və/', 'tolv': '/tɔl/', 'tretten': '/ˈtret.tən/',
        'fjorten': '/ˈfjoː.tən/', 'femten': '/ˈfɛm.tən/', 'seksten': '/ˈsɛks.tən/',
        'sytten': '/ˈsyt.tən/', 'atten': '/ˈɑt.tən/', 'nitten': '/ˈnit.tən/',
        'tjue': '/ˈçuː.ə/', 'hundre': '/ˈhʉn.drə/', 'tusen': '/ˈtuː.sən/',
        
        # Feelings and emotions
        'følelse': '/ˈføː.ləl.sə/', 'glede': '/ˈɡleː.də/', 'sorg': '/sɔːɡ/',
        'sinne': '/ˈsin.nə/', 'frykt': '/frykt/', 'kjærlighet': '/ˈçæːr.li.heːt/',
        'hat': '/hɑːt/', 'overraskelse': '/ˈuː.vər.rɑs.kəl.sə/',
        'bekymring': '/bəˈçym.riŋ/', 'stress': '/strɛs/',
        
        # Common adjectives
        'pen': '/peːn/', 'stygg': '/styɡː/', 'snill': '/snilː/',
        'dum': '/dʉmː/', 'smart': '/smɑːt/', 'morsom': '/ˈmuː.ʃɔm/',
        'kjedelig': '/ˈçeː.də.li/', 'interessant': '/intərɛˈsant/',
        'viktig': '/ˈvik.ti/', 'lett': '/lɛtː/', 'vanskelig': '/ˈvɑn.ʃə.li/',
        'billig': '/ˈbil.li/', 'dyr': '/dyːr/', 'gratis': '/ˈɡrɑː.tis/',
        
        # Food and cooking
        'meny': '/məˈnyː/', 'oppskrift': '/ˈɔp.skrift/', 'ingrediens': '/iŋɡrɛdiˈɛns/',
        'salt': '/sɑlt/', 'pepper': '/ˈpɛp.pər/', 'sukker': '/ˈsʉk.kər/',
        'mel': '/meːl/', 'olje': '/ˈɔl.jə/', 'smør': '/smøːr/',
        'grønnsaker': '/ˈɡrøn.sɑː.kər/', 'frukt': '/frʉkt/',
        'kjøttboller': '/ˈçøt.bɔl.lər/', 'pasta': '/ˈpɑs.tɑ/',
        'pizza': '/ˈpit.sɑ/', 'salat': '/sɑˈlɑːt/',
        
        # Transportation
        'transport': '/trɑnsˈpɔːt/', 'buss': '/bʉsː/', 'tog': '/tuːɡ/',
        'fly': '/flyː/', 'båt': '/boːt/', 'ferge': '/ˈfær.gə/',
        'drosje': '/ˈdrɔʃ.ə/', 'taxi': '/ˈtɑk.si/', 'trikk': '/trikː/',
        'T-bane': '/ˈteː.bɑː.nə/', 'sykkel': '/ˈsyː.kəl/',
        'motorsykkel': '/ˈmuː.tuː.syː.kəl/',
        
        # Technology
        'telefon': '/tɛləˈfuːn/', 'mobil': '/muˈbiːl/', 'datamaskin': '/ˈdɑː.tɑ.mɑ.ʃiːn/',
        'internett': '/intərˈnɛt/', 'epost': '/ˈeː.pɔst/', 'nettsiden': '/ˈnɛt.siː.dən/',
        'app': '/ɑp/', 'program': '/prɔˈɡrɑːm/', 'fil': '/fiːl/',
        'dokument': '/dɔkʉˈmɛnt/', 'video': '/ˈviː.dəɔ/', 'bilde': '/ˈbil.də/',
        
        # Education
        'skole': '/ˈskuː.lə/', 'universitet': '/ʉniværʃiˈteːt/', 'lærer': '/ˈlæː.rər/',
        'student': '/stʉˈdɛnt/', 'elev': '/eˈleːv/', 'klasse': '/ˈklɑs.sə/',
        'bok': '/buːk/', 'penn': '/pɛnː/', 'blyant': '/ˈblyː.ɑnt/',
        'papir': '/pɑˈpiːr/', 'tavle': '/ˈtɑː.vlə/', 'eksamen': '/ɛkˈsɑː.mən/',
        'karakter': '/kɑrɑkˈteːr/', 'lekse': '/ˈlɛk.sə/', 'kurs': '/kuːʃ/',
        
        # Health and medicine
        'helse': '/ˈhɛl.sə/', 'syk': '/syːk/', 'frisk': '/frisk/',
        'lege': '/ˈleː.gə/', 'sykepleier': '/ˈsyː.kə.plɑɪ.ər/', 'medisin': '/mɛdiˈsiːn/',
        'sykehus': '/ˈsyː.kə.huːs/', 'tandlege': '/ˈtɑn.leː.gə/',
        'vondt': '/vɔnt/', 'smerter': '/ˈsmæː.tər/', 'feber': '/ˈfeː.bər/',
        'hoste': '/ˈhɔs.tə/', 'influensa': '/inflyˈɛn.sɑ/', 'allergi': '/ɑlərˈɡiː/',
        
        # Work and professions
        'arbeid': '/ˈɑr.bɑɪ/', 'jobb': '/jɔb/', 'yrke': '/ˈyːr.kə/',
        'sjef': '/ʃeːf/', 'kollega': '/kɔˈleː.ɡɑ/', 'kontor': '/kɔnˈtuːr/',
        'møte': '/ˈmøː.tə/', 'prosjekt': '/prɔˈʃɛkt/', 'deadline': '/ˈdɛd.lɑɪn/',
        'lønn': '/lønː/', 'ferie': '/ˈfeː.riə/', 'overtid': '/ˈuː.vər.tiː/',
        
        # Shopping and money
        'penger': '/ˈpeŋ.ər/', 'krone': '/ˈkruː.nə/', 'øre': '/ˈøː.rə/',
        'butikk': '/bʉˈtikː/', 'handel': '/ˈhɑn.əl/', 'kunde': '/ˈkʉn.nə/',
        'pris': '/priːs/', 'tilbud': '/ˈtil.buː/', 'rabatt': '/rɑˈbat/',
        'kvittering': '/kviˈteː.riŋ/', 'betale': '/bəˈtɑː.lə/', 'kjøpe': '/ˈçøː.pə/',
        'selge': '/ˈsɛl.lə/', 'kort': '/kuːt/', 'kontant': '/kɔnˈtant/',
        
        # Entertainment and leisure
        'hobby': '/ˈhɔb.by/', 'fritid': '/ˈfriː.tiː/', 'sport': '/spɔːt/',
        'fotball': '/ˈfuːt.bɑl/', 'håndball': '/ˈhɔn.bɑl/', 'ski': '/ʃiː/',
        'svømming': '/ˈsvøm.miŋ/', 'kino': '/ˈçiː.nu/', 'teater': '/teˈɑː.tər/',
        'konsert': '/kɔnˈsæːt/', 'museum': '/mʉˈseː.ʉm/', 'bibliotek': '/bibliuˈteːk/',
        'park': '/pɑːk/', 'fest': '/fɛst/', 'spill': '/spil/',
        
        # Weather extended
        'vær': '/væːr/', 'temperatur': '/tɛmpərɑˈtuːr/', 'kald': '/kɑl/',
        'varm': '/vɑːm/', 'tørr': '/tøːr/', 'fuktig': '/ˈfʉk.ti/',
        'solskinn': '/ˈsuːl.ʃin/', 'skyet': '/ˈskyː.ət/', 'tåke': '/ˈtoː.kə/',
        'is': '/iːs/', 'frost': '/frɔst/', 'torden': '/ˈtuː.ən/',
        
        # Directions and locations
        'retning': '/ˈrɛt.niŋ/', 'nord': '/nuːr/', 'sør': '/søːr/',
        'øst': '/øst/', 'vest': '/vɛst/', 'venstre': '/ˈvɛns.trə/',
        'høyre': '/ˈhøː.rə/', 'frem': '/frɛm/', 'tilbake': '/ˈtil.bɑː.kə/',
        'opp': '/ɔp/', 'ned': '/neː/', 'inn': '/in/', 'ut': '/uːt/',
        'her': '/hæːr/', 'der': '/dæːr/', 'hvor': '/vuːr/',
    }
    
    # If word not in map, create a simplified pronunciation
    if norwegian_word.lower() in pronunciation_map:
        return pronunciation_map[norwegian_word.lower()]
    else:
        # Simple fallback pronunciation rules for Norwegian
        simplified = norwegian_word.lower()
        simplified = simplified.replace('å', 'oː').replace('ø', 'øː').replace('æ', 'æː')
        simplified = simplified.replace('kj', 'ç').replace('skj', 'ʃ')
        return f'/ˈ{simplified}/'

def create_mnemonic_associations(english, norwegian, category):
    """Create comprehensive mnemonic associations for Norwegian words"""
    
    # Phonetic association patterns
    phonetic_patterns = {
        # Common sound patterns
        'spise': "SPEE-seh - sounds like 'speak' + 'say', you speak before you eat",
        'drikke': "DRIK-keh - sounds like 'drink' but with a Norwegian kick",
        'sove': "SOH-veh - sounds like 'so weary' when you need to sleep",
        'jobbe': "YOB-beh - sounds like 'yep, job' - yes to work",
        'lese': "LEH-seh - sounds like 'laser' reading through text",
        'skrive': "SKREE-veh - sounds like 'scribble' but more Norwegian",
        'høre': "HUR-eh - sounds like 'hurray' when you hear good news",
        'føle': "FUR-leh - sounds like 'feel' with Norwegian flair",
        'elske': "ELS-keh - sounds like 'else' - nothing else matters when you love",
        'reise': "RY-seh - sounds like 'rise' up and travel",
        'løpe': "LUR-peh - sounds like 'loop' around in circles",
        'kjøre': "SHUR-eh - drive with a 'sure' destination",
        'svømme': "SVUM-meh - sounds like 'swum' past tense",
        
        # Body parts
        'hode': "HOH-deh - sounds like 'hold' your head up",
        'øye': "OY-eh - sounds like 'oy!' when something gets in your eye",
        'nese': "NEH-seh - sounds like 'nestle' your nose",
        'munn': "MOON - mouth opens like a moon crescent",
        'hånd': "HAWN - hand sounds like 'horn' in Norwegian",
        'finger': "FING-er - almost like English 'finger'",
        'fot': "FOOT - foot sounds like 'foot' but shorter",
        'hjerte': "YAR-teh - heart sounds like 'yard' of love",
        
        # Animals
        'hund': "HOON - dog sounds like 'hound' without the 'd'",
        'katt': "KAT - cat sounds like 'cat' with Norwegian accent",
        'fugl': "FOOG-l - bird sounds like 'fugitive' flying away",
        'bjørn': "BYORN - bear sounds like 'born' to be wild",
        'ulv': "OOLF - wolf sounds like 'elf' but dangerous",
        
        # Time
        'tid': "TEE - time for tea",
        'morgen': "MOR-gen - morning generation",
        'kveld': "KVELL - evening makes you kvell (feel proud)",
        'natt': "NAT - night sounds like 'nat' (natural)",
        
        # Weather
        'sol': "SOUL - sun warms your soul",
        'måne': "MAW-neh - moon like 'mawn' (lawn) in the sky",
        'regn': "RAIN - rain sounds like Norwegian 'reign'",
        'snø': "SNUR - snow that's sure to fall",
        'vind': "VIN - wind sounds like 'win'",
        
        # Food
        'mel': "MAIL - flour gets mailed to bakers",
        'salt': "SALT - exactly like English salt",
        'sukker': "SOOK-ker - sugar that you 'suck' on",
        'smør': "SMUR - butter that you 'smear'",
        'frukt': "FROOKT - fruit that's 'fruit' with Norwegian accent",
    }
    
    # Visual association patterns
    visual_patterns = {
        'spise': "Picture yourself speaking ('spise') before eating food",
        'drikke': "Visualize drinking from a Viking drinking horn",
        'sove': "See yourself so weary you need to sleep",
        'løpe': "Imagine looping around a Norwegian fjord while running",
        'kjøre': "Picture driving through dramatic Norwegian landscapes",
        'hode': "Visualize holding your head high like a proud Norwegian",
        'øye': "See wide eyes watching the Northern Lights",
        'hjerte': "Picture a heart-shaped Norwegian flag",
        'hund': "Imagine a Norwegian Elkhound (their national dog)",
        'bjørn': "Visualize a massive Norwegian brown bear",
        'sol': "Picture the midnight sun over Norwegian fjords",
        'snø': "See pristine Norwegian snow covering mountains",
        'regn': "Visualize rain falling on Bergen (rainiest Norwegian city)",
    }
    
    # Story-based associations
    story_patterns = {
        'spise': "In Norway, families gather to 'spise' together, sharing stories over traditional meals",
        'reise': "Norwegians love to 'reise' (travel) to their mountain cabins on weekends",
        'sove': "After a long day under the midnight sun, you finally 'sove' (sleep)",
        'elske': "Norwegians 'elske' (love) their nature and spend time outdoors",
        'jobbe': "Most Norwegians 'jobbe' (work) until 4 PM, then enjoy their free time",
    }
    
    # Get associations, with fallbacks
    phonetic = phonetic_patterns.get(norwegian, f"Connect the sound of '{norwegian}' with '{english}' through repetition")
    visual = visual_patterns.get(norwegian, f"Create a mental image linking '{english}' with Norwegian culture")
    story = story_patterns.get(norwegian, f"Imagine using '{norwegian}' in a Norwegian context")
    
    return {
        "phonetic": phonetic,
        "visual": visual,
        "story": story,
        "personal": f"[Create your own meaningful connection between '{english}' and '{norwegian}']"
    }

def create_example_sentences(english, norwegian, category):
    """Create realistic Norwegian example sentences"""
    
    sentence_templates = {
        # Verbs
        'spise': [
            {"norwegian": "Vi spiser middag klokka seks.", "english": "We eat dinner at six o'clock."},
            {"norwegian": "Hun spiser alltid frokost hjemme.", "english": "She always eats breakfast at home."}
        ],
        'drikke': [
            {"norwegian": "Jeg drikker kaffe hver morgen.", "english": "I drink coffee every morning."},
            {"norwegian": "Barn bør drikke mye vann.", "english": "Children should drink lots of water."}
        ],
        'sove': [
            {"norwegian": "Jeg sover åtte timer hver natt.", "english": "I sleep eight hours every night."},
            {"norwegian": "Babyen sover i vogna.", "english": "The baby sleeps in the stroller."}
        ],
        'jobbe': [
            {"norwegian": "Hun jobber på sykehuset.", "english": "She works at the hospital."},
            {"norwegian": "Vi jobber sammen på prosjektet.", "english": "We work together on the project."}
        ],
        'lese': [
            {"norwegian": "Jeg leser ei bok om Norge.", "english": "I read a book about Norway."},
            {"norwegian": "Barn lærer å lese på skolen.", "english": "Children learn to read at school."}
        ],
        
        # Body parts
        'hode': [
            {"norwegian": "Jeg har vondt i hodet.", "english": "I have a headache."},
            {"norwegian": "Hun nikker med hodet.", "english": "She nods her head."}
        ],
        'øye': [
            {"norwegian": "Han har blå øyne.", "english": "He has blue eyes."},
            {"norwegian": "Øynene mine er trøtte.", "english": "My eyes are tired."}
        ],
        
        # Animals
        'hund': [
            {"norwegian": "Hunden min heter Max.", "english": "My dog is named Max."},
            {"norwegian": "Vi går tur med hunden.", "english": "We walk the dog."}
        ],
        'katt': [
            {"norwegian": "Katten sover på sofaen.", "english": "The cat sleeps on the sofa."},
            {"norwegian": "Jeg er allergisk mot katter.", "english": "I'm allergic to cats."}
        ],
        
        # Default templates
        'default': [
            {"norwegian": f"Dette er {norwegian}.", "english": f"This is {english}."},
            {"norwegian": f"Jeg liker {norwegian}.", "english": f"I like {english}."}
        ]
    }
    
    sentences = sentence_templates.get(norwegian, sentence_templates['default'])
    
    # Add audio URL placeholders
    for i, sentence in enumerate(sentences):
        sentence["audioUrl"] = f"/audio/sentences/{norwegian.lower()}_{i+1}.mp3"
    
    return sentences

def create_massive_vocabulary():
    """Create 500+ Norwegian words with comprehensive data"""
    
    # Essential vocabulary categories with words
    vocabulary_data = {
        # Verbs (100 words)
        'core-essential': [
            # Basic verbs
            ('eat', 'spise', 1, 250), ('drink', 'drikke', 1, 240), ('sleep', 'sove', 1, 230),
            ('wake up', 'våkne', 2, 180), ('work', 'jobbe', 1, 220), ('study', 'studere', 2, 200),
            ('read', 'lese', 1, 210), ('write', 'skrive', 1, 200), ('speak', 'snakke', 1, 190),
            ('listen', 'høre', 1, 180), ('feel', 'føle', 2, 170), ('think', 'tenke', 1, 160),
            ('love', 'elske', 1, 150), ('hate', 'hate', 2, 140), ('like', 'like', 1, 130),
            ('understand', 'forstå', 2, 120), ('learn', 'lære', 1, 110), ('teach', 'undervise', 3, 100),
            ('travel', 'reise', 1, 190), ('come', 'komme', 1, 180), ('go away', 'dra', 2, 170),
            ('run', 'løpe', 1, 160), ('walk', 'gå', 1, 150), ('drive', 'kjøre', 1, 140),
            ('fly', 'fly', 2, 130), ('swim', 'svømme', 2, 120), ('bike', 'sykle', 2, 110),
            ('buy', 'kjøpe', 1, 200), ('sell', 'selge', 2, 190), ('pay', 'betale', 1, 180),
            ('open', 'åpne', 1, 170), ('close', 'lukke', 1, 160), ('start', 'begynne', 2, 150),
            ('finish', 'slutte', 2, 140), ('help', 'hjelpe', 1, 130), ('ask', 'spørre', 2, 120),
            ('answer', 'svare', 2, 110), ('call', 'ringe', 1, 100), ('wait', 'vente', 1, 90),
            ('find', 'finne', 1, 180), ('lose', 'miste', 2, 170), ('win', 'vinne', 2, 160),
            ('play', 'spille', 1, 150), ('watch', 'se på', 2, 140), ('show', 'vise', 2, 130),
            ('remember', 'huske', 2, 120), ('forget', 'glemme', 2, 110), ('choose', 'velge', 2, 100),
            ('decide', 'bestemme', 3, 90), ('try', 'prøve', 1, 180), ('succeed', 'lykkes', 3, 80),
            ('fail', 'mislykkes', 3, 70), ('hope', 'håpe', 2, 160), ('wish', 'ønske', 2, 150),
            ('need', 'trenge', 1, 140), ('want', 'ville', 1, 130), ('can', 'kunne', 1, 120),
            ('must', 'måtte', 2, 110), ('should', 'burde', 3, 100), ('will', 'skal', 1, 90),
            ('cook', 'lage mat', 2, 180), ('eat breakfast', 'spise frokost', 2, 170),
            ('eat lunch', 'spise lunsj', 2, 160), ('eat dinner', 'spise middag', 2, 150),
            ('clean', 'rydde', 2, 140), ('wash', 'vaske', 1, 130), ('iron', 'stryke', 3, 120),
            ('shop', 'handle', 1, 200), ('visit', 'besøke', 2, 190), ('meet', 'møte', 1, 180),
            ('greet', 'hilse', 2, 170), ('smile', 'smile', 1, 160), ('laugh', 'le', 1, 150),
            ('cry', 'gråte', 2, 140), ('shout', 'rope', 2, 130), ('whisper', 'hviske', 3, 120),
            ('sing', 'synge', 2, 110), ('dance', 'danse', 2, 100), ('draw', 'tegne', 2, 90),
            ('paint', 'male', 2, 180), ('photograph', 'fotografere', 3, 80), ('film', 'filme', 3, 70),
            ('relax', 'slappe av', 2, 160), ('rest', 'hvile', 2, 150), ('exercise', 'trene', 2, 140),
            ('stretch', 'tøye', 3, 130), ('breathe', 'puste', 2, 120), ('cough', 'hoste', 2, 110),
            ('sneeze', 'nyse', 3, 100), ('yawn', 'gjespe', 3, 90), ('blink', 'blinke', 3, 80),
            ('look', 'se', 1, 170), ('search', 'lete', 2, 160), ('discover', 'oppdage', 3, 150),
            ('create', 'skape', 3, 140), ('build', 'bygge', 2, 130), ('repair', 'reparere', 3, 120),
            ('break', 'knekke', 2, 110), ('cut', 'kutte', 2, 100), ('fix', 'fikse', 2, 90),
            ('connect', 'koble', 3, 180), ('disconnect', 'koble fra', 3, 80), ('turn on', 'skru på', 2, 170),
            ('turn off', 'skru av', 2, 160), ('increase', 'øke', 3, 150), ('decrease', 'redusere', 3, 140),
        ],
        
        # Daily life vocabulary (100 words)
        'daily-life': [
            # Body parts
            ('head', 'hode', 1, 250), ('face', 'ansikt', 2, 240), ('eye', 'øye', 1, 230),
            ('nose', 'nese', 1, 220), ('mouth', 'munn', 1, 210), ('tooth', 'tann', 1, 200),
            ('neck', 'hals', 2, 190), ('arm', 'arm', 1, 180), ('hand', 'hånd', 1, 170),
            ('finger', 'finger', 1, 160), ('stomach', 'mage', 2, 150), ('leg', 'ben', 1, 140),
            ('foot', 'fot', 1, 130), ('back', 'rygg', 2, 120), ('heart', 'hjerte', 2, 110),
            ('brain', 'hjerne', 3, 100), ('blood', 'blod', 2, 90), ('bone', 'bein', 2, 180),
            ('skin', 'hud', 2, 170), ('hair', 'hår', 1, 160), ('ear', 'øre', 1, 150),
            ('shoulder', 'skulder', 2, 140), ('chest', 'bryst', 2, 130), ('knee', 'kne', 2, 120),
            ('elbow', 'albue', 3, 110), ('wrist', 'håndledd', 3, 100), ('ankle', 'ankel', 3, 90),
            ('thumb', 'tommel', 3, 180), ('lip', 'lepp', 2, 170), ('tongue', 'tunge', 2, 160),
            
            # Clothing
            ('clothes', 'klær', 1, 250), ('shirt', 'skjorte', 1, 240), ('pants', 'bukse', 1, 230),
            ('dress', 'kjole', 1, 220), ('jacket', 'jakke', 1, 210), ('shoes', 'sko', 1, 200),
            ('socks', 'sokker', 1, 190), ('hat', 'hatt', 1, 180), ('gloves', 'hansker', 2, 170),
            ('belt', 'belte', 2, 160), ('watch', 'klokke', 1, 150), ('ring', 'ring', 1, 140),
            ('necklace', 'halskjede', 3, 130), ('glasses', 'briller', 2, 120), ('sunglasses', 'solbriller', 2, 110),
            ('underwear', 'undertøy', 2, 200), ('bra', 'brystholder', 3, 100), ('tie', 'slips', 2, 190),
            ('scarf', 'skjerf', 2, 180), ('coat', 'frakk', 2, 170), ('sweater', 'genser', 2, 160),
            ('t-shirt', 'T-skjorte', 1, 150), ('jeans', 'jeans', 1, 140), ('skirt', 'skjørt', 2, 130),
            ('shorts', 'shorts', 1, 120), ('pajamas', 'pyjamas', 2, 110), ('swimsuit', 'badedrakt', 3, 100),
            ('uniform', 'uniform', 3, 90), ('costume', 'kostyme', 3, 180), ('suit', 'dress', 3, 170),
            
            # Household items
            ('house', 'hus', 1, 250), ('room', 'rom', 1, 240), ('kitchen', 'kjøkken', 1, 230),
            ('bedroom', 'soverom', 1, 220), ('bathroom', 'bad', 1, 210), ('living room', 'stue', 1, 200),
            ('dining room', 'spisestue', 2, 190), ('office', 'kontor', 2, 180), ('garage', 'garasje', 2, 170),
            ('garden', 'hage', 1, 160), ('balcony', 'balkong', 2, 150), ('stairs', 'trapp', 2, 140),
            ('door', 'dør', 1, 130), ('window', 'vindu', 1, 120), ('wall', 'vegg', 1, 110),
            ('floor', 'gulv', 1, 200), ('ceiling', 'tak', 2, 190), ('roof', 'tak', 2, 180),
            ('furniture', 'møbler', 2, 170), ('table', 'bord', 1, 160), ('chair', 'stol', 1, 150),
            ('bed', 'seng', 1, 140), ('sofa', 'sofa', 1, 130), ('closet', 'skap', 1, 120),
            ('mirror', 'speil', 2, 110), ('lamp', 'lampe', 1, 100), ('television', 'fjernsyn', 2, 90),
            ('computer', 'datamaskin', 2, 180), ('phone', 'telefon', 1, 170), ('refrigerator', 'kjøleskap', 2, 160),
        ],
        
        # Nature and animals (80 words)
        'nature-environment': [
            # Weather and nature
            ('sun', 'sol', 1, 250), ('moon', 'måne', 1, 240), ('star', 'stjerne', 1, 230),
            ('sky', 'himmel', 1, 220), ('cloud', 'sky', 1, 210), ('rain', 'regn', 1, 200),
            ('snow', 'snø', 1, 190), ('wind', 'vind', 1, 180), ('storm', 'storm', 2, 170),
            ('thunder', 'torden', 3, 160), ('lightning', 'lyn', 3, 150), ('rainbow', 'regnbue', 2, 140),
            ('ice', 'is', 1, 130), ('frost', 'frost', 2, 120), ('fog', 'tåke', 2, 110),
            ('sunshine', 'solskinn', 2, 200), ('shadow', 'skygge', 2, 190), ('temperature', 'temperatur', 3, 180),
            
            # Animals
            ('dog', 'hund', 1, 250), ('cat', 'katt', 1, 240), ('bird', 'fugl', 1, 230),
            ('fish', 'fisk', 1, 220), ('horse', 'hest', 1, 210), ('cow', 'ku', 1, 200),
            ('pig', 'gris', 1, 190), ('sheep', 'sau', 2, 180), ('goat', 'geit', 2, 170),
            ('duck', 'and', 2, 160), ('chicken', 'kylling', 1, 150), ('bear', 'bjørn', 2, 140),
            ('wolf', 'ulv', 2, 130), ('fox', 'rev', 2, 120), ('deer', 'hjort', 2, 110),
            ('elk', 'elg', 2, 200), ('reindeer', 'rein', 2, 190), ('mouse', 'mus', 1, 180),
            ('rat', 'rotte', 2, 170), ('rabbit', 'kanin', 2, 160), ('squirrel', 'ekorn', 3, 150),
            ('owl', 'ugle', 2, 140), ('eagle', 'ørn', 3, 130), ('seagull', 'måke', 2, 120),
            ('whale', 'hval', 2, 110), ('seal', 'sel', 2, 100), ('dolphin', 'delfin', 3, 90),
            ('shark', 'hai', 2, 180), ('salmon', 'laks', 2, 170), ('cod', 'torsk', 3, 160),
            
            # Plants and landscape
            ('tree', 'tre', 1, 250), ('forest', 'skog', 1, 240), ('flower', 'blomst', 1, 230),
            ('grass', 'gress', 1, 220), ('plant', 'plante', 1, 210), ('leaf', 'blad', 2, 200),
            ('root', 'rot', 2, 190), ('branch', 'gren', 2, 180), ('seed', 'frø', 2, 170),
            ('mountain', 'fjell', 1, 160), ('hill', 'bakke', 2, 150), ('valley', 'dal', 2, 140),
            ('river', 'elv', 1, 130), ('lake', 'innsjø', 2, 120), ('sea', 'hav', 1, 110),
            ('ocean', 'hav', 1, 200), ('beach', 'strand', 1, 190), ('island', 'øy', 2, 180),
            ('rock', 'stein', 1, 170), ('sand', 'sand', 1, 160), ('earth', 'jord', 2, 150),
            ('field', 'åker', 2, 140), ('farm', 'gård', 1, 130), ('park', 'park', 1, 120),
        ],
        
        # Food and dining (70 words)
        'food-dining': [
            # Basic foods
            ('breakfast', 'frokost', 1, 250), ('lunch', 'lunsj', 1, 240), ('dinner', 'middag', 1, 230),
            ('snack', 'mellommåltid', 3, 220), ('meal', 'måltid', 2, 210), ('recipe', 'oppskrift', 2, 200),
            ('ingredient', 'ingrediens', 3, 190), ('flour', 'mel', 2, 180), ('sugar', 'sukker', 1, 170),
            ('salt', 'salt', 1, 160), ('pepper', 'pepper', 1, 150), ('oil', 'olje', 1, 140),
            ('butter', 'smør', 1, 130), ('cream', 'fløte', 2, 120), ('yogurt', 'yoghurt', 2, 110),
            ('cheese', 'ost', 1, 200), ('meat', 'kjøtt', 1, 190), ('beef', 'storfekjøtt', 3, 180),
            ('pork', 'svinekjøtt', 3, 170), ('chicken', 'kylling', 1, 160), ('turkey', 'kalkun', 3, 150),
            ('sausage', 'pølse', 2, 140), ('ham', 'skinke', 2, 130), ('bacon', 'bacon', 2, 120),
            ('vegetables', 'grønnsaker', 2, 250), ('salad', 'salat', 1, 240), ('tomato', 'tomat', 1, 230),
            ('cucumber', 'agurk', 2, 220), ('onion', 'løk', 1, 210), ('garlic', 'hvitløk', 2, 200),
            ('potato', 'potet', 1, 190), ('carrot', 'gulrot', 1, 180), ('cabbage', 'kål', 2, 170),
            ('broccoli', 'brokkoli', 2, 160), ('spinach', 'spinat', 3, 150), ('lettuce', 'salat', 1, 140),
            ('fruits', 'frukt', 1, 230), ('apple', 'eple', 1, 220), ('banana', 'banan', 1, 210),
            ('orange', 'appelsin', 2, 200), ('lemon', 'sitron', 2, 190), ('grape', 'drue', 2, 180),
            ('strawberry', 'jordbær', 2, 170), ('blueberry', 'blåbær', 2, 160), ('raspberry', 'bringebær', 3, 150),
            ('pear', 'pære', 2, 140), ('peach', 'fersken', 3, 130), ('plum', 'plomme', 3, 120),
            
            # Cooking and kitchen
            ('cook', 'kokk', 2, 250), ('kitchen', 'kjøkken', 1, 240), ('stove', 'komfyr', 2, 230),
            ('oven', 'ovn', 1, 220), ('microwave', 'mikrobølgeovn', 3, 210), ('refrigerator', 'kjøleskap', 2, 200),
            ('freezer', 'fryser', 2, 190), ('dishwasher', 'oppvaskmaskin', 3, 180), ('sink', 'vask', 1, 170),
            ('pot', 'gryte', 2, 160), ('pan', 'panne', 1, 150), ('plate', 'tallerken', 1, 140),
            ('bowl', 'bolle', 1, 130), ('cup', 'kopp', 1, 120), ('glass', 'glass', 1, 110),
            ('knife', 'kniv', 1, 200), ('fork', 'gaffel', 1, 190), ('spoon', 'skje', 1, 180),
            ('napkin', 'serviett', 2, 170), ('menu', 'meny', 2, 160), ('restaurant', 'restaurant', 2, 150),
            ('waiter', 'kelner', 3, 140), ('tip', 'tips', 2, 130), ('bill', 'regning', 2, 120),
        ],
        
        # Transportation and travel (40 words)
        'travel-transport': [
            ('car', 'bil', 1, 250), ('bus', 'buss', 1, 240), ('train', 'tog', 1, 230),
            ('plane', 'fly', 1, 220), ('boat', 'båt', 1, 210), ('bicycle', 'sykkel', 1, 200),
            ('motorcycle', 'motorsykkel', 3, 190), ('taxi', 'taxi', 1, 180), ('subway', 'T-bane', 2, 170),
            ('tram', 'trikk', 2, 160), ('ferry', 'ferge', 2, 150), ('ship', 'skip', 2, 140),
            ('airport', 'flyplass', 2, 130), ('station', 'stasjon', 2, 120), ('ticket', 'billett', 2, 110),
            ('passport', 'pass', 2, 200), ('luggage', 'bagasje', 2, 190), ('suitcase', 'koffert', 2, 180),
            ('map', 'kart', 1, 170), ('direction', 'retning', 2, 160), ('north', 'nord', 1, 150),
            ('south', 'sør', 1, 140), ('east', 'øst', 1, 130), ('west', 'vest', 1, 120),
            ('left', 'venstre', 1, 110), ('right', 'høyre', 1, 100), ('straight', 'rett frem', 2, 90),
            ('turn', 'sving', 2, 180), ('stop', 'stopp', 1, 170), ('go', 'kjør', 1, 160),
            ('traffic', 'trafikk', 2, 150), ('road', 'vei', 1, 140), ('street', 'gate', 1, 130),
            ('bridge', 'bro', 1, 120), ('tunnel', 'tunnel', 2, 110), ('parking', 'parkering', 2, 100),
            ('gas station', 'bensinstation', 3, 190), ('hotel', 'hotell', 1, 180), ('hostel', 'vandrerhjem', 3, 170),
            ('vacation', 'ferie', 1, 160),
        ],
        
        # Technology and modern life (50 words)
        'technology-modern': [
            ('computer', 'datamaskin', 2, 250), ('laptop', 'bærbar', 2, 240), ('phone', 'telefon', 1, 230),
            ('mobile', 'mobil', 1, 220), ('tablet', 'nettbrett', 3, 210), ('internet', 'internett', 2, 200),
            ('website', 'nettside', 2, 190), ('email', 'e-post', 2, 180), ('password', 'passord', 2, 170),
            ('wifi', 'wifi', 1, 160), ('bluetooth', 'bluetooth', 3, 150), ('app', 'app', 1, 140),
            ('software', 'programvare', 3, 130), ('hardware', 'maskinvare', 3, 120), ('download', 'laste ned', 2, 110),
            ('upload', 'laste opp', 2, 200), ('file', 'fil', 2, 190), ('folder', 'mappe', 2, 180),
            ('document', 'dokument', 2, 170), ('photo', 'bilde', 1, 160), ('video', 'video', 1, 150),
            ('music', 'musikk', 1, 140), ('game', 'spill', 1, 130), ('social media', 'sosiale medier', 3, 120),
            ('facebook', 'facebook', 1, 110), ('instagram', 'instagram', 2, 100), ('twitter', 'twitter', 2, 90),
            ('youtube', 'youtube', 2, 180), ('google', 'google', 1, 170), ('search', 'søk', 1, 160),
            ('keyboard', 'tastatur', 2, 150), ('mouse', 'mus', 1, 140), ('screen', 'skjerm', 1, 130),
            ('speaker', 'høyttaler', 2, 120), ('headphones', 'hodetelefoner', 3, 110), ('camera', 'kamera', 2, 100),
            ('battery', 'batteri', 2, 190), ('charger', 'lader', 2, 180), ('cable', 'kabel', 2, 170),
            ('printer', 'skriver', 2, 160), ('scanner', 'skanner', 3, 150), ('router', 'ruter', 3, 140),
            ('server', 'server', 3, 130), ('cloud', 'sky', 2, 120), ('backup', 'sikkerhetskopi', 3, 110),
            ('virus', 'virus', 3, 100), ('spam', 'spam', 2, 90), ('update', 'oppdatering', 3, 180),
            ('upgrade', 'oppgradering', 3, 170), ('install', 'installere', 2, 160), ('delete', 'slette', 2, 150),
        ],
        
        # Health and emotions (40 words)  
        'health-emotions': [
            ('health', 'helse', 1, 250), ('sick', 'syk', 1, 240), ('healthy', 'frisk', 1, 230),
            ('doctor', 'lege', 1, 220), ('nurse', 'sykepleier', 2, 210), ('hospital', 'sykehus', 1, 200),
            ('medicine', 'medisin', 2, 190), ('pill', 'pille', 2, 180), ('pain', 'smerte', 2, 170),
            ('headache', 'hodepine', 2, 160), ('fever', 'feber', 2, 150), ('cold', 'forkjølelse', 2, 140),
            ('cough', 'hoste', 2, 130), ('flu', 'influensa', 3, 120), ('allergy', 'allergi', 3, 110),
            ('tired', 'trøtt', 1, 200), ('energy', 'energi', 2, 190), ('sleep', 'søvn', 1, 180),
            ('dream', 'drøm', 2, 170), ('nightmare', 'mareritt', 3, 160), ('stress', 'stress', 2, 150),
            ('relax', 'slappe av', 2, 140), ('exercise', 'trening', 2, 130), ('diet', 'kosthold', 3, 120),
            ('emotion', 'følelse', 2, 250), ('happy', 'glad', 1, 240), ('sad', 'trist', 1, 230),
            ('angry', 'sint', 1, 220), ('scared', 'redd', 1, 210), ('excited', 'spent', 1, 200),
            ('nervous', 'nervøs', 2, 190), ('calm', 'rolig', 1, 180), ('worried', 'bekymret', 2, 170),
            ('surprised', 'overrasket', 2, 160), ('confused', 'forvirret', 3, 150), ('proud', 'stolt', 2, 140),
            ('embarrassed', 'flau', 2, 130), ('jealous', 'sjalu', 3, 120), ('lonely', 'ensom', 2, 110),
            ('love', 'kjærlighet', 1, 200), ('friendship', 'vennskap', 2, 190), ('trust', 'tillit', 3, 180),
        ]
    }
    
    # Load current enhanced vocabulary
    with open('data/enhanced-vocabulary.json', 'r', encoding='utf-8') as f:
        enhanced_data = json.load(f)
    
    # Keep existing words and start with next ID
    existing_ids = {word['id'] for word in enhanced_data['words']}
    next_id = max(existing_ids) + 1 if existing_ids else 1
    
    new_words = []
    
    # Process all vocabulary categories
    for category, words in vocabulary_data.items():
        for english, norwegian, difficulty, frequency in words:
            if next_id > 1000:  # Limit to prevent huge file
                break
                
            enhanced_word = {
                "id": next_id,
                "english": english,
                "norwegian": norwegian,
                "pronunciation": get_ipa_pronunciation(norwegian),
                "category": category,
                "difficulty": difficulty,
                "frequency": frequency,
                "associations": create_mnemonic_associations(english, norwegian, category),
                "contexts": ["daily", "conversation", "essential"],
                "exampleSentences": create_example_sentences(english, norwegian, category),
                "relatedWords": [],  # Could be populated with semantic analysis
                "audioUrl": f"/audio/words/{norwegian.lower().replace('/', '_').replace(' ', '_')}.mp3",
                "imageUrl": f"/images/words/{norwegian.lower().replace('/', '_').replace(' ', '_')}.jpg",
                "tags": ["essential", "expanded"]
            }
            
            new_words.append(enhanced_word)
            next_id += 1
    
    # Add new words to enhanced data
    enhanced_data['words'].extend(new_words)
    
    # Update metadata
    enhanced_data['metadata']['totalWords'] = len(enhanced_data['words'])
    enhanced_data['metadata']['lastUpdated'] = "2025-01-13"
    enhanced_data['metadata']['description'] = f"Comprehensive Norwegian vocabulary with {len(enhanced_data['words'])} words and mnemonic associations"
    
    # Write back to file
    with open('data/enhanced-vocabulary.json', 'w', encoding='utf-8') as f:
        json.dump(enhanced_data, f, ensure_ascii=False, indent=2)
    
    print(f"Successfully expanded vocabulary!")
    print(f"Added {len(new_words)} new words")
    print(f"Total words now: {len(enhanced_data['words'])}")
    print(f"Categories: {len(set(word['category'] for word in enhanced_data['words']))}")
    
    return len(new_words)

if __name__ == "__main__":
    create_massive_vocabulary()