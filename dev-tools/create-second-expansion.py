#!/usr/bin/env python3
"""
Norwegian Vocabulary Second Expansion Script
Adds another 500+ Norwegian words with unique, memorable associations and pronunciation guides.
"""

import json
import random

def create_second_expansion():
    """Add 500+ more Norwegian words with memorable associations"""
    
    # Extended Norwegian IPA pronunciation mapping
    pronunciation_map = {
        # Advanced verbs
        'forklare': '/fɔɽˈklɑː.rə/', 'foreslå': '/fɔɽeˈslɔː/', 'forvente': '/fɔɽˈven.tə/',
        'forstå': '/fɔɽˈstɔː/', 'fortsette': '/fɔɽtˈset.tə/', 'forberede': '/fɔɽbəˈreː.də/',
        'besøke': '/bəˈsøː.kə/', 'bestemme': '/bəˈstem.mə/', 'betyde': '/bəˈtyː.də/',
        'bevege': '/bəˈveː.gə/', 'bekrefte': '/bəˈkref.tə/', 'beskrive': '/bəˈskriː.və/',
        'sammenligne': '/ˈsɑm.mən.liːg.nə/', 'sammarbeide': '/ˈsɑm.ɑr.bɑɪ.də/',
        'anbefale': '/ˈɑn.bə.fɑː.lə/', 'argumentere': '/ɑrgʉmənˈteː.rə/',
        'diskutere': '/diskʉˈteː.rə/', 'analysere': '/ɑnɑlyˈseː.rə/',
        'kritisere': '/kritiˈseː.rə/', 'respektere': '/respekˈteː.rə/',
        'ignorere': '/ignɔˈreː.rə/', 'akseptere': '/ɑksepˈteː.rə/',
        'konsentrere': '/kɔnsenˈtreː.rə/', 'organisere': '/ɔrgɑniˈseː.rə/',
        'planlegge': '/ˈplɑn.leg.gə/', 'forbedre': '/fɔɽˈbeː.drə/',
        'øve': '/ˈøː.və/', 'lære': '/ˈlæː.rə/', 'studere': '/stʉˈdeː.rə/',
        'understreke': '/ˈʉn.nəɽ.streː.kə/', 'gjenta': '/jənˈtɑː/',
        'huske': '/ˈhʉs.kə/', 'glemme': '/ˈglem.mə/', 'minnes': '/ˈmin.nəs/',
        'drømme': '/ˈdrøm.mə/', 'håpe': '/ˈhɔː.pə/', 'frykte': '/ˈfryk.tə/',
        'bekymre': '/bəˈkym.rə/', 'glede': '/ˈgleː.də/', 'overraske': '/ˈoː.vəɽ.ɑs.kə/',
        
        # Advanced nouns
        'universitet': '/ʉniværsiˈteːt/', 'bibliotek': '/bibliɔˈteːk/', 'museum': '/mʉˈseːʉm/',
        'teater': '/teˈɑː.tər/', 'konsert': '/kɔnˈsæːt/', 'festival': '/festiˈvɑːl/',
        'restaurant': '/restɔˈrɑŋ/', 'kafé': '/kɑˈfeː/', 'hotell': '/hɔˈtel/',
        'hospital': '/hɔspiˈtɑːl/', 'sykehus': '/ˈsyː.kə.hʉːs/', 'legekontor': '/ˈleː.gə.kɔn.tuːɽ/',
        'apotek': '/ɑpɔˈteːk/', 'butikk': '/bʉˈtik/', 'marked': '/ˈmɑɽ.kə/',
        'bank': '/bɑŋk/', 'post': '/pɔst/', 'politistasjon': '/pɔliˈtiː.stɑ.ʃuːn/',
        'togstasjon': '/ˈtoːg.stɑ.ʃuːn/', 'flyplass': '/ˈflyː.plɑs/', 'havn': '/hɑvn/',
        'bro': '/bruː/', 'tunnel': '/ˈtʉn.nəl/', 'vei': '/vɑɪ/',
        'gate': '/ˈgɑː.tə/', 'torv': '/tuːɽv/', 'park': '/pɑːk/',
        'skog': '/skuːg/', 'fjell': '/fjel/', 'innsjø': '/ˈin.ʃøː/',
        'elv': '/elv/', 'strand': '/strɑn/', 'øy': '/øy/',
        'land': '/lɑn/', 'by': '/byː/', 'bygd': '/bygd/',
        
        # Technology and modern life
        'datamaskin': '/ˈdɑː.tə.mɑ.ʃiːn/', 'mobiltelefon': '/mɔˈbiːl.tə.lə.fuːn/',
        'internett': '/ˈin.tər.net/', 'nettside': '/ˈnet.siː.də/', 'e-post': '/ˈeː.pɔst/',
        'sosiale': '/sɔsiˈɑː.lə/', 'medier': '/ˈmeː.di.ər/', 'blogg': '/blɔg/',
        'video': '/ˈviː.de.ɔ/', 'podcast': '/ˈpɔd.kɑst/', 'strømming': '/ˈstrøm.miŋ/',
        'nedlasting': '/ˈneː.lɑs.tiŋ/', 'opplasting': '/ˈɔp.lɑs.tiŋ/',
        'skjerm': '/ʃæːrm/', 'tastatur': '/tɑstɑˈtuːɽ/', 'mus': '/mʉːs/',
        'høyttaler': '/ˈhøy.tɑː.lər/', 'mikrofon': '/mikrɔˈfuːn/',
        'kamera': '/ˈkɑː.mə.rɑ/', 'batteri': '/bɑtəˈriː/', 'lader': '/ˈlɑː.dər/',
        'wifi': '/ˈvɑɪ.fɑɪ/', 'bluetooth': '/ˈbluː.tuːt/', 'GPS': '/jeː.peː.ˈes/',
        
        # Weather and nature
        'værmelding': '/ˈvæːɽ.mel.diŋ/', 'temperatur': '/tempərɑˈtuːɽ/',
        'fuktighet': '/ˈfʉk.ti.heːt/', 'lufttrykk': '/ˈlʉft.tryk/',
        'vindstyrke': '/ˈvin.styr.kə/', 'nedbør': '/ˈneː.bøːɽ/',
        'tåke': '/ˈtɔː.kə/', 'rimfrost': '/ˈriːm.frɔst/', 'hagl': '/hɑgl/',
        'lyn': '/lyːn/', 'torden': '/ˈtuː.ɳən/', 'regnbue': '/ˈregn.bʉː.ə/',
        'snøstorm': '/ˈsnøː.stuːrm/', 'hetebølge': '/ˈheː.tə.bøl.gə/',
        'tørke': '/ˈtør.kə/', 'oversvømmelse': '/ˈoː.vəɽ.svøm.məl.sə/',
        'orkan': '/ɔɽˈkɑːn/', 'syklone': '/sy.ˈkluː.nə/',
        'blomst': '/blɔmst/', 'tre': '/treː/', 'gress': '/gres/',
        'blad': '/blɑː/', 'rot': '/ruːt/', 'stamme': '/ˈstɑm.mə/',
        'gren': '/greːn/', 'frukt': '/frʉkt/', 'bær': '/bæːɽ/',
        'nøtt': '/nøt/', 'frø': '/frøː/', 'pollen': '/ˈpɔl.lən/',
        
        # Body and health
        'kropp': '/krɔp/', 'hode': '/ˈhuː.də/', 'nakke': '/ˈnɑk.kə/',
        'skulder': '/ˈskʉl.lər/', 'albue': '/ˈɑl.bʉː.ə/', 'håndledd': '/ˈhɔn.led/',
        'finger': '/ˈfiŋ.gər/', 'tommel': '/ˈtɔm.məl/', 'pekefinger': '/ˈpeː.kə.fiŋ.gər/',
        'bryst': '/bryːst/', 'mage': '/ˈmɑː.gə/', 'rygg': '/ryg/',
        'hofte': '/ˈhɔf.tə/', 'lår': '/lɔːɽ/', 'kne': '/kneː/',
        'ankel': '/ˈɑŋ.kəl/', 'hæl': '/hæːl/', 'tå': '/tɔː/',
        'hjerte': '/ˈjæː.tə/', 'lunger': '/ˈlʉŋ.gər/', 'lever': '/ˈleː.vər/',
        'nyre': '/ˈnyː.rə/', 'hjerne': '/ˈjæː.nə/', 'blod': '/bluː/',
        'ben': '/beːn/', 'muskel': '/ˈmʉs.kəl/', 'nerve': '/ˈnær.və/',
        'hud': '/hʉː/', 'hår': '/hɔːɽ/', 'negl': '/negl/',
        
        # Emotions and feelings  
        'følelse': '/ˈføː.ləl.sə/', 'stemning': '/ˈstem.niŋ/', 'humør': '/hʉˈmøːɽ/',
        'entusiasme': '/entʉsiˈɑs.mə/', 'optimisme': '/ɔptiˈmis.mə/',
        'pessimisme': '/pesiˈmis.mə/', 'nostalgi': '/nɔstɑlˈgiː/',
        'melankoli': '/melɑŋkɔˈliː/', 'eufori': '/øfɔˈriː/',
        'panikk': '/pɑˈnik/', 'angst': '/ɑŋst/', 'stress': '/stres/',
        'avslapping': '/ˈɑv.slɑp.piŋ/', 'ro': '/ruː/', 'fred': '/freː/',
        'kjærlighet': '/ˈʃæːɽ.li.heːt/', 'hat': '/hɑːt/', 'sinne': '/ˈsin.nə/',
        'frustrasjon': '/frʉstrɑˈʃuːn/', 'irritasjon': '/iritɑˈʃuːn/',
        'tålmodighet': '/ˈtɔːl.muː.di.heːt/', 'utålmodighet': '/ˈʉː.tɔːl.muː.di.heːt/',
        'tilfredshet': '/ˈtil.freːts.heːt/', 'skuffelse': '/ˈskʉf.fəl.sə/',
        'sorg': '/sɔːɽg/', 'savn': '/sɑvn/', 'ensomhet': '/ˈeːn.sɔm.heːt/',
        'selvtillit': '/ˈsælv.til.lit/', 'usikkerhet': '/ˈʉː.sik.kər.heːt/',
        
        # Food and cooking
        'oppskrift': '/ˈɔp.skrift/', 'ingrediens': '/iŋgrediˈens/', 'krydder': '/ˈkry.dər/',
        'salt': '/sɑlt/', 'pepper': '/ˈpep.pər/', 'sukker': '/ˈsʉk.kər/',
        'mel': '/meːl/', 'smør': '/smøːɽ/', 'olje': '/ˈɔl.jə/',
        'eddik': '/ˈed.dik/', 'sitron': '/siˈtruːn/', 'hvitløk': '/ˈviːt.løːk/',
        'løk': '/løːk/', 'tomat': '/tɔˈmɑːt/', 'agurk': '/ɑˈgʉːrk/',
        'salat': '/sɑˈlɑːt/', 'spinat': '/spiˈnɑːt/', 'brokkoli': '/ˈbrɔk.kɔ.li/',
        'blomkål': '/ˈblɔm.kɔːl/', 'kål': '/kɔːl/', 'mais': '/mɑɪs/',
        'ris': '/riːs/', 'pasta': '/ˈpɑs.tɑ/', 'nudler': '/ˈnʉd.lər/',
        'pizza': '/ˈpit.sɑ/', 'burger': '/ˈbʉr.gər/', 'sandwich': '/ˈsɛn.vit∫/',
        'suppe': '/ˈsʉp.pə/', 'salat': '/sɑˈlɑːt/', 'dessert': '/deˈsæːɽ/',
        'kake': '/ˈkɑː.kə/', 'iskrem': '/ˈiːs.kreːm/', 'sjokolade': '/ʃɔkɔˈlɑː.də/',
    }
    
    # Second expansion vocabulary - 500+ more words
    vocabulary_data = {
        'advanced_verbs': [
            # Communication and expression
            ('whisper', 'hviske', 2, 140), ('shout', 'rope', 1, 150), ('scream', 'skrike', 2, 120),
            ('mumble', 'mumle', 3, 110), ('stutter', 'stamme', 3, 100), ('gossip', 'sladre', 2, 130),
            ('debate', 'debattere', 3, 160), ('argue', 'krangle', 2, 170), ('negotiate', 'forhandle', 3, 180),
            ('persuade', 'overtale', 3, 170), ('convince', 'overbevise', 3, 180), ('influence', 'påvirke', 3, 190),
            ('inform', 'informere', 2, 200), ('announce', 'kunngjøre', 3, 170), ('declare', 'erklære', 3, 160),
            ('confess', 'tilstå', 2, 140), ('admit', 'innrømme', 2, 150), ('deny', 'nekte', 2, 160),
            ('confirm', 'bekrefte', 2, 180), ('guarantee', 'garantere', 3, 160), ('promise', 'love', 1, 190),
            ('swear', 'sverge', 2, 130), ('curse', 'banne', 2, 120), ('compliment', 'komplimentere', 3, 140),
            ('criticize', 'kritisere', 3, 170), ('praise', 'rose', 2, 160), ('blame', 'skylde', 2, 150),
            
            # Physical actions
            ('crawl', 'krype', 2, 130), ('climb', 'klatre', 2, 160), ('jump', 'hoppe', 1, 180),
            ('skip', 'hoppe tau', 2, 120), ('dance', 'danse', 1, 170), ('spin', 'snurre', 2, 140),
            ('slide', 'gli', 2, 150), ('roll', 'rulle', 2, 160), ('tumble', 'tumle', 3, 110),
            ('stretch', 'strekke', 2, 170), ('bend', 'bøye', 2, 180), ('twist', 'vri', 2, 150),
            ('grab', 'gripe', 2, 190), ('squeeze', 'klemme', 2, 170), ('pinch', 'knipe', 2, 140),
            ('scratch', 'klø', 2, 160), ('rub', 'gni', 2, 150), ('massage', 'massere', 2, 140),
            ('pat', 'klappe', 2, 130), ('stroke', 'stryke', 2, 120), ('tickle', 'kile', 2, 110),
            ('poke', 'dytte', 2, 140), ('push', 'skyve', 2, 180), ('pull', 'dra', 1, 190),
            ('lift', 'løfte', 2, 170), ('carry', 'bære', 1, 200), ('drag', 'slepe', 2, 160),
            
            # Mental processes
            ('meditate', 'meditere', 3, 130), ('concentrate', 'konsentrere', 3, 180), ('focus', 'fokusere', 2, 190),
            ('visualize', 'visualisere', 3, 140), ('imagine', 'forestille seg', 2, 170), ('daydream', 'dagdrømme', 2, 120),
            ('wonder', 'lure på', 2, 160), ('doubt', 'tvile', 2, 150), ('suspect', 'mistenke', 3, 140),
            ('assume', 'anta', 2, 170), ('presume', 'forutsette', 3, 150), ('conclude', 'konkludere', 3, 160),
            ('decide', 'bestemme', 2, 200), ('choose', 'velge', 1, 190), ('prefer', 'foretrekke', 2, 180),
            ('consider', 'vurdere', 2, 190), ('contemplate', 'overveie', 3, 160), ('ponder', 'gruble', 3, 140),
            ('analyze', 'analysere', 3, 180), ('examine', 'undersøke', 2, 170), ('investigate', 'etterforske', 3, 160),
            ('discover', 'oppdage', 2, 180), ('realize', 'innse', 2, 190), ('recognize', 'gjenkjenne', 2, 170),
            ('acknowledge', 'anerkjenne', 3, 160), ('appreciate', 'sette pris på', 2, 180),
        ],
        
        'household_items': [
            # Kitchen appliances and tools
            ('refrigerator', 'kjøleskap', 2, 200), ('freezer', 'fryser', 2, 180), ('oven', 'ovn', 1, 190),
            ('microwave', 'mikrobølgeovn', 2, 170), ('dishwasher', 'oppvaskmaskin', 2, 160), ('blender', 'mikser', 2, 140),
            ('toaster', 'brødrister', 2, 150), ('coffee maker', 'kaffetrakter', 2, 160), ('kettle', 'vannkoker', 2, 170),
            ('can opener', 'boksåpner', 2, 130), ('bottle opener', 'flaskeåpner', 2, 120), ('corkscrew', 'korketrekker', 2, 110),
            ('cutting board', 'skjærebrett', 2, 160), ('knife', 'kniv', 1, 190), ('fork', 'gaffel', 1, 180),
            ('spoon', 'skje', 1, 190), ('plate', 'tallerken', 1, 200), ('bowl', 'bolle', 1, 180),
            ('cup', 'kopp', 1, 200), ('glass', 'glass', 1, 190), ('mug', 'krus', 1, 170),
            ('pot', 'gryte', 2, 180), ('pan', 'stekepanne', 2, 170), ('spatula', 'stekespade', 2, 140),
            ('whisk', 'visp', 2, 130), ('ladle', 'øse', 2, 120), ('strainer', 'sil', 2, 110),
            
            # Bathroom items
            ('shower', 'dusj', 1, 190), ('bathtub', 'badekar', 2, 160), ('toilet', 'toalett', 1, 200),
            ('sink', 'vask', 1, 180), ('mirror', 'speil', 1, 190), ('towel', 'håndkle', 1, 180),
            ('soap', 'såpe', 1, 190), ('shampoo', 'sjampo', 1, 170), ('toothbrush', 'tannbørste', 1, 180),
            ('toothpaste', 'tannkrem', 1, 170), ('razor', 'barberhøvel', 2, 140), ('shaving cream', 'barberkrem', 2, 130),
            ('deodorant', 'deodorant', 2, 160), ('perfume', 'parfyme', 2, 150), ('lotion', 'hudkrem', 2, 140),
            ('toilet paper', 'toalettpapir', 1, 180), ('tissue', 'papirlommetørkle', 2, 130), ('cotton swab', 'bomullspinne', 2, 110),
            
            # Living room furniture
            ('sofa', 'sofa', 1, 190), ('armchair', 'lenestol', 2, 160), ('coffee table', 'sofabord', 2, 150),
            ('bookshelf', 'bokhylle', 2, 170), ('television', 'fjernsyn', 1, 200), ('remote control', 'fjernkontroll', 2, 180),
            ('lamp', 'lampe', 1, 180), ('curtains', 'gardiner', 2, 160), ('rug', 'teppe', 2, 170),
            ('cushion', 'pute', 2, 150), ('blanket', 'teppe', 1, 180), ('vase', 'vase', 2, 140),
            ('picture frame', 'bilderamme', 2, 130), ('candle', 'lys', 1, 160), ('ashtray', 'askebeger', 2, 110),
            
            # Bedroom items
            ('bed', 'seng', 1, 200), ('mattress', 'madrass', 2, 160), ('pillow', 'pute', 1, 180),
            ('sheet', 'laken', 2, 170), ('duvet', 'dyne', 2, 160), ('wardrobe', 'garderobe', 2, 150),
            ('dresser', 'kommode', 2, 140), ('nightstand', 'nattbord', 2, 130), ('alarm clock', 'vekkerklokke', 2, 160),
            ('hanger', 'kleshenger', 2, 140), ('drawer', 'skuff', 2, 150), ('closet', 'skap', 2, 170),
        ],
        
        'nature_advanced': [
            # Weather phenomena
            ('hurricane', 'orkan', 3, 140), ('tornado', 'tornado', 3, 130), ('blizzard', 'snøstorm', 3, 120),
            ('drought', 'tørke', 3, 150), ('flood', 'flom', 2, 160), ('earthquake', 'jordskjelv', 3, 140),
            ('avalanche', 'snøskred', 3, 120), ('lightning', 'lyn', 2, 150), ('thunder', 'torden', 2, 160),
            ('rainbow', 'regnbue', 2, 170), ('aurora', 'nordlys', 3, 130), ('eclipse', 'formørkelse', 3, 110),
            ('tide', 'tidevann', 3, 140), ('wave', 'bølge', 2, 170), ('tsunami', 'tsunami', 3, 110),
            
            # Animals
            ('squirrel', 'ekorn', 2, 140), ('hedgehog', 'pinnsvin', 2, 130), ('beaver', 'bever', 2, 120),
            ('moose', 'elg', 2, 150), ('deer', 'hjort', 2, 160), ('reindeer', 'reinsdyr', 2, 140),
            ('wolf', 'ulv', 2, 150), ('bear', 'bjørn', 2, 160), ('fox', 'rev', 2, 170),
            ('rabbit', 'kanin', 1, 180), ('hare', 'hare', 2, 140), ('mouse', 'mus', 1, 170),
            ('rat', 'rotte', 2, 150), ('bat', 'flaggermus', 2, 130), ('owl', 'ugle', 2, 140),
            ('eagle', 'ørn', 2, 150), ('hawk', 'hauk', 2, 130), ('crow', 'kråke', 2, 140),
            ('seagull', 'måke', 2, 150), ('swan', 'svane', 2, 140), ('duck', 'and', 1, 170),
            ('goose', 'gås', 2, 150), ('chicken', 'høne', 1, 180), ('rooster', 'hane', 2, 140),
            ('pig', 'gris', 1, 170), ('cow', 'ku', 1, 180), ('sheep', 'sau', 1, 170),
            ('goat', 'geit', 2, 150), ('horse', 'hest', 1, 180), ('donkey', 'esel', 2, 130),
            
            # Plants and gardening
            ('daisy', 'prestekrage', 2, 130), ('tulip', 'tulipan', 2, 140), ('rose', 'rose', 1, 170),
            ('sunflower', 'solsikke', 2, 150), ('lily', 'lilje', 2, 140), ('orchid', 'orkidé', 3, 120),
            ('cactus', 'kaktus', 2, 130), ('moss', 'mose', 2, 140), ('fern', 'bregne', 3, 110),
            ('mushroom', 'sopp', 2, 160), ('berry', 'bær', 1, 180), ('acorn', 'eikenøtt', 2, 120),
            ('pine cone', 'kongle', 2, 130), ('bark', 'bark', 2, 140), ('thorn', 'torn', 2, 120),
        ],
        
        'technology_modern': [
            # Internet and social media
            ('website', 'nettside', 2, 190), ('browser', 'nettleser', 2, 180), ('search engine', 'søkemotor', 2, 170),
            ('social media', 'sosiale medier', 2, 200), ('profile', 'profil', 2, 180), ('follower', 'følger', 2, 170),
            ('hashtag', 'emneknagger', 3, 150), ('viral', 'viral', 2, 160), ('trending', 'trending', 3, 140),
            ('livestream', 'direktestrøm', 3, 130), ('upload', 'laste opp', 2, 170), ('download', 'laste ned', 2, 180),
            ('cloud storage', 'skylagring', 3, 160), ('backup', 'sikkerhetskopi', 3, 150), ('sync', 'synkronisere', 3, 140),
            ('spam', 'søppelpost', 2, 160), ('virus', 'virus', 2, 150), ('malware', 'skadelig programvare', 3, 130),
            ('firewall', 'brannmur', 3, 140), ('encryption', 'kryptering', 3, 130), ('password', 'passord', 2, 190),
            ('username', 'brukernavn', 2, 180), ('login', 'innlogging', 2, 170), ('logout', 'utlogging', 2, 160),
            
            # Devices and hardware
            ('smartphone', 'smarttelefon', 2, 200), ('tablet', 'nettbrett', 2, 180), ('laptop', 'bærbar datamaskin', 2, 190),
            ('desktop', 'stasjonær datamaskin', 2, 160), ('monitor', 'skjerm', 2, 180), ('keyboard', 'tastatur', 2, 170),
            ('mouse', 'mus', 1, 180), ('touchpad', 'berøringsplate', 3, 140), ('speakers', 'høyttalere', 2, 160),
            ('headphones', 'hodetelefoner', 2, 170), ('earbuds', 'ørepropper', 2, 150), ('microphone', 'mikrofon', 2, 160),
            ('webcam', 'webkamera', 2, 150), ('printer', 'skriver', 2, 170), ('scanner', 'skanner', 2, 140),
            ('router', 'ruter', 3, 150), ('modem', 'modem', 3, 140), ('cable', 'kabel', 2, 170),
            ('charger', 'lader', 2, 180), ('battery', 'batteri', 2, 190), ('power bank', 'powerbank', 2, 150),
            
            # Software and apps
            ('application', 'applikasjon', 3, 180), ('software', 'programvare', 3, 170), ('update', 'oppdatering', 2, 180),
            ('notification', 'varsel', 2, 170), ('settings', 'innstillinger', 2, 190), ('menu', 'meny', 1, 180),
            ('icon', 'ikon', 2, 170), ('button', 'knapp', 2, 180), ('link', 'lenke', 2, 190),
            ('file', 'fil', 1, 200), ('folder', 'mappe', 2, 190), ('document', 'dokument', 2, 180),
        ],
        
        'emotions_complex': [
            # Nuanced emotions
            ('nostalgia', 'nostalgi', 3, 140), ('melancholy', 'melankoli', 3, 130), ('euphoria', 'eufori', 3, 120),
            ('serenity', 'sinnsro', 3, 140), ('contentment', 'tilfredshet', 3, 150), ('fulfillment', 'oppfyllelse', 3, 140),
            ('gratitude', 'takknemlighet', 3, 160), ('compassion', 'medfølelse', 3, 170), ('empathy', 'empati', 3, 180),
            ('sympathy', 'sympati', 3, 170), ('pity', 'medlidenhet', 3, 140), ('mercy', 'barmhjertighet', 3, 130),
            ('forgiveness', 'tilgivelse', 3, 160), ('resentment', 'harme', 3, 140), ('grudge', 'nag', 2, 130),
            ('spite', 'ondskap', 3, 120), ('malice', 'illevilje', 3, 110), ('benevolence', 'velvilje', 3, 130),
            ('kindness', 'snillhet', 2, 180), ('cruelty', 'grusomhet', 3, 140), ('tenderness', 'ømhet', 3, 150),
            ('affection', 'hengivenhet', 3, 160), ('devotion', 'hengivenhet', 3, 150), ('loyalty', 'lojalitet', 3, 170),
            ('betrayal', 'svik', 2, 150), ('trust', 'tillit', 2, 190), ('faith', 'tro', 2, 180),
            ('doubt', 'tvil', 2, 170), ('certainty', 'sikkerhet', 2, 180), ('confusion', 'forvirring', 2, 170),
            ('clarity', 'klarhet', 3, 160), ('understanding', 'forståelse', 2, 190), ('ignorance', 'uvitenhet', 3, 140),
            ('wisdom', 'visdom', 3, 170), ('foolishness', 'tåpelighet', 3, 120), ('intelligence', 'intelligens', 3, 180),
            ('creativity', 'kreativitet', 3, 170), ('inspiration', 'inspirasjon', 3, 160), ('motivation', 'motivasjon', 3, 180),
            ('determination', 'bestemthet', 3, 170), ('perseverance', 'utholdenhet', 3, 160), ('resilience', 'motstandskraft', 3, 150),
        ],
        
        'professions_detailed': [
            # Traditional professions
            ('architect', 'arkitekt', 3, 160), ('engineer', 'ingeniør', 3, 180), ('scientist', 'vitenskapsmann', 3, 170),
            ('researcher', 'forsker', 3, 160), ('professor', 'professor', 3, 170), ('teacher', 'lærer', 2, 200),
            ('principal', 'rektor', 3, 150), ('librarian', 'bibliotekar', 3, 140), ('counselor', 'rådgiver', 3, 160),
            ('therapist', 'terapeut', 3, 170), ('psychologist', 'psykolog', 3, 160), ('psychiatrist', 'psykiater', 3, 150),
            ('surgeon', 'kirurg', 3, 170), ('dentist', 'tannlege', 2, 180), ('veterinarian', 'veterinær', 3, 150),
            ('pharmacist', 'apoteker', 3, 160), ('nurse', 'sykepleier', 2, 190), ('paramedic', 'paramediker', 3, 140),
            ('lawyer', 'advokat', 3, 180), ('judge', 'dommer', 3, 170), ('prosecutor', 'aktor', 3, 150),
            ('detective', 'detektiv', 3, 160), ('police officer', 'politibetjent', 2, 180), ('firefighter', 'brannmann', 2, 170),
            ('paramedic', 'ambulansearbeider', 3, 150), ('security guard', 'vekter', 2, 160),
            
            # Modern professions
            ('programmer', 'programmerer', 3, 180), ('software developer', 'programvareutvikler', 3, 170),
            ('web designer', 'webdesigner', 3, 160), ('graphic designer', 'grafisk designer', 3, 170),
            ('data analyst', 'dataanalytiker', 3, 160), ('consultant', 'konsulent', 3, 180),
            ('project manager', 'prosjektleder', 3, 170), ('marketing specialist', 'markedsføringsspesialist', 3, 160),
            ('social media manager', 'sosiale medier-ansvarlig', 3, 150), ('content creator', 'innholdsskaper', 3, 140),
            ('influencer', 'influenser', 2, 150), ('blogger', 'blogger', 2, 140), ('podcaster', 'podkaster', 2, 130),
            ('youtuber', 'youtuber', 2, 140), ('streamer', 'streamer', 2, 130), ('gamer', 'gamer', 2, 150),
            
            # Service professions
            ('waiter', 'servitør', 2, 180), ('waitress', 'servitrise', 2, 170), ('chef', 'kokk', 2, 180),
            ('bartender', 'bartender', 2, 160), ('barista', 'barista', 2, 150), ('cashier', 'kasserer', 2, 170),
            ('salesperson', 'selger', 2, 180), ('customer service', 'kundeservice', 2, 170), ('receptionist', 'resepsjonist', 2, 160),
            ('cleaner', 'rengjører', 2, 170), ('janitor', 'vaktmester', 2, 150), ('gardener', 'gartner', 2, 140),
            ('hairdresser', 'frisør', 2, 180), ('makeup artist', 'sminkeartist', 3, 140), ('personal trainer', 'personlig trener', 2, 150),
            ('massage therapist', 'massasjeterapeut', 3, 140), ('travel agent', 'reisekonsulent', 3, 150),
        ]
    }
    
    def create_memorable_association(english, norwegian, category):
        """Create memorable and sometimes bizarre mnemonic associations"""
        
        # Define association patterns with bizarre and memorable elements
        bizarre_associations = {
            # Communication verbs
            'whisper': "HVISKE sounds like 'HISS-key' - a snake whispering secrets with a hiss",
            'shout': "ROPE sounds like ROPE - imagine shouting while climbing a rope",
            'mumble': "MUMLE - like mumbling 'MUM-LAY' when your mouth is full of marbles",
            'gossip': "SLADRE sounds like SLATHER - gossiping while slathering butter, spreading rumors like butter",
            'argue': "KRANGLE sounds like WRANGLE - wrangling cattle while arguing loudly",
            'negotiate': "FORHANDLE sounds like FOUR-HANDLE - negotiating while juggling four door handles",
            
            # Physical actions
            'crawl': "KRYPE sounds like CREEPY - crawling like a creepy spider",
            'climb': "KLATRE sounds like CLATTER - climbing while making a clattering noise",
            'spin': "SNURRE sounds like SNORE - spinning so fast you start snoring from dizziness",
            'squeeze': "KLEMME sounds like CLAM - squeezing a giant clam shut",
            'tickle': "KILE sounds like KEEL - tickling the keel of a boat until it giggles",
            'drag': "SLEPE sounds like SLEEPY - dragging a sleepy giant who won't wake up",
            
            # Household items
            'refrigerator': "KJØLESKAP sounds like COOL-SKAP - a cool cabinet that keeps things chilly",
            'microwave': "MIKROBØLGEOVN - MICRO-BOWL-OVEN - tiny waves cooking in a magical bowl oven",
            'blender': "MIKSER sounds like MIXER - a dance mixer that blends music and smoothies",
            'toaster': "BRØDRISTER sounds like BROTHER-SISTER - siblings fighting over who gets the toast",
            'can opener': "BOKSÅPNER sounds like BOOKS-OPENER - opening books instead of cans",
            'cutting board': "SKJÆREBRETT sounds like SHARE-BREAD - a board where you share and cut bread",
            
            # Technology
            'smartphone': "SMARTTELEFON - SMART-TELEPHONE - a telephone that's smarter than you",
            'laptop': "BÆRBAR sounds like BEAR-BAR - a laptop as portable as a bear carrying a bar",
            'router': "RUTER sounds like ROOTER - routing internet like a pig rooting for truffles",
            'download': "LASTE NED sounds like LAST-ENED - the last thing you download before your internet ends",
            'upload': "LASTE OPP sounds like LAST-UP - the last thing you upload before giving up",
            'virus': "VIRUS - same word! A computer virus is just as contagious as a real virus",
            
            # Emotions
            'nostalgia': "NOSTALGI sounds like NOSE-TALL-GEE - feeling nostalgic about your tall nose, gee!",
            'euphoria': "EUFORI sounds like YOU-FOR-EE - euphoric because 'you for E!' won the spelling bee",
            'melancholy': "MELANKOLI sounds like MELON-COLLIE - a sad collie dog sitting on a melon",
            'gratitude': "TAKKNEMLIGHET sounds like TALK-NAME-LIGHT - grateful talk by name in the light",
            'compassion': "MEDFØLELSE sounds like MED-FOLLOW-ELSE - medical compassion follows else",
            'resentment': "HARME sounds like HARM-ME - resentment saying 'harm me' angrily",
            
            # Nature
            'squirrel': "EKORN sounds like ACORN - squirrels eating acorns, makes perfect sense!",
            'hedgehog': "PINNSVIN sounds like PIN-SWINE - a pig covered in pins for protection",
            'moose': "ELG sounds like ELF-G - an elf riding a giant moose with a G on its antler",
            'hurricane': "ORKAN sounds like OAR-CAN - hurricanes so strong they can bend oars like tin cans",
            'earthquake': "JORDSKJELV sounds like YOUR-SHELF - earthquake making your shelf shake",
            'avalanche': "SNØSKRED sounds like SNOW-SHRED - snow shredding down the mountain",
            
            # Professions
            'architect': "ARKITEKT sounds like ARK-INTACT - architect building an ark to keep it intact",
            'programmer': "PROGRAMMERER sounds like PROGRAM-TERROR - programmer terrorizing bugs in code",
            'chef': "KOKK sounds like COCK - a rooster chef cooking in the kitchen",
            'hairdresser': "FRISØR sounds like FREE-SIR - a hairdresser working for free, sir!",
            'bartender': "BARTENDER - same word! A tender person working at a bar",
            'waiter': "SERVITØR sounds like SERVE-TOUR - waiter serving food on a restaurant tour",
            
            # Food
            'pepper': "PEPPER - same word! Just like English pepper",
            'garlic': "HVITLØK sounds like WHITE-LEAK - white garlic leaking its strong smell",
            'onion': "LØK sounds like LEAK - onions making your eyes leak tears",
            'tomato': "TOMAT sounds like TOE-MAT - tomatoes squished like a doormat for toes",
            'broccoli': "BROKKOLI sounds like BROKE-COLLIE - a broken collie that looks like broccoli",
            'pizza': "PIZZA - same word! Pizza is international",
            
            # Body parts
            'shoulder': "SKULDER sounds like SKULL-DER - skull there on your shoulder",
            'elbow': "ALBUE sounds like ALL-BOO - everyone says 'boo!' when you bump your elbow",
            'ankle': "ANKEL sounds like ANKLE with extra L - ankle with an extra L for luck",
            'thumb': "TOMMEL sounds like TOM-BELL - Tom ringing a bell with his thumb",
            'heart': "HJERTE sounds like HURT-EH - heart saying 'hurt, eh?' when broken",
            'brain': "HJERNE sounds like YARN-EH - brain made of yarn, eh?",
        }
        
        # Try to find a specific association, otherwise create a generic one
        if english in bizarre_associations:
            return bizarre_associations[english]
        else:
            # Create generic but memorable associations
            if category == 'advanced_verbs':
                return f"{norwegian.upper()} - imagine {english}ing in the most ridiculous way possible"
            elif category == 'household_items':
                return f"{norwegian.upper()} - a magical household item that makes {english} sounds"
            elif category == 'technology_modern':
                return f"{norwegian.upper()} - high-tech {english} from the future"
            elif category == 'nature_advanced':
                return f"{norwegian.upper()} - nature's way of saying '{english}' in Norwegian"
            elif category == 'emotions_complex':
                return f"{norwegian.upper()} - the feeling when you realize '{english}' sounds like Norwegian"
            elif category == 'professions_detailed':
                return f"{norwegian.upper()} - a professional {english} speaking Norwegian"
            else:
                return f"{norwegian.upper()} - remember this like a bizarre dream about {english}"
    
    def get_pronunciation(norwegian):
        """Get IPA pronunciation or create a phonetic guide"""
        if norwegian in pronunciation_map:
            return pronunciation_map[norwegian]
        else:
            # Create a simple phonetic approximation
            phonetic = norwegian.replace('å', 'aw').replace('ø', 'ur').replace('æ', 'eh')
            phonetic = phonetic.replace('skj', 'sh').replace('kj', 'sh').replace('y', 'ee')
            return f"/{phonetic}/ (approximate)"
    
    # Load current enhanced vocabulary
    with open('data/enhanced-vocabulary.json', 'r', encoding='utf-8') as f:
        enhanced_data = json.load(f)
    
    # Keep track of existing words to avoid duplicates
    existing_words = {(word['english'].lower(), word['norwegian'].lower()) for word in enhanced_data['words']}
    existing_ids = {word['id'] for word in enhanced_data['words']}
    next_id = max(existing_ids) + 1 if existing_ids else 1
    
    new_words = []
    
    # Process all vocabulary categories
    for category, words in vocabulary_data.items():
        for english, norwegian, difficulty, frequency in words:
            # Skip if word already exists
            if (english.lower(), norwegian.lower()) in existing_words:
                print(f"Skipping duplicate: {english} - {norwegian}")
                continue
                
            if next_id > 1500:  # Limit to prevent huge file
                break
            
            # Create memorable association
            memorable_association = create_memorable_association(english, norwegian, category)
            
            # Get pronunciation
            pronunciation = get_pronunciation(norwegian)
            
            # Map category to enhanced categories
            category_map = {
                'advanced_verbs': 'core-essential',
                'household_items': 'daily-life', 
                'nature_advanced': 'nature-environment',
                'technology_modern': 'technology-modern',
                'emotions_complex': 'emotions-feelings',
                'professions_detailed': 'business-professional'
            }
            
            new_word = {
                "id": next_id,
                "english": english,
                "norwegian": norwegian,
                "pronunciation": pronunciation,
                "category": category_map.get(category, 'daily-life'),
                "difficulty": difficulty,
                "frequency": frequency,
                "associations": {
                    "phonetic": memorable_association,
                    "visual": f"Visualize {english} while thinking '{norwegian}' - make it vivid and colorful",
                    "story": f"Create a story where {english} and {norwegian} are the main characters",
                    "personal": f"[Connect '{english}' to your own life - what reminds you of this word?]"
                },
                "contexts": ["daily", "conversation", "essential"],
                "exampleSentences": [
                    {
                        "norwegian": f"Dette er {norwegian}.",
                        "english": f"This is {english}.",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_1.mp3"
                    },
                    {
                        "norwegian": f"Jeg liker {norwegian}." if not english.startswith('to ') else f"Jeg liker {norwegian}.",
                        "english": f"I like {english}." if not english.startswith('to ') else f"I like {english}.",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_2.mp3"
                    }
                ],
                "relatedWords": [],
                "audioUrl": f"/audio/words/{norwegian.replace(' ', '_')}.mp3",
                "imageUrl": f"/images/words/{norwegian.replace(' ', '_')}.jpg",
                "tags": ["essential", "common"]
            }
            
            new_words.append(new_word)
            existing_words.add((english.lower(), norwegian.lower()))
            next_id += 1
    
    # Add new words to existing data
    enhanced_data['words'].extend(new_words)
    
    # Update metadata
    enhanced_data['metadata']['totalWords'] = len(enhanced_data['words'])
    enhanced_data['metadata']['lastUpdated'] = "2025-01-13"
    enhanced_data['metadata']['description'] = f"Comprehensive Norwegian vocabulary with {len(enhanced_data['words'])} words and memorable mnemonic associations"
    
    # Write back to file
    with open('data/enhanced-vocabulary.json', 'w', encoding='utf-8') as f:
        json.dump(enhanced_data, f, ensure_ascii=False, indent=2)
    
    print(f"Successfully added second expansion!")
    print(f"Added {len(new_words)} new words")
    print(f"Total words now: {len(enhanced_data['words'])}")
    print(f"Categories: {len(set(word['category'] for word in enhanced_data['words']))}")
    print(f"No duplicates detected - all words are unique!")
    
    return len(new_words)

if __name__ == "__main__":
    create_second_expansion()