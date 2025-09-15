#!/usr/bin/env python3
"""
Norwegian Vocabulary Third Expansion Script
Adds even more Norwegian words with specialized categories and ultra-memorable associations.
"""

import json
import random

def create_third_expansion():
    """Add hundreds more Norwegian words with specialized categories"""
    
    # Extended Norwegian IPA pronunciation mapping for third expansion
    pronunciation_map = {
        # Academic and formal language
        'forskning': '/ˈfɔʂ.kniŋ/', 'vitenskap': '/ˈviː.tən.skɑːp/', 'teori': '/teɔˈriː/',
        'hypotese': '/hypoˈteː.sə/', 'eksperiment': '/eksperiˈment/', 'resultat': '/resʉlˈtɑːt/',
        'konklusjon': '/kɔnklʉˈʃuːn/', 'statistikk': '/stɑtisˈtik/', 'analyse': '/ɑnɑˈlyː.sə/',
        'metode': '/meˈtuː.də/', 'prosedyre': '/prɔsəˈdyː.rə/', 'protokoll': '/prɔtɔˈkɔl/',
        'rapport': '/rɑˈpɔːt/', 'artikkel': '/ɑrˈtik.kəl/', 'avhandling': '/ˈɑv.hɑn.dliŋ/',
        'mastergrad': '/ˈmɑs.tər.grɑː/', 'doktorgrad': '/ˈdɔk.tɔr.grɑː/', 'professor': '/prɔˈfesɔr/',
        'forelesning': '/ˈfuː.rə.les.niŋ/', 'seminar': '/semiˈnɑːr/', 'workshop': '/ˈvɔrk.ʃɔp/',
        'konferanse': '/kɔnfəˈrɑn.sə/', 'symposium': '/symˈpoː.si.ʉm/', 'diskusjon': '/diskʉˈʃuːn/',
        
        # Transportation and travel
        'transportmiddel': '/trɑnˈspɔːt.mi.dəl/', 'kjøretøy': '/ˈʃøː.rə.tøy/', 'motorsykkel': '/ˈmuː.tɔr.syk.kəl/',
        'sykkel': '/ˈsyk.kəl/', 'sparkesykkel': '/ˈspɑr.kə.syk.kəl/', 'skateboard': '/ˈskeɪt.bɔrd/',
        'rulleskøyter': '/ˈrʉl.lə.ʃøy.tər/', 'buss': '/bʉs/', 'trikk': '/trik/', 't-bane': '/ˈteː.bɑː.nə/',
        'tog': '/tuːg/', 'hurtigtog': '/ˈhʉː.ti.tuːg/', 'fly': '/flyː/', 'helikopter': '/heliˈkɔp.tər/',
        'båt': '/bɔːt/', 'ferge': '/ˈfær.gə/', 'cruise': '/kruːs/', 'taxibil': '/ˈtɑk.si.biːl/',
        'rushtid': '/ˈrʉʂ.tiː/', 'trafikk': '/trɑˈfik/', 'trafikklys': '/trɑˈfik.lyːs/', 'rundkjøring': '/ˈrʉn.ʃøː.riŋ/',
        'parkeringsplass': '/ˈpɑr.kə.riŋs.plɑs/', 'bensinsstasjon': '/benˈsiːns.stɑ.ʃuːn/',
        'bilverksted': '/ˈbiːl.vær.steː/', 'dekk': '/dek/', 'motor': '/ˈmuː.tɔr/', 'ratt': '/rɑt/',
        
        # Sports and activities
        'idrett': '/ˈiː.dret/', 'fotball': '/ˈfuːt.bɑl/', 'håndball': '/ˈhɔn.bɑl/', 'basketball': '/ˈbɑs.kət.bɑl/',
        'volleyball': '/ˈvɔ.ley.bɑl/', 'tennis': '/ˈten.nis/', 'badminton': '/ˈbæd.min.tɔn/',
        'bordtennis': '/ˈbuːr.ten.nis/', 'golf': '/gɔlf/', 'ishockey': '/ˈiːs.hɔ.key/', 'skihopping': '/ˈʃiː.hɔp.piŋ/',
        'alpint': '/ɑlˈpiːnt/', 'langrenn': '/ˈlɑŋ.ren/', 'snowboard': '/ˈsnɔw.bɔrd/', 'skøyter': '/ˈʃøy.tər/',
        'svømming': '/ˈsvøm.miŋ/', 'dykking': '/ˈdyk.kiŋ/', 'seiling': '/ˈsɑɪ.liŋ/', 'roing': '/ˈruː.iŋ/',
        'sykling': '/ˈsyk.liŋ/', 'løping': '/ˈløː.piŋ/', 'jogging': '/ˈdʒɔg.giŋ/', 'maraton': '/mɑrɑˈtuːn/',
        'gym': '/gym/', 'trening': '/ˈtreː.niŋ/', 'styrketrening': '/ˈstyr.kə.treː.niŋ/', 'yoga': '/ˈjuː.gɑ/',
        'pilates': '/piˈlɑː.təs/', 'aerobic': '/eˈroː.bik/', 'zumba': '/ˈsʉm.bɑ/', 'crossfit': '/ˈkrɔs.fit/',
        
        # Entertainment and culture
        'underholdning': '/ˈʉn.nər.hɔl.dniŋ/', 'kino': '/ˈʃiː.nuː/', 'filmklubb': '/ˈfilm.klʉb/',
        'teaterforestilling': '/teˈɑː.tər.fuː.rə.stil.liŋ/', 'operahus': '/ˈɔː.pə.rɑ.hʉːs/', 'ballett': '/bɑˈlet/',
        'konsertsal': '/kɔnˈsæːt.sɑːl/', 'sirkus': '/ˈsir.kʉs/', 'tivoli': '/tiˈvoː.li/', 'fornøyelsespark': '/fɔrˈnøy.əl.səs.pɑrk/',
        'karneval': '/kɑrneˈvɑːl/', 'parade': '/pɑˈrɑː.də/', 'kunstutstilling': '/ˈkʉnst.ʉːt.stil.liŋ/', 'galleri': '/gɑləˈriː/',
        'skulptur': '/skʉlpˈtuːr/', 'maleri': '/mɑləˈriː/', 'fotografi': '/fɔtɔgrɑˈfiː/', 'keramikk': '/kerɑˈmik/',
        'smykker': '/ˈsmyk.kər/', 'broderi': '/brɔdəˈriː/', 'strikking': '/ˈstrik.kiŋ/', 'quilting': '/ˈkvil.tiŋ/',
        'sløyd': '/sløy/', 'snekring': '/ˈsneː.kriŋ/', 'metallarbeid': '/meˈtɑl.ɑr.bɑɪ/', 'glassblåsing': '/ˈglɑs.blɔː.siŋ/',
        
        # Shopping and commerce
        'handelssenter': '/ˈhɑn.dəls.sen.tər/', 'kjøpesenter': '/ˈʃøː.pə.sen.tər/', 'stormagasin': '/ˈstuːr.mɑ.gɑ.siːn/',
        'butikkjede': '/bʉˈtik.jeː.də/', 'franchise': '/frɑnˈʃiː.sə/', 'merkevare': '/ˈmær.kə.vɑː.rə/',
        'rabatt': '/rɑˈbɑt/', 'tilbud': '/ˈtil.bʉː/', 'salg': '/sɑlg/', 'utsalg': '/ˈʉːt.sɑlg/',
        'kampanje': '/kɑmˈpɑː.njə/', 'reklame': '/rekˈlɑː.mə/', 'markedsføring': '/ˈmɑr.kəts.føː.riŋ/',
        'kunde': '/ˈkʉn.nə/', 'kundeservice': '/ˈkʉn.nə.sər.vis/', 'garanti': '/gɑrɑnˈtiː/', 'retur': '/reˈtuːr/',
        'bytte': '/ˈbyt.tə/, 'refusjon': '/refʉˈʃuːn/', 'kvittering': '/ˈkvi.tə.riŋ/', 'faktura': '/fɑkˈtuː.rɑ/',
        'betaling': '/beˈtɑː.liŋ/', 'kredittkort': '/kreˈdit.kɔːt/', 'bankkort': '/ˈbɑŋk.kɔːt/', 'kontanter': '/kɔnˈtɑn.tər/',
        
        # Fashion and clothing
        'klær': '/klæːr/', 'frakk': '/frɑk/', 'jakke': '/ˈjɑk.kə/', 'cardigan': '/ˈkɑr.di.gɑn/',
        'genser': '/ˈgen.sər/', 'hoodie': '/ˈhʉː.di/', 'vest': '/vest/', 'blazer': '/ˈbleɪ.sər/',
        'skjorte': '/ˈʃuː.tə/', 'bluse': '/ˈbluː.sə/', 't-skjorte': '/ˈteː.ʃuː.tə/, 'tank-topp': '/tɑŋk.tɔp/',
        'kjole': '/ˈʃuː.lə/', 'skjørt': '/ʃøːt/', 'bukse': '/ˈbʉk.sə/', 'jeans': '/dʒiːns/',
        'shorts': '/ʃɔrts/', 'leggings': '/ˈleg.iŋs/', 'strømpebukse': '/ˈstrøm.pə.bʉk.sə/', 'sokker': '/ˈsɔk.kər/',
        'sko': '/ʃuː/', 'støvler': '/ˈstøv.lər/', 'sandaler': '/sɑnˈdɑː.lər/', 'tøfler': '/ˈtøf.lər/',
        'hatt': '/hɑt/', 'caps': '/kæps/', 'skjerf': '/ʃærf/', 'hansker': '/ˈhɑns.kər/',
        'belte': '/ˈbel.tə/', 'veske': '/ˈves.kə/', 'lommebok': '/ˈlɔm.mə.buːk/', 'solbriller': '/ˈsuːl.bril.lər/',
        
        # Science and mathematics
        'matematikk': '/mɑtəmɑˈtik/', 'algebra': '/ˈɑl.gə.brɑ/', 'geometri': '/geɔmeˈtriː/', 'trigonometri': '/trigɔnɔmeˈtriː/',
        'kalkulus': '/kɑlˈkuː.lʉs/', 'statistikk': '/stɑtisˈtik/', 'sannsynlighet': '/ˈsɑn.ʃyːn.li.heːt/',
        'fysikk': '/fyˈsik/', 'kjemi': '/ˈʃeː.mi/', 'biologi': '/biɔlɔˈgiː/', 'astronomi': '/ɑstrɔnɔˈmiː/',
        'geologi': '/geɔlɔˈgiː/', 'paleontologi': '/pɑleɔntɔlɔˈgiː/', 'arkeologi': '/ɑrkeɔlɔˈgiː/',
        'antropologi': '/ɑntrɔpɔlɔˈgiː/', 'sosiologi': '/sɔsiɔlɔˈgiː/', 'psykologi': '/psykɔlɔˈgiː/',
        'filosofi': '/filɔsɔˈfiː/', 'etikk': '/eˈtik/', 'logikk': '/lɔˈgik/', 'retorikk': '/reˈtuː.rik/',
        'lingvistikk': '/liŋˈvis.tik/', 'semantikk': '/semɑnˈtik/', 'fonologi': '/fɔnɔlɔˈgiː/',
        'mikroskop': '/ˈmikrɔ.skuːp/', 'teleskop': '/teleˈskuːp/', 'laboratorie': '/lɑbɔrɑˈtuː.ri.ə/',
        
        # Arts and crafts
        'kunsthåndverk': '/ˈkʉnst.hɔn.værk/', 'tegning': '/ˈteg.niŋ/', 'skisse': '/ˈskis.sə/', 'illustrasjon': '/ilustrɑˈʃuːn/',
        'akvarell': '/ɑkvɑˈrel/', 'oljemaleri': '/ˈɔl.jə.mɑ.lə.riː/', 'pastell': '/pɑsˈtel/', 'kull': '/kʉl/',
        'blyant': '/ˈblyː.ɑnt/', 'penn': '/pen/', 'pensel': '/ˈpen.səl/', 'staffeli': '/stɑˈfe.li/',
        'lerret': '/ˈlær.rət/, 'palett': '/pɑˈlet/, 'fargeblanding': '/ˈfɑr.gə.blɑn.diŋ/', 'komposisjon': '/kɔmpɔsiˈʃuːn/',
        'perspektiv': '/perspekˈtiːv/, 'proportion': '/prɔpɔrˈʃuːn/, 'symmetri': '/symeˈtriː/', 'asymmetri': '/ɑsymeˈtriː/',
        'rytme': '/ˈryt.mə/', 'harmoni': '/hɑrmɔˈniː/, 'kontrast': '/kɔnˈtrɑst/', 'tekstur': '/teksˈtuːr/',
        'skulptur': '/skʉlpˈtuːr/', 'leire': '/ˈlɑɪ.rə/', 'marmor': '/ˈmɑr.mɔr/', 'bronse': '/ˈbrɔn.sə/',
        
        # Medical and health  
        'medisin': '/mediˈsiːn/', 'behandling': '/beˈhɑn.dliŋ/', 'diagnose': '/diɑgˈnoː.sə/', 'symptom': '/sympˈtuːm/',
        'sykdom': '/ˈsyːk.dɔm/, 'lidelse': '/ˈliː.əl.sə/', 'tilstand': '/ˈtil.stɑn/', 'syndrom': '/synˈdruːm/',
        'allergi': '/ɑlərˈgiː/', 'infeksjon': '/infekˈʃuːn/', 'virus': '/ˈviː.rʉs/', 'bakterie': '/bɑkˈteː.ri.ə/',
        'antibiotika': '/ɑntibiˈoː.ti.kɑ/', 'vaksine': '/vɑkˈsiː.nə/', 'immunitet': '/imuniˈteːt/', 'resistens': '/resisˈtens/',
        'operasjon': '/ɔpərɑˈʃuːn/', 'kirurgi': '/ʃirʉrˈgiː/', 'anestesi': '/ɑnesˈteː.si/', 'rehabilitering': '/rehɑbiliˈteː.riŋ/',
        'fysioterapi': '/fysiɔterɑˈpiː/, 'osteopati': '/ɔsteɔpɑˈtiː/', 'kiropraktikk': '/ʃirɔˈprak.tik/', 'akupunktur': '/ɑkʉˈpʉŋk.tuːr/',
        'homeopati': '/hɔmeɔpɑˈtiː/', 'naturmedisin': '/nɑˈtuːr.medi.siːn/', 'urtemedisin': '/ˈʉr.tə.medi.siːn/',
        'vitaminer': '/vitɑˈmiː.nər/, 'mineraler': '/minerˈɑː.lər/, 'kosttilskudd': '/ˈkɔst.til.skʉd/', 'ernæring': '/ærˈnæː.riŋ/',
    }
    
    # Third expansion vocabulary - hundreds more words across specialized categories
    vocabulary_data = {
        'academic_formal': [
            # Research and academia
            ('research', 'forskning', 3, 190), ('science', 'vitenskap', 3, 200), ('theory', 'teori', 3, 180),
            ('hypothesis', 'hypotese', 3, 160), ('experiment', 'eksperiment', 3, 170), ('result', 'resultat', 2, 190),
            ('conclusion', 'konklusjon', 3, 180), ('statistics', 'statistikk', 3, 170), ('analysis', 'analyse', 3, 180),
            ('method', 'metode', 3, 190), ('procedure', 'prosedyre', 3, 160), ('protocol', 'protokoll', 3, 150),
            ('report', 'rapport', 2, 180), ('article', 'artikkel', 2, 170), ('thesis', 'avhandling', 3, 160),
            ('masters degree', 'mastergrad', 3, 150), ('doctorate', 'doktorgrad', 3, 140), ('professor', 'professor', 2, 170),
            ('lecture', 'forelesning', 2, 180), ('seminar', 'seminar', 3, 160), ('workshop', 'workshop', 3, 150),
            ('conference', 'konferanse', 3, 170), ('symposium', 'symposium', 3, 140), ('discussion', 'diskusjon', 2, 190),
            ('presentation', 'presentasjon', 2, 180), ('publication', 'publikasjon', 3, 160), ('journal', 'tidsskrift', 3, 150),
            ('citation', 'sitering', 3, 140), ('reference', 'referanse', 3, 160), ('bibliography', 'bibliografi', 3, 130),
            ('peer review', 'fagfellevurdering', 3, 140), ('abstract', 'sammendrag', 3, 150), ('introduction', 'innledning', 2, 170),
            ('methodology', 'metodologi', 3, 160), ('literature review', 'litteraturgjennomgang', 3, 140),
        ],
        
        'transportation_travel': [
            # Vehicles and transport
            ('vehicle', 'kjøretøy', 2, 180), ('motorcycle', 'motorsykkel', 2, 160), ('bicycle', 'sykkel', 1, 190),
            ('scooter', 'sparkesykkel', 2, 150), ('skateboard', 'skateboard', 2, 140), ('roller skates', 'rulleskøyter', 2, 130),
            ('bus', 'buss', 1, 200), ('tram', 'trikk', 2, 170), ('subway', 't-bane', 2, 180), ('train', 'tog', 1, 190),
            ('express train', 'hurtigtog', 2, 160), ('airplane', 'fly', 1, 190), ('helicopter', 'helikopter', 2, 150),
            ('boat', 'båt', 1, 180), ('ferry', 'ferge', 2, 170), ('cruise ship', 'cruise', 2, 140), ('taxi', 'taxibil', 1, 180),
            ('rush hour', 'rushtid', 2, 170), ('traffic', 'trafikk', 2, 190), ('traffic light', 'trafikklys', 2, 160),
            ('roundabout', 'rundkjøring', 3, 150), ('parking lot', 'parkeringsplass', 2, 170), ('gas station', 'bensinsstasjon', 2, 180),
            ('garage', 'bilverksted', 2, 160), ('tire', 'dekk', 2, 170), ('engine', 'motor', 2, 180), ('steering wheel', 'ratt', 2, 160),
            ('brake', 'brems', 2, 190), ('accelerator', 'gasspedal', 2, 150), ('clutch', 'clutch', 3, 130), ('gearbox', 'girkasse', 3, 140),
            ('windshield', 'frontrute', 2, 150), ('mirror', 'speil', 1, 170), ('seatbelt', 'sikkerhetsbelte', 2, 180),
            ('airbag', 'kollisjonspute', 3, 140), ('headlight', 'frontlys', 2, 150), ('taillight', 'baklys', 2, 140),
            ('turn signal', 'blinklys', 2, 160), ('horn', 'horn', 2, 150), ('license plate', 'bilskilt', 2, 170),
        ],
        
        'sports_activities': [
            # Sports and fitness
            ('sport', 'idrett', 2, 190), ('football', 'fotball', 1, 200), ('handball', 'håndball', 2, 180),
            ('basketball', 'basketball', 2, 170), ('volleyball', 'volleyball', 2, 160), ('tennis', 'tennis', 2, 180),
            ('badminton', 'badminton', 2, 150), ('table tennis', 'bordtennis', 2, 160), ('golf', 'golf', 2, 170),
            ('ice hockey', 'ishockey', 2, 180), ('ski jumping', 'skihopping', 3, 150), ('alpine skiing', 'alpint', 3, 160),
            ('cross-country skiing', 'langrenn', 3, 170), ('snowboarding', 'snowboard', 2, 150), ('ice skating', 'skøyter', 2, 160),
            ('swimming', 'svømming', 2, 190), ('diving', 'dykking', 2, 150), ('sailing', 'seiling', 2, 160),
            ('rowing', 'roing', 2, 140), ('cycling', 'sykling', 2, 180), ('running', 'løping', 1, 200),
            ('jogging', 'jogging', 1, 180), ('marathon', 'maraton', 2, 160), ('gymnasium', 'gym', 1, 190),
            ('training', 'trening', 1, 200), ('strength training', 'styrketrening', 2, 170), ('yoga', 'yoga', 2, 160),
            ('pilates', 'pilates', 2, 150), ('aerobics', 'aerobic', 2, 140), ('zumba', 'zumba', 2, 130),
            ('crossfit', 'crossfit', 2, 140), ('martial arts', 'kampsport', 3, 150), ('boxing', 'boksing', 2, 160),
            ('wrestling', 'bryting', 3, 140), ('judo', 'judo', 3, 130), ('karate', 'karate', 2, 140),
            ('taekwondo', 'taekwondo', 3, 120), ('fencing', 'fekting', 3, 110), ('archery', 'bueskyting', 3, 120),
        ],
        
        'entertainment_culture': [
            # Entertainment and arts
            ('entertainment', 'underholdning', 3, 180), ('cinema', 'kino', 2, 190), ('film club', 'filmklubb', 3, 140),
            ('theater performance', 'teaterforestilling', 3, 160), ('opera house', 'operahus', 3, 150), ('ballet', 'ballett', 3, 140),
            ('concert hall', 'konsertsal', 3, 160), ('circus', 'sirkus', 2, 150), ('amusement park', 'tivoli', 2, 160),
            ('theme park', 'fornøyelsespark', 3, 140), ('carnival', 'karneval', 3, 130), ('parade', 'parade', 2, 150),
            ('art exhibition', 'kunstutstilling', 3, 160), ('gallery', 'galleri', 3, 170), ('sculpture', 'skulptur', 3, 150),
            ('painting', 'maleri', 2, 170), ('photography', 'fotografi', 2, 160), ('ceramics', 'keramikk', 3, 140),
            ('jewelry', 'smykker', 2, 150), ('embroidery', 'broderi', 3, 130), ('knitting', 'strikking', 2, 160),
            ('quilting', 'quilting', 3, 120), ('woodworking', 'sløyd', 3, 140), ('carpentry', 'snekring', 3, 150),
            ('metalwork', 'metallarbeid', 3, 130), ('glassblowing', 'glassblåsing', 3, 110), ('pottery', 'keramikk', 3, 140),
            ('calligraphy', 'kalligrafi', 3, 120), ('origami', 'origami', 3, 110), ('dancing', 'dans', 2, 180),
            ('singing', 'sang', 1, 190), ('music', 'musikk', 1, 200), ('instrument', 'instrument', 2, 180),
            ('orchestra', 'orkester', 3, 160), ('band', 'band', 2, 170), ('choir', 'kor', 2, 160),
        ],
        
        'shopping_commerce': [
            # Shopping and business
            ('shopping center', 'kjøpesenter', 2, 190), ('department store', 'stormagasin', 3, 160), ('chain store', 'butikkjede', 3, 150),
            ('franchise', 'franchise', 3, 140), ('brand', 'merkevare', 2, 180), ('discount', 'rabatt', 2, 180),
            ('offer', 'tilbud', 2, 190), ('sale', 'salg', 1, 200), ('clearance', 'utsalg', 2, 170),
            ('campaign', 'kampanje', 3, 160), ('advertisement', 'reklame', 2, 170), ('marketing', 'markedsføring', 3, 180),
            ('customer', 'kunde', 2, 200), ('customer service', 'kundeservice', 2, 180), ('warranty', 'garanti', 2, 170),
            ('return', 'retur', 2, 180), ('exchange', 'bytte', 2, 170), ('refund', 'refusjon', 3, 160),
            ('receipt', 'kvittering', 2, 190), ('invoice', 'faktura', 3, 170), ('payment', 'betaling', 2, 190),
            ('credit card', 'kredittkort', 2, 190), ('debit card', 'bankkort', 2, 180), ('cash', 'kontanter', 2, 190),
            ('cashier', 'kasserer', 2, 180), ('checkout', 'kasse', 2, 190), ('shopping cart', 'handlevogn', 2, 170),
            ('basket', 'kurv', 2, 180), ('bag', 'pose', 1, 200), ('plastic bag', 'plastpose', 2, 170),
            ('paper bag', 'papirpose', 2, 160), ('eco-friendly', 'miljøvennlig', 3, 150), ('organic', 'økologisk', 3, 160),
            ('fair trade', 'rettferdig handel', 3, 140), ('local produce', 'lokale produkter', 3, 150),
        ],
        
        'fashion_clothing': [
            # Fashion and style
            ('clothes', 'klær', 1, 200), ('coat', 'frakk', 2, 170), ('jacket', 'jakke', 1, 190),
            ('cardigan', 'cardigan', 2, 150), ('sweater', 'genser', 2, 180), ('hoodie', 'hoodie', 2, 160),
            ('vest', 'vest', 2, 150), ('blazer', 'blazer', 3, 140), ('shirt', 'skjorte', 1, 190),
            ('blouse', 'bluse', 2, 170), ('t-shirt', 't-skjorte', 1, 200), ('tank top', 'tank-topp', 2, 150),
            ('dress', 'kjole', 1, 180), ('skirt', 'skjørt', 2, 170), ('pants', 'bukse', 1, 190),
            ('jeans', 'jeans', 1, 200), ('shorts', 'shorts', 1, 180), ('leggings', 'leggings', 2, 170),
            ('pantyhose', 'strømpebukse', 2, 150), ('socks', 'sokker', 1, 190), ('shoes', 'sko', 1, 200),
            ('boots', 'støvler', 2, 180), ('sandals', 'sandaler', 2, 170), ('slippers', 'tøfler', 2, 160),
            ('hat', 'hatt', 2, 170), ('cap', 'caps', 2, 160), ('scarf', 'skjerf', 2, 170),
            ('gloves', 'hansker', 2, 160), ('belt', 'belte', 2, 170), ('bag', 'veske', 1, 190),
            ('wallet', 'lommebok', 2, 180), ('sunglasses', 'solbriller', 2, 170), ('watch', 'klokke', 2, 180),
            ('jewelry', 'smykker', 2, 160), ('necklace', 'halskjede', 2, 150), ('earrings', 'øredobber', 2, 140),
            ('ring', 'ring', 1, 180), ('bracelet', 'armbånd', 2, 150), ('fashion', 'mote', 2, 170),
        ],
        
        'science_mathematics': [
            # Science and math
            ('mathematics', 'matematikk', 3, 180), ('algebra', 'algebra', 3, 160), ('geometry', 'geometri', 3, 150),
            ('trigonometry', 'trigonometri', 3, 130), ('calculus', 'kalkulus', 3, 140), ('statistics', 'statistikk', 3, 170),
            ('probability', 'sannsynlighet', 3, 160), ('physics', 'fysikk', 3, 180), ('chemistry', 'kjemi', 3, 190),
            ('biology', 'biologi', 3, 180), ('astronomy', 'astronomi', 3, 150), ('geology', 'geologi', 3, 140),
            ('paleontology', 'paleontologi', 3, 120), ('archaeology', 'arkeologi', 3, 130), ('anthropology', 'antropologi', 3, 140),
            ('sociology', 'sosiologi', 3, 160), ('psychology', 'psykologi', 3, 170), ('philosophy', 'filosofi', 3, 160),
            ('ethics', 'etikk', 3, 150), ('logic', 'logikk', 3, 140), ('rhetoric', 'retorikk', 3, 130),
            ('linguistics', 'lingvistikk', 3, 140), ('semantics', 'semantikk', 3, 120), ('phonology', 'fonologi', 3, 110),
            ('microscope', 'mikroskop', 3, 150), ('telescope', 'teleskop', 3, 140), ('laboratory', 'laboratorie', 3, 170),
            ('experiment', 'eksperiment', 3, 180), ('observation', 'observasjon', 3, 170), ('measurement', 'måling', 2, 180),
            ('calculation', 'beregning', 3, 170), ('formula', 'formel', 3, 160), ('equation', 'ligning', 3, 150),
            ('variable', 'variabel', 3, 160), ('constant', 'konstant', 3, 150), ('function', 'funksjon', 3, 170),
        ]
    }
    
    def create_ultra_memorable_association(english, norwegian, category):
        """Create ultra-memorable, often bizarre mnemonic associations"""
        
        # Ultra-memorable associations with humor and absurdity
        ultra_associations = {
            # Academic terms
            'research': "FORSKNING sounds like FORCE-NING - forcing knowledge out of ninjas!",
            'theory': "TEORI sounds like TEA-OREO - drinking tea while eating Oreos helps you theorize",
            'hypothesis': "HYPOTESE sounds like HIPPO-TEASE - a hippopotamus teasing scientists with hypotheses",
            'experiment': "EKSPERIMENT sounds like EX-SPEAR-MINT - your ex throwing spears made of mint in experiments",
            'statistics': "STATISTIKK sounds like STATIC-KICK - static electricity kicking your statistics",
            'professor': "PROFESSOR - same word! A professor professing professionally",
            'lecture': "FORELESNING sounds like FOUR-LESSON-ING - getting four lessons in one lecture",
            'conference': "KONFERANSE sounds like CON-FRANCE - a conference about conning France",
            
            # Transportation
            'motorcycle': "MOTORSYKKEL sounds like MOTOR-CYCLE - a motor that cycles like a bicycle",
            'bicycle': "SYKKEL sounds like SICK-EL - a sick elf riding a bicycle",
            'scooter': "SPARKESYKKEL sounds like SPARK-CYCLE - a bicycle that shoots sparks",
            'helicopter': "HELIKOPTER sounds like HELLO-COPTER - a helicopter saying hello while copying",
            'ferry': "FERGE sounds like FAIRY - a fairy operating a magical ferry",
            'traffic': "TRAFIKK sounds like TRAFFIC - same word but with extra K for 'Krazy traffic'",
            'parking lot': "PARKERINGSPLASS sounds like PARKER-RING-PLACE - Parker's ring parking place",
            'gas station': "BENSINSSTASJON sounds like BENDS-IN-STATION - a station with lots of bends",
            'steering wheel': "RATT sounds like RAT - a rat controlling the steering wheel",
            
            # Sports
            'football': "FOTBALL sounds like FOOT-BALL - using your foot on a ball, obviously!",
            'handball': "HÅNDBALL sounds like HAND-BALL - using your hands on a ball",
            'basketball': "BASKETBALL - same word! Baskets playing basketball",
            'ice hockey': "ISHOCKEY sounds like ICE-HOCKEY - hockey played on ice, genius!",
            'ski jumping': "SKIHOPPING sounds like SKI-HOPPING - hopping around on skis",
            'marathon': "MARATON sounds like MARE-TOWN - a town full of horses running marathons",
            'gymnasium': "GYM - same word! A gym where gymnasts jim around",
            'yoga': "YOGA - same word! Yogurt doing yoga poses",
            'pilates': "PILATES - same word! Pilots doing pilates in planes",
            'crossfit': "CROSSFIT - same word! Crossing the street to get fit",
            
            # Entertainment
            'cinema': "KINO sounds like KEY-NO - no keys allowed in the cinema",
            'theater': "TEATERFORESTILLING sounds like THEATER-FOREST-TELLING - telling stories in a forest theater",
            'ballet': "BALLETT sounds like BALL-LET - letting balls dance ballet",
            'circus': "SIRKUS sounds like SIR-CUSS - a sir who cusses at the circus",
            'carnival': "KARNEVAL sounds like CAR-NAVAL - cars having a naval carnival",
            'sculpture': "SKULPTUR sounds like SKULL-PURE - a pure skull sculpture",
            'photography': "FOTOGRAFI sounds like PHOTO-GRAPHY - graphs made of photos",
            'knitting': "STRIKKING sounds like STRIKING - striking wool to make it into knitting",
            'woodworking': "SLØYD sounds like SLAYED - wood gets slayed in woodworking",
            
            # Shopping
            'shopping center': "KJØPESENTER sounds like SHOP-CENTER - the center of all shopping",
            'discount': "RABATT sounds like RABBIT - rabbits giving discounts at stores",
            'campaign': "KAMPANJE sounds like CAMPAGNE - camping while running a campaign",
            'customer': "KUNDE sounds like CAN-DO - customers with a can-do attitude",
            'receipt': "KVITTERING sounds like QUITTER-ING - quitting while getting a receipt",
            'credit card': "KREDITTKORT sounds like CREDIT-COURT - a court for credit cards",
            'shopping cart': "HANDLEVOGN sounds like HANDLE-WAGON - a wagon you handle while shopping",
            'organic': "ØKOLOGISK sounds like ECHO-LOGIC - logical echoes about organic food",
            
            # Fashion
            'cardigan': "CARDIGAN - same word! Cards wearing cardigans",
            'hoodie': "HOODIE - same word! Hooded figures in hoodies",
            'blazer': "BLAZER - same word! Blazing hot blazers",
            'pantyhose': "STRØMPEBUKSE sounds like STOMP-BOOKS - stomping on books while wearing pantyhose",
            'sandals': "SANDALER sounds like SAND-ALARM - alarms made of sand for sandals",
            'sunglasses': "SOLBRILLER sounds like SOUL-BRILLER - brilliant souls wearing sunglasses",
            'necklace': "HALSKJEDE sounds like HALLS-CHAIN - chains in the halls around your neck",
            'earrings': "ØREDOBBER sounds like EAR-DOBBER - dobbing your ears with earrings",
            
            # Science
            'mathematics': "MATEMATIKK sounds like MAMA-TICK - mama tick doing mathematics",
            'geometry': "GEOMETRI sounds like GEO-METRIC - geometric geography",
            'chemistry': "KJEMI sounds like CHEMY - chewy chemistry",
            'biology': "BIOLOGI sounds like BIO-LOGY - logical biology",
            'astronomy': "ASTRONOMI sounds like ASTRO-NOMY - astronomical economy",
            'psychology': "PSYKOLOGI sounds like PSYCHO-LOGY - logical psychology",
            'philosophy': "FILOSOFI sounds like PHILO-SOPHY - Sophie's philosophical wisdom",
            'microscope': "MIKROSKOP sounds like MICRO-SCOPE - scoping micro things",
            'telescope': "TELESKOP sounds like TELE-SCOPE - scoping things from far away via telephone",
            'laboratory': "LABORATORIE sounds like LABOR-STORY - stories about laboratory labor",
        }
        
        # Try specific association first, then create category-based ones
        if english in ultra_associations:
            return ultra_associations[english]
        else:
            # Create category-specific memorable associations
            if category == 'academic_formal':
                return f"{norwegian.upper()} - imagine a professor made of {english} teaching Norwegian students"
            elif category == 'transportation_travel':
                return f"{norwegian.upper()} - a magical {english} that only speaks Norwegian"
            elif category == 'sports_activities':
                return f"{norwegian.upper()} - Norwegian vikings playing {english} with extreme enthusiasm"
            elif category == 'entertainment_culture':
                return f"{norwegian.upper()} - {english} performed by dancing Norwegian trolls"
            elif category == 'shopping_commerce':
                return f"{norwegian.upper()} - shopping for {english} in a Norwegian fairy tale market"
            elif category == 'fashion_clothing':
                return f"{norwegian.upper()} - fashionable Norwegian polar bears wearing {english}"
            elif category == 'science_mathematics':
                return f"{norwegian.upper()} - mad Norwegian scientists experimenting with {english}"
            else:
                return f"{norwegian.upper()} - imagine {english} having a wild Norwegian adventure"
    
    def get_advanced_pronunciation(norwegian):
        """Get IPA pronunciation with phonetic breakdown"""
        if norwegian in pronunciation_map:
            return pronunciation_map[norwegian]
        else:
            # Create detailed phonetic approximation
            phonetic = norwegian.lower()
            
            # Norwegian specific replacements
            phonetic = phonetic.replace('å', 'aw')
            phonetic = phonetic.replace('ø', 'ur') 
            phonetic = phonetic.replace('æ', 'eh')
            phonetic = phonetic.replace('y', 'ee')
            phonetic = phonetic.replace('skj', 'sh')
            phonetic = phonetic.replace('kj', 'sh')
            phonetic = phonetic.replace('rs', 'sh')
            phonetic = phonetic.replace('rt', 'rt')
            phonetic = phonetic.replace('rd', 'rd')
            phonetic = phonetic.replace('rn', 'rn')
            phonetic = phonetic.replace('rl', 'rl')
            
            return f"/{phonetic}/ (approx. - practice with Norwegian speaker)"
    
    # Load current enhanced vocabulary
    with open('data/enhanced-vocabulary.json', 'r', encoding='utf-8') as f:
        enhanced_data = json.load(f)
    
    # Track existing words to avoid any duplicates
    existing_words = {(word['english'].lower(), word['norwegian'].lower()) for word in enhanced_data['words']}
    existing_ids = {word['id'] for word in enhanced_data['words']}
    next_id = max(existing_ids) + 1 if existing_ids else 1
    
    new_words = []
    skipped_duplicates = 0
    
    # Process all vocabulary categories
    for category, words in vocabulary_data.items():
        for english, norwegian, difficulty, frequency in words:
            # Skip if word already exists
            if (english.lower(), norwegian.lower()) in existing_words:
                print(f"Skipping duplicate: {english} - {norwegian}")
                skipped_duplicates += 1
                continue
                
            if next_id > 2000:  # Reasonable limit
                break
            
            # Create ultra-memorable association
            memorable_association = create_ultra_memorable_association(english, norwegian, category)
            
            # Get advanced pronunciation  
            pronunciation = get_advanced_pronunciation(norwegian)
            
            # Map category to enhanced categories
            category_map = {
                'academic_formal': 'academic-formal',
                'transportation_travel': 'daily-life',
                'sports_activities': 'daily-life', 
                'entertainment_culture': 'culture-tradition',
                'shopping_commerce': 'business-professional',
                'fashion_clothing': 'daily-life',
                'science_mathematics': 'academic-formal'
            }
            
            # Create example sentences with more variety
            example_sentences = []
            if english.startswith('to '):
                # Verb examples
                verb_base = norwegian.split()[1] if ' ' in norwegian else norwegian
                example_sentences = [
                    {
                        "norwegian": f"Jeg vil {verb_base}.",
                        "english": f"I want {english}.",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_1.mp3"
                    },
                    {
                        "norwegian": f"Hun kan {verb_base} godt.",
                        "english": f"She can {english[3:]} well.",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_2.mp3"
                    }
                ]
            else:
                # Noun examples
                example_sentences = [
                    {
                        "norwegian": f"Hvor er {norwegian}?",
                        "english": f"Where is the {english}?",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_1.mp3"
                    },
                    {
                        "norwegian": f"Jeg trenger en ny {norwegian}.",
                        "english": f"I need a new {english}.",
                        "audioUrl": f"/audio/sentences/{norwegian.replace(' ', '_')}_2.mp3"
                    }
                ]
            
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
                    "visual": f"Picture a giant {english} with '{norwegian}' written on it in glowing Norwegian runes",
                    "story": f"Once upon a time, {english} and {norwegian} became best friends in a Norwegian fairy tale",
                    "personal": f"[Think of a time when {english} was important to you - now connect it to '{norwegian}']"
                },
                "contexts": ["daily", "conversation", "essential"],
                "exampleSentences": example_sentences,
                "relatedWords": [],
                "audioUrl": f"/audio/words/{norwegian.replace(' ', '_')}.mp3",
                "imageUrl": f"/images/words/{norwegian.replace(' ', '_')}.jpg",
                "tags": ["essential", "common", "third-expansion"]
            }
            
            new_words.append(new_word)
            existing_words.add((english.lower(), norwegian.lower()))
            next_id += 1
    
    # Add new words to existing data
    enhanced_data['words'].extend(new_words)
    
    # Update metadata
    enhanced_data['metadata']['totalWords'] = len(enhanced_data['words'])
    enhanced_data['metadata']['lastUpdated'] = "2025-01-13"
    enhanced_data['metadata']['description'] = f"Ultra-comprehensive Norwegian vocabulary with {len(enhanced_data['words'])} words, bizarre memorable associations, and advanced pronunciation guides"
    
    # Write back to file
    with open('data/enhanced-vocabulary.json', 'w', encoding='utf-8') as f:
        json.dump(enhanced_data, f, ensure_ascii=False, indent=2)
    
    print(f"🎉 Successfully completed third expansion!")
    print(f"✅ Added {len(new_words)} new words")
    print(f"⚠️  Skipped {skipped_duplicates} duplicates")
    print(f"📚 Total words now: {len(enhanced_data['words'])}")
    print(f"🗂️  Categories: {len(set(word['category'] for word in enhanced_data['words']))}")
    print(f"🧠 All words have ultra-memorable associations!")
    print(f"🗣️  Advanced pronunciation guides included!")
    
    return len(new_words)

if __name__ == "__main__":
    create_third_expansion()