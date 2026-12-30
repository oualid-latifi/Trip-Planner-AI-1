"""Contenu éditorial du guide (français), rédigé à la main + titres Wikipédia des sites à documenter.

* SITES : « titre Wikipédia | catégorie | durée de visite (min) | nom affiché | alias ; alias ». La description et les coordonnées viennent
  de Wikipédia (guide.py). Un titre introuvable est ignoré, jamais inventé.
* CITIES : conseils rédigés par l'équipe (source « Guide Trip Planner »). Les niveaux de prix sont des ESTIMATIONS.
"""

SITES = {
"casablanca": """Mosquée Hassan-II|attraction|90|Mosquée Hassan II|mosquee hassan 2;hassan 2;hassan ii
Habous (Casablanca)|market|75|Quartier des Habous|habous;nouvelle medina
Ancienne médina de Casablanca|historic|60|Ancienne médina de Casablanca|medina de casablanca;medina de casa
Église du Sacré-Cœur de Casablanca|historic|30|Église du Sacré-Cœur|sacre coeur;cathedrale de casablanca;eglise du sacre coeur
Place Mohammed-V (Casablanca)|attraction|30|Place Mohammed V|place mohammed v;place mohamed v;place des pigeons
Musée du Judaïsme marocain|museum|60|Musée du judaïsme marocain|musee juif;musee du judaisme
Parc de la Ligue arabe|park|45|Parc de la Ligue arabe|ligue arabe
Morocco Mall|market|120|Morocco Mall|
Villa des Arts de Casablanca|museum|45|Villa des Arts|villa des arts
Marché central de Casablanca|market|45|Marché central|marche central""",
"marrakech": """Jardin Majorelle|garden|75|Jardin Majorelle|majorelle;majorelle garden;ysl
Place Jemaa el-Fna|attraction|90|Place Jemaa el-Fna|jemaa el fna;jamaa el fna;djemaa el fna;jamaa lfna;jemaa lfna;jama3 lfna;jamae el fna;jemaa el fnaa
Mosquée Koutoubia|historic|30|Mosquée Koutoubia|koutoubia;kotobia
Palais de la Bahia|museum|60|Palais de la Bahia|bahia;palais bahia;palais lbahia
Palais El Badi|historic|60|Palais El Badi|badi;palais badi;el badi palace
Tombeaux saadiens|historic|45|Tombeaux saadiens|tombeaux saadiens;saadian tombs
Médersa Ben Youssef|historic|60|Médersa Ben Youssef|ben youssef;medersa ben youssef;madrasa ben youssef;ben youssef madrasa
Musée Yves Saint Laurent de Marrakech|museum|75|Musée Yves Saint Laurent|yves saint laurent;musee ysl
Ménara (jardin)|garden|45|Jardins de la Ménara|menara;jardin menara
Jardins de l'Agdal|garden|45|Jardins de l'Agdal|agdal
Musée Dar Si Saïd|museum|45|Musée Dar Si Saïd|dar si said
Musée de Marrakech|museum|45|Musée de Marrakech|musee de marrakech;marrakech museum
Souks de Marrakech|market|120|Souks de Marrakech|souks de marrakech;souk de marrakech
Palmeraie de Marrakech|park|90|Palmeraie de Marrakech|palmeraie
Maison de la photographie de Marrakech|museum|45|Maison de la Photographie|maison de la photographie""",
"rabat": """Tour Hassan|historic|45|Tour Hassan|tour hassan;hassan tower;sma3a hassan
Mausolée Mohammed-V|historic|30|Mausolée Mohammed V|mausolee mohammed v;mausolee
Casbah des Oudaïas|historic|75|Kasbah des Oudayas|oudayas;oudaias;kasbah des oudayas;casbah des oudayas;loudaya
Chellah|historic|75|Chellah|chella;chellah
Musée Mohammed-VI d'art moderne et contemporain|museum|90|Musée Mohammed VI d'art moderne et contemporain|musee mohammed vi;musee d'art moderne
Musée de l'Histoire et des Civilisations|museum|60|Musée de l'Histoire et des Civilisations|musee archeologique;rabat archaeological museum
Jardin zoologique de Rabat|zoo|150|Jardin zoologique de Rabat|zoo de rabat;zoo
Jardins exotiques de Bouknadel|garden|75|Jardins exotiques de Bouknadel|bouknadel;jardins exotiques
Médina de Rabat|market|75|Médina de Rabat|medina de rabat
Jardin d'essais botaniques de Rabat|garden|45|Jardin d'essais botaniques|jardin d'essais""",
"fes": """Médina de Fès|historic|180|Médina de Fès el-Bali|medina de fes;fes el bali;fes el-bali
Al Quaraouiyine|historic|30|Mosquée et université Al Quaraouiyine|quaraouiyine;qarawiyyin;karaouiyine;karawiyine
Médersa Bou Inania de Fès|historic|45|Médersa Bou Inania|bou inania;medersa bou inania
Médersa Attarine|historic|30|Médersa Al-Attarine|attarine;medersa attarine
Tannerie Chouara|attraction|45|Tannerie Chouara|tannerie;tanneries;chouara;dar dbagh
Bab Boujloud|historic|20|Bab Boujloud (porte bleue)|bab boujloud;porte bleue;bab bou jeloud;blue gate
Musée du Batha|museum|60|Musée Dar Batha|batha;dar batha
Jardin Jnan Sbil|garden|45|Jardin Jnan Sbil|jnan sbil;jardin jnan sbil
Mellah de Fès|historic|45|Mellah de Fès|mellah de fes
Tombeaux des Mérinides|viewpoint|45|Tombeaux des Mérinides (point de vue)|merinides;tombeaux merinides
Musée Nejjarine des arts et métiers du bois|museum|45|Musée Nejjarine|nejjarine
Dar el Makhzen (Fès)|historic|20|Portes du Palais royal de Fès|palais royal de fes""",
"tanger": """Cap Spartel|viewpoint|60|Cap Spartel|cap spartel;spartel
Grottes d'Hercule|attraction|60|Grottes d'Hercule|grotte d'hercule;grottes d'hercule;hercule
Kasbah de Tanger (quartier)|historic|75|Kasbah de Tanger|kasbah de tanger;casbah de tanger
Grand Socco|attraction|30|Grand Socco|grand socco;place du 9 avril
Petit Socco|attraction|30|Petit Socco|petit socco;souk dakhel
Café Hafa|cafe|60|Café Hafa|hafa;cafe hafa
Musée d'Al Kasbah|museum|60|Musée de la Kasbah|musee de la kasbah
Légation américaine de Tanger|museum|60|Légation américaine|legation americaine;legation
Église Saint-Andrew de Tanger|historic|30|Église Saint-Andrew|saint andrew
Parc Perdicaris|park|90|Parc Perdicaris (Rmilat)|perdicaris;rmilat
Gran Teatro Cervantes|historic|15|Gran Teatro Cervantes|teatro cervantes""",
"chefchaouen": """Médina de Chefchaouen|historic|120|Médina bleue de Chefchaouen|medina bleue;medina de chefchaouen;ruelles bleues
Kasbah de Chefchaouen|museum|60|Kasbah de Chefchaouen|kasbah de chefchaouen
Place Outa el Hammam|attraction|45|Place Outa el Hammam|outa el hammam;outa hammam
Ras El Ma|attraction|45|Ras El Ma (source et lavoirs)|ras el ma;ras elma;ras lma
Parc national de Talassemtane|park|240|Parc national de Talassemtane|talassemtane
Cascades d'Akchour|attraction|240|Cascades d'Akchour|akchour;cascade d'akchour;pont de dieu""",
"essaouira": """Médina d'Essaouira|historic|120|Médina d'Essaouira|medina d'essaouira
Skala de la Kasbah|historic|45|Skala de la Kasbah (remparts)|skala;remparts d'essaouira
Port d'Essaouira|attraction|45|Port d'Essaouira|port d'essaouira
Îles Purpuraires|attraction|20|Îles de Mogador (vue depuis la plage)|iles purpuraires;ile de mogador
Plage d'Essaouira|beach|120|Plage d'Essaouira|plage d'essaouira
Musée Sidi Mohammed Ben Abdellah|museum|45|Musée Sidi Mohammed ben Abdellah|musee sidi mohammed
Bayt Dakira|museum|45|Bayt Dakira|bayt dakira
Diabat|beach|90|Diabat|diabat""",
"agadir": """Agadir Oufella|viewpoint|60|Kasbah d'Agadir Oufella|agadir oufella;kasbah d'agadir;oufella
Plage d'Agadir|beach|150|Plage d'Agadir|plage d'agadir;corniche d'agadir
Souk El Had|market|90|Souk El Had|souk el had;souk lhad
Vallée des oiseaux (Agadir)|park|45|Vallée des Oiseaux|vallee des oiseaux
Crocoparc|zoo|120|Crocoparc|crocoparc;croco parc
Taghazout|beach|180|Taghazout|taghazout;taghazoute
Parc national de Souss-Massa|park|240|Parc national de Souss-Massa|souss massa;souss-massa
Marina d'Agadir|attraction|60|Marina d'Agadir|marina d'agadir
Musée du patrimoine amazigh d'Agadir|museum|45|Musée du patrimoine amazigh|musee amazigh""",
"meknes": """Bab Mansour|historic|20|Bab Mansour|bab mansour;bab mansour laalej
Volubilis|historic|150|Volubilis|volubilis;walili;oualili
Mausolée Moulay Ismaïl|historic|45|Mausolée de Moulay Ismaïl|moulay ismail;mausolee moulay ismail
Place el-Hedim|attraction|45|Place El Hedim|el hedim;hedim;place lahdim
Moulay Idriss Zerhoun|historic|90|Moulay Idriss Zerhoun|moulay idriss;zerhoun
Musée Dar Jamaï|museum|60|Musée Dar Jamaï|dar jamai
Médersa Bou Inania de Meknès|historic|40|Médersa Bou Inania de Meknès|medersa de meknes
Heri es-Souani|historic|45|Greniers et écuries de Moulay Ismaïl (Heri es-Souani)|heri es souani;heri souani;sahrij souani""",
"tetouan": """Médina de Tétouan|historic|150|Médina de Tétouan|medina de tetouan
Musée archéologique de Tétouan|museum|60|Musée archéologique de Tétouan|musee archeologique de tetouan
Place Hassan II (Tétouan)|attraction|30|Place Hassan II de Tétouan|feddan
Martil|beach|150|Plage de Martil|martil
M'diq|beach|150|M'diq|mdiq;m'diq
Cabo Negro|beach|150|Cabo Negro|cabo negro
Tamuda|historic|60|Site antique de Tamuda|tamuda
École nationale des beaux-arts de Tétouan|attraction|30|École des beaux-arts de Tétouan|beaux arts""",
"ouarzazate": """Aït-ben-Haddou|historic|150|Ksar d'Aït-ben-Haddou|ait ben haddou;ait benhaddou;benhaddou
Kasbah de Taourirt|historic|60|Kasbah de Taourirt|taourirt;kasbah taourirt
Studios Atlas|attraction|90|Studios Atlas|atlas studios;studios atlas;studio atlas;atlas corporation studios
Barrage El Mansour Eddahbi|viewpoint|45|Lac El Mansour Eddahbi|barrage el mansour
Oasis de Fint|park|90|Oasis de Fint|fint;oasis de fint
Skoura|park|120|Palmeraie de Skoura|skoura
Centrale solaire Noor|attraction|30|Complexe solaire Noor (vue extérieure)|noor;centrale solaire
Gorges du Dadès|viewpoint|240|Gorges du Dadès|dades;gorges du dades""",
"merzouga": """Erg Chebbi|attraction|180|Dunes de l'Erg Chebbi|erg chebbi;dunes de merzouga;dunes
Rissani|market|90|Rissani et son souk|rissani
Sijilmassa|historic|60|Site de Sijilmassa|sijilmassa
Gorges du Todgha|viewpoint|180|Gorges du Todgha|todgha;todra;gorges du todra
Khamlia|attraction|60|Village gnaoua de Khamlia|khamlia""",
"ifrane": """Parc national d'Ifrane|park|180|Parc national d'Ifrane|parc national d'ifrane
Lion de pierre|attraction|20|Lion de pierre d'Ifrane|lion d'ifrane;lion de pierre
Michlifen|attraction|180|Station de Michlifen|michlifen;mischliffen
Cèdre Gouraud|park|75|Forêt du Cèdre Gouraud (singes magots)|cedre gouraud;gouraud;singes
Azrou|market|90|Azrou|azrou
Dayet Aoua|park|75|Lac Dayet Aoua|dayet aoua;dayet aoua
Source Vittel (Ifrane)|park|45|Source Vittel|source vittel
Université Al Akhawayn|attraction|20|Université Al Akhawayn (extérieur)|al akhawayn;akhawayn""",
"el-jadida": """Cité portugaise de Mazagan|historic|90|Cité portugaise de Mazagan|cite portugaise;mazagan
Citerne portugaise d'El Jadida|historic|30|Citerne portugaise|citerne portugaise;citerne
Plage d'El Jadida|beach|120|Plage d'El Jadida|plage d'el jadida
Sidi Bouzid (El Jadida)|beach|120|Plage de Sidi Bouzid|sidi bouzid
Azemmour|historic|90|Azemmour|azemmour;azzemour
Oualidia|beach|180|Lagune d'Oualidia|oualidia;walidia
Moulay Abdallah Amghar|historic|45|Moulay Abdellah Amghar (Tit)|moulay abdellah""",
"al-hoceima": """Parc national d'Al Hoceïma|park|240|Parc national d'Al Hoceïma|parc national d'al hoceima
Plage Quemado|beach|120|Plage Quemado|quemado
Cala Iris|beach|180|Cala Iris|cala iris
Cala Bonita|beach|120|Plage Cala Bonita|cala bonita
Peñón de Alhucemas|viewpoint|30|Vue sur le Peñón de Alhucemas|penon de alhucemas
Plage de Sfiha|beach|120|Plage de Sfiha|sfiha""",
"asilah": """Médina d'Asilah|historic|120|Médina et murales d'Asilah|medina d'asilah;murales
Remparts d'Asilah|historic|45|Remparts portugais d'Asilah|remparts d'asilah
Palais Raissouni|historic|30|Palais Raissouni|raissouni
Paradise Beach (Asilah)|beach|150|Paradise Beach|paradise beach
Moussem culturel international d'Assilah|attraction|60|Moussem culturel d'Asilah|moussem d'asilah
M'zora|historic|60|Cromlech de M'zora|mzora;m'zora""",
"taroudant": """Remparts de Taroudant|historic|75|Remparts de Taroudant|remparts de taroudant
Tioute|park|120|Palmeraie et kasbah de Tioute|tioute
Place Assarag|attraction|45|Place Assarag|assarag
Souk de Taroudant|market|90|Souks de Taroudant|souk de taroudant;souks de taroudant
Djebel Toubkal|viewpoint|45|Vue sur le Haut Atlas|toubkal""",
"zagora": """Vallée du Drâa|viewpoint|120|Vallée du Drâa|vallee du draa;draa
Tamegroute|historic|75|Tamegroute (bibliothèque et poteries vertes)|tamegroute;tamgrout
Erg Chegaga|attraction|300|Erg Chegaga|chegaga;chigaga
M'Hamid El Ghizlane|attraction|120|M'Hamid El Ghizlane|mhamid;m'hamid
Agdz|historic|60|Agdz|agdz
Tinfou|attraction|45|Dunes de Tinfou|tinfou""",
"safi": """Château de mer de Safi|historic|45|Château de Mer|chateau de mer;ksar el bahr
Kechla de Safi|historic|45|Kechla de Safi|kechla
Musée national de la céramique (Safi)|museum|60|Musée national de la céramique|musee de la ceramique
Colline des potiers|market|75|Colline des potiers|potiers;colline des potiers
Cathédrale portugaise de Safi|historic|30|Cathédrale portugaise|cathedrale portugaise
Lalla Fatna|beach|120|Plage de Lalla Fatna|lalla fatna
Cap Beddouza|viewpoint|45|Cap Beddouza|beddouza""",
"oujda": """Médina d'Oujda|market|90|Médina d'Oujda|medina d'oujda
Bab Sidi Abdelouahab|historic|20|Bab Sidi Abdelouahab|bab sidi abdelouahab
Saïdia|beach|180|Saïdia|saidia;essaidia
Grotte des Pigeons|historic|60|Grotte des Pigeons (Taforalt)|taforalt;grotte des pigeons
Figuig|historic|240|Figuig|figuig
Sidi Yahya Ben Younes|attraction|45|Oasis de Sidi Yahia|sidi yahya;sidi yahia
Monts des Beni-Snassen|park|180|Monts des Beni Snassen|beni snassen;zegzel""",
}

# cost : niveau de prix relatif (1 = moyenne) -> budgets journaliers ESTIMÉS
CITIES = {
"casablanca": dict(region="côte atlantique", cost=1.15, hook="la grande métropole, entre océan, Art déco et vie moderne",
  summary="Casablanca est la plus grande ville du Maroc et sa capitale économique. On y vient surtout pour la mosquée Hassan II, posée au bord de l'océan, pour l'architecture Art déco du centre et pour la corniche d'Aïn Diab. C'est une ville moderne et vivante, moins « carte postale » que Marrakech ou Fès.",
  ideal="les amateurs d'architecture, les courts séjours, les voyages d'affaires et les sorties", days="1 à 2 jours",
  food=["poissons et fruits de mer (marché central, port)", "pastilla aux fruits de mer", "pâtisseries marocaines du quartier des Habous"],
  areas=["Centre-ville / Place Mohammed V : pratique, proche du tram et de la gare Casa-Port", "Aïn Diab : bord de mer, sorties", "Gauthier et Maârif : quartiers animés, restaurants et boutiques"],
  tips=["La mosquée Hassan II se visite avec un guide, à des horaires précis et en dehors des prières : vérifiez-les la veille.", "Le tramway est le moyen le plus simple d'éviter les embouteillages.", "Prévoyez une tenue couvrante pour la mosquée."],
  shopping=["Quartier des Habous : artisanat, djellabas, babouches", "Morocco Mall et le Maârif : boutiques modernes", "Derb Ghallef : électronique et bonnes affaires"],
  family=["promenade sur la corniche d'Aïn Diab", "parc de la Ligue arabe", "aquarium et loisirs du Morocco Mall"], night="Aïn Diab et le quartier Gauthier concentrent les cafés, restaurants et sorties.",
  trips=["Rabat (environ 1 h en train)", "El Jadida et Azemmour", "Mohammedia pour la plage"]),
"marrakech": dict(region="pied du Haut Atlas", cost=1.2, hook="palais, souks et place Jemaa el-Fna, avec l'Atlas tout proche",
  summary="Marrakech, la « ville ocre », est la destination la plus visitée du Maroc. Sa médina, classée au patrimoine mondial de l'UNESCO, rassemble palais, jardins, médersas et souks autour de la place Jemaa el-Fna, qui s'anime surtout au coucher du soleil. Le quartier moderne de Guéliz complète la visite.",
  ideal="une première découverte du Maroc, les couples, la culture, le shopping et la gastronomie", days="3 à 4 jours",
  food=["tanjia marrakchia, viande confite longuement au four du hammam", "méchoui et têtes de mouton près de Jemaa el-Fna", "jus d'orange et brochettes sur la place"],
  areas=["Médina : riads de charme, tout se fait à pied", "Guéliz : hôtels modernes, restaurants, gare à proximité", "Hivernage : hôtels haut de gamme et sorties", "Palmeraie : calme, piscines, mais loin du centre"],
  tips=["Réservez le jardin Majorelle en ligne : la file est souvent longue.", "Dans les souks, négociez calmement et demandez toujours le prix avant.", "Exigez le compteur dans les petits taxis ou fixez le prix avant de monter.", "En juillet et août, visitez tôt le matin : il fait très chaud l'après-midi."],
  shopping=["Souks de la médina : cuir, tapis, lanternes, épices", "Ensemble artisanal : prix affichés, sans négociation", "Sidi Ghanem : design et créateurs"],
  family=["balade en calèche", "jardins de la Ménara", "parc aquatique en été", "balade à dos de dromadaire dans la Palmeraie"], night="Jemaa el-Fna en soirée, puis les toits-terrasses de la médina ou le quartier de l'Hivernage.",
  trips=["vallée de l'Ourika", "cascades d'Ouzoud", "désert d'Agafay", "Essaouira", "Imlil et le massif du Toubkal"]),
"rabat": dict(region="côte atlantique", cost=1.05, hook="une capitale calme, verte et classée à l'UNESCO",
  summary="Rabat est la capitale du Maroc. Classée au patrimoine mondial, elle mêle monuments almohades, ville nouvelle du XXe siècle et front de mer. Elle est plus calme que Casablanca ou Marrakech, facile à visiter à pied et en tramway.",
  ideal="les familles, les amateurs d'histoire et de musées, un séjour tranquille", days="2 jours",
  food=["poissons grillés au bord du Bouregreg et de l'océan", "couscous du vendredi", "cornes de gazelle et thé à la menthe au café Maure des Oudayas"],
  areas=["Hassan / centre-ville : proche de la gare et des monuments", "Médina : petits riads et prix doux", "Agdal : quartier vivant, restaurants et tramway"],
  tips=["Le tramway relie Rabat et Salé : pratique et bon marché.", "Associez la Tour Hassan, le mausolée et la médina dans la même demi-journée.", "Gardez la kasbah des Oudayas pour la fin d'après-midi : belle lumière sur l'océan."],
  shopping=["Rue des Consuls : tapis de Rabat et artisanat", "Médina : prix souvent plus doux qu'à Marrakech"],
  family=["jardin zoologique de Rabat", "jardins exotiques de Bouknadel", "balade en barque sur le Bouregreg"], night="Agdal et la marina de Salé pour dîner et se promener.",
  trips=["Salé, juste en face", "Casablanca (environ 1 h en train)", "Kénitra et la plage de Mehdia"]),
"fes": dict(region="centre-nord, entre Rif et Moyen Atlas", cost=0.95, hook="la plus grande médina médiévale et l'artisanat le plus vivant",
  summary="Fès est la plus ancienne des villes impériales et la capitale spirituelle du pays. Sa médina, Fès el-Bali, est un immense labyrinthe piéton classé à l'UNESCO, avec médersas, tanneries et ateliers d'artisans. On y trouve l'université Al Quaraouiyine, fondée au IXe siècle.",
  ideal="l'histoire, l'artisanat, la photographie et la gastronomie traditionnelle", days="2 à 3 jours",
  food=["pastilla au pigeon ou au poulet, grande spécialité fassie", "harira", "khlii (viande séchée) aux œufs", "kaab el ghzal"],
  areas=["Fès el-Bali, près de Bab Boujloud ou de R'cif : riads au cœur de la médina", "Ville nouvelle : hôtels modernes, proche de la gare", "Batha : bon compromis entre calme et accès aux taxis"],
  tips=["Prenez un guide officiel pour la première demi-journée : on se perd vite dans la médina.", "Les tanneries se voient depuis les terrasses des boutiques : l'entrée est souvent « offerte » contre un passage au magasin, sans obligation d'achat.", "Les non-musulmans peuvent visiter les médersas, mais pas les salles de prière.", "Portez de bonnes chaussures : pavés et pentes."],
  shopping=["cuir près de la tannerie Chouara", "poterie bleue de Fès", "cuivre place Seffarine", "tissus et brocarts"],
  family=["jardin Jnan Sbil", "ateliers de poterie", "excursion à Ifrane pour la forêt et les singes"], night="Plutôt calme : dîner en riad, terrasses de Bab Boujloud, cafés de la ville nouvelle.",
  trips=["Meknès et Volubilis", "Ifrane et la forêt de cèdres d'Azrou", "Sefrou"]),
"tanger": dict(region="détroit de Gibraltar", cost=1.05, hook="la porte de l'Afrique, entre Atlantique et Méditerranée",
  summary="Tanger est une ville portuaire où se rencontrent l'Atlantique et la Méditerranée, à une quinzaine de kilomètres de l'Espagne. Kasbah, cafés mythiques, cap Spartel et longues plages font son charme. Le train à grande vitesse Al Boraq la relie à Rabat et Casablanca.",
  ideal="les week-ends, la mer, les paysages et l'ambiance littéraire et artistique", days="2 à 3 jours",
  food=["poissons et fritures près du port", "bissara, soupe de fèves", "kalinté, flan de pois chiches vendu dans la rue", "thé à la menthe au café Hafa"],
  areas=["Kasbah et médina : vues et maisons d'hôtes", "Centre / boulevard Pasteur : pratique", "Malabata et la corniche : hôtels face à la baie"],
  tips=["Regroupez cap Spartel et grottes d'Hercule en une demi-journée, en taxi.", "Le café Hafa est idéal au coucher du soleil.", "Le vent d'est (chergui) peut être fort : prévoyez une veste même en été."],
  shopping=["Petit Socco et ruelles de la médina", "marché du Grand Socco, avec les paysannes du Rif"],
  family=["plages de la baie", "parc Perdicaris (Rmilat)", "grottes d'Hercule"], night="Corniche, marina et cafés du centre jusque tard en été.",
  trips=["Asilah", "Chefchaouen", "Tétouan et les plages de M'diq"]),
"chefchaouen": dict(region="montagnes du Rif", cost=0.9, hook="la ville bleue, au calme dans la montagne",
  summary="Chefchaouen, la « ville bleue », est accrochée aux montagnes du Rif. Ses ruelles peintes en bleu, sa place animée et la nature toute proche en font une étape paisible et très photogénique.",
  ideal="les couples, la photographie, la randonnée et le repos", days="1 à 2 jours",
  food=["fromage de chèvre local (jben)", "tajine de chèvre", "bissara", "miel et huile d'olive du Rif"],
  areas=["Médina : maisons d'hôtes bleues, ambiance", "Autour de la place Outa el Hammam : central, plus animé", "Hauteurs de la ville : calme et panoramas"],
  tips=["Photographiez les ruelles tôt le matin, avant l'arrivée des groupes.", "Prévoyez des chaussures confortables : la ville est en pente.", "Les nuits sont fraîches, même au printemps.", "Demandez avant de photographier les habitants."],
  shopping=["couvertures et tissages du Rif", "savons et huiles artisanales", "chapeaux de paille à pompons"],
  family=["source de Ras El Ma", "kasbah et son jardin", "balade facile vers la mosquée espagnole (panorama)"], night="Très calme : dîner sur la place et thé en terrasse.",
  trips=["cascades d'Akchour et Pont de Dieu", "Tétouan", "Tanger"]),
"essaouira": dict(region="côte atlantique", cost=1.0, hook="une médina fortifiée face à l'océan, du vent et de la musique gnaoua",
  summary="Essaouira, l'ancienne Mogador, est une ville fortifiée au bord de l'Atlantique. Sa médina du XVIIIe siècle, classée à l'UNESCO, se visite tranquillement à pied. Le vent régulier attire kitesurfeurs et véliplanchistes, et garde des températures douces toute l'année.",
  ideal="le repos, les sports de glisse, les artistes et les familles", days="2 jours",
  food=["sardines et poissons grillés près du port", "tajine de poisson", "amlou (amandes, huile d'argan et miel)"],
  areas=["Médina : riads et tout à pied", "Front de mer : hôtels avec vue", "Diabat et Ghazoua : au calme, proche des spots de glisse"],
  tips=["Emportez un coupe-vent en toute saison.", "Au port, choisissez votre poisson et faites confirmer le prix total avant la cuisson.", "Pour se baigner, préférez les jours sans vent ; l'eau reste fraîche."],
  shopping=["marqueterie en bois de thuya", "huile d'argan de coopératives", "bijoux en argent et peintures d'artistes locaux"],
  family=["grande plage plate", "balade à cheval ou à dromadaire", "remparts et canons de la Skala"], night="Cafés-concerts gnaoua et terrasses de la médina ; très animé pendant le festival Gnaoua, en début d'été.",
  trips=["Sidi Kaouki", "coopératives d'argan", "Marrakech"]),
"agadir": dict(region="Souss, côte atlantique sud", cost=1.05, hook="la grande plage du Maroc, avec du soleil presque toute l'année",
  summary="Agadir est la grande station balnéaire du Maroc. Reconstruite après le séisme de 1960, elle est moderne et aérée, avec une très longue plage, une promenade et un climat doux même en hiver. C'est aussi une bonne base pour découvrir le Souss et les villages de surf.",
  ideal="les vacances à la plage, les familles, le surf et le golf", days="3 à 4 jours",
  food=["poissons grillés au port", "tajine à l'huile d'argan", "amlou", "couscous aux sept légumes"],
  areas=["Secteur balnéaire / Founty : hôtels et plage à pied", "Marina : appartements et restaurants", "Taghazout : ambiance surf, à une vingtaine de kilomètres"],
  tips=["Montez à Agadir Oufella en fin d'après-midi pour la vue sur la baie.", "Le Souk El Had est fermé le lundi : allez-y plutôt en semaine le matin.", "Les matinées d'été peuvent être brumeuses : le soleil arrive souvent vers midi."],
  shopping=["Souk El Had : épices, argan, artisanat", "coopératives d'huile d'argan de la région"],
  family=["plage surveillée en saison", "Crocoparc", "vallée des Oiseaux"], night="Promenade de la plage et marina, avec cafés, restaurants et clubs.",
  trips=["Taghazout et la Vallée du Paradis", "Taroudant", "parc national de Souss-Massa", "Tiznit et Mirleft"]),
"meknes": dict(region="centre-nord", cost=0.85, hook="la ville impériale de Moulay Ismaïl, à deux pas de Volubilis",
  summary="Meknès fut la capitale du sultan Moulay Ismaïl, aux XVIIe et XVIIIe siècles. Ses portes monumentales, ses remparts et ses greniers sont classés à l'UNESCO. Moins touristique que Fès, elle est agréable et abordable, et c'est la meilleure base pour visiter les ruines romaines de Volubilis.",
  ideal="l'histoire, l'archéologie et un budget modéré", days="1 à 2 jours",
  food=["olives et huile d'olive de la région", "tajines et brochettes place El Hedim", "kefta de dromadaire dans la médina"],
  areas=["Médina, près de la place El Hedim : riads", "Ville nouvelle (Hamria) : hôtels et proximité de la gare"],
  tips=["Visitez Volubilis tôt le matin : il y a peu d'ombre.", "Combinez Volubilis et Moulay Idriss Zerhoun dans la même journée.", "Certains monuments sont parfois fermés pour restauration : renseignez-vous sur place."],
  shopping=["damasquinage (argent sur métal), spécialité locale", "souks de la médina, peu insistants"],
  family=["bassin de l'Agdal (Sahrij Souani)", "place El Hedim en fin de journée"], night="Animation familiale sur la place El Hedim ; cafés à Hamria.",
  trips=["Volubilis", "Moulay Idriss Zerhoun", "Fès", "Ifrane"]),
"tetouan": dict(region="Rif, près de la Méditerranée", cost=0.9, hook="une médina andalouse et de belles plages à côté",
  summary="Tétouan, la « colombe blanche », a hérité d'une forte influence andalouse. Sa médina, petite, authentique et très bien conservée, est classée à l'UNESCO. À quelques kilomètres, Martil, Cabo Negro et M'diq offrent de belles plages méditerranéennes.",
  ideal="la culture, l'artisanat et la plage en été", days="1 à 2 jours",
  food=["pastilla et cuisine d'influence andalouse", "poissons à Martil et M'diq", "pâtisseries aux amandes"],
  areas=["Médina et centre : pour la culture", "Martil et M'diq : pour la mer, surtout en été"],
  tips=["La côte est très fréquentée en juillet et août : réservez tôt.", "L'école des arts et métiers montre le travail des artisans.", "Demandez votre chemin aux commerçants : la médina est petite mais dense."],
  shopping=["cuir et broderies tétouanaises", "zellige et bois peint"],
  family=["plages de Martil et de Cabo Negro", "corniche de M'diq"], night="Corniches de Martil et M'diq en été.",
  trips=["Chefchaouen", "M'diq et Cabo Negro", "Tanger"]),
"ouarzazate": dict(region="porte du désert, sud de l'Atlas", cost=0.9, hook="kasbahs, cinéma et routes du désert",
  summary="Ouarzazate, au sud du Haut Atlas, est la porte du désert et la capitale marocaine du cinéma : de nombreux films y ont été tournés. On la rejoint depuis Marrakech par le col du Tichka. À une trentaine de kilomètres, le ksar d'Aït-ben-Haddou est classé à l'UNESCO.",
  ideal="les road trips, la photographie, l'histoire et le cinéma", days="1 à 2 jours",
  food=["tajine berbère", "dattes et amandes de la région", "pain cuit au feu"],
  areas=["Près de la kasbah de Taourirt : central", "Aït-ben-Haddou : dormir face au ksar", "Palmeraie de Skoura : maisons d'hôtes dans les kasbahs"],
  tips=["Allez à Aït-ben-Haddou au lever ou au coucher du soleil.", "La route du col du Tichka est sinueuse : comptez environ 4 h depuis Marrakech, et vérifiez la météo en hiver.", "Les nuits d'hiver sont froides."],
  shopping=["tapis de la région (Taznakht)", "artisanat face à la kasbah de Taourirt"],
  family=["studios de cinéma et leurs décors", "oasis de Fint"], night="Calme : dîner et ciel étoilé.",
  trips=["Aït-ben-Haddou", "Skoura et la vallée des Roses", "gorges du Dadès", "Zagora"]),
"merzouga": dict(region="Sahara, sud-est", cost=1.0, hook="les grandes dunes de l'Erg Chebbi et les nuits en bivouac",
  summary="Merzouga est un village saharien au pied des dunes de l'Erg Chebbi, parmi les plus hautes du Maroc. On y vient pour le lever et le coucher du soleil sur les dunes, une balade à dromadaire et une nuit en bivouac sous les étoiles.",
  ideal="l'aventure, les couples, les photographes et les familles avec de grands enfants", days="1 à 2 nuits",
  food=["medfouna, pain farci surnommé « pizza berbère »", "tajine cuit au bivouac", "dattes du Tafilalet"],
  areas=["Merzouga et Hassilabied : auberges au pied des dunes", "Bivouac dans l'erg : du simple au très confortable"],
  tips=["Le trajet est long (environ 9 h depuis Marrakech, 7 à 8 h depuis Fès) : faites une étape.", "Évitez juillet et août : la chaleur est extrême.", "Prévoyez chèche, lunettes, crème solaire et vêtements chauds pour la nuit.", "Demandez ce qui est inclus dans le bivouac (repas, dromadaire, transfert)."],
  shopping=["souk de Rissani (vérifiez les jours de marché)", "fossiles et artisanat d'Erfoud"],
  family=["balade à dromadaire", "glisse sur les dunes", "musique gnaoua à Khamlia"], night="Musique et feu de camp au bivouac, ciel étoilé exceptionnel.",
  trips=["Rissani", "Khamlia", "gorges du Todgha"]),
"ifrane": dict(region="Moyen Atlas, environ 1 650 m d'altitude", cost=1.05, hook="air pur, cèdres et neige : la « petite Suisse » du Maroc",
  summary="Ifrane, surnommée la « petite Suisse », surprend avec ses chalets aux toits pentus, ses jardins et son air frais. Entourée de forêts de cèdres et de lacs, elle est agréable en été pour fuir la chaleur et parfois enneigée en hiver.",
  ideal="les familles, la nature, la randonnée et la fraîcheur en été", days="1 à 2 jours",
  food=["truite de l'Atlas", "grillades et tajines de montagne", "miel et fruits de saison"],
  areas=["Centre d'Ifrane : chalets et hôtels", "Azrou : plus abordable, à une vingtaine de kilomètres"],
  tips=["En hiver, vérifiez l'état des routes et prévoyez des vêtements chauds.", "Ne nourrissez pas les singes magots.", "Les week-ends d'hiver et d'été sont très chargés : réservez."],
  shopping=["artisanat en bois de cèdre et tapis à Azrou (souk le mardi)"],
  family=["forêt du Cèdre Gouraud et ses singes", "luge et neige à Michlifen en hiver", "lac Dayet Aoua"], night="Très calme : cafés du centre.",
  trips=["Azrou", "Fès", "lacs du Moyen Atlas"]),
"el-jadida": dict(region="côte atlantique", cost=0.9, hook="une cité portugaise et des plages familiales",
  summary="El Jadida, l'ancienne Mazagan, possède une cité portugaise du XVIe siècle classée à l'UNESCO, avec sa citerne souterraine célèbre pour ses reflets. Sa longue plage et ses environs en font une destination d'été appréciée des familles marocaines.",
  ideal="les familles, l'histoire et la plage", days="1 à 2 jours",
  food=["poissons et fruits de mer", "huîtres d'Oualidia", "tajine doukkali"],
  areas=["Cité portugaise : quelques maisons de charme", "Front de mer : hôtels et appartements", "Sidi Bouzid : plage et résidences"],
  tips=["Montez sur les remparts en fin de journée.", "Vérifiez l'ouverture de la citerne, parfois fermée pour travaux.", "Réservez pour août, période du moussem de Moulay Abdellah (fantasia)."],
  shopping=["petites galeries de la cité portugaise", "souk de la ville"],
  family=["plage d'El Jadida", "plage de Sidi Bouzid"], night="Promenade du front de mer, animée en été.",
  trips=["Azemmour", "Oualidia", "Casablanca"]),
"al-hoceima": dict(region="côte méditerranéenne du Rif", cost=0.9, hook="criques turquoise et montagnes du Rif",
  summary="Al Hoceïma est une ville méditerranéenne entourée de falaises, de criques et de montagnes. Moins connue des touristes étrangers, elle est appréciée pour ses plages et son parc national.",
  ideal="la plage, la nature et les familles en été", days="2 à 4 jours",
  food=["sardines et poissons grillés", "paella et fritures, influence espagnole", "figues et amandes du Rif"],
  areas=["Centre, près de la plage Quemado : tout à pied", "Sfiha et Souani : plages plus grandes, à quelques kilomètres"],
  tips=["Juin et septembre sont idéaux : mer agréable et moins de monde.", "Une voiture aide beaucoup pour rejoindre les criques.", "La route du Rif est belle mais sinueuse : prévoyez large."],
  shopping=["poterie et vannerie du Rif", "marché du centre"],
  family=["plage Quemado", "sorties en bateau en saison"], night="Corniche et cafés face à la mer en été.",
  trips=["parc national d'Al Hoceïma", "Cala Iris", "Chefchaouen (longue route de montagne)"]),
"asilah": dict(region="côte atlantique nord", cost=0.95, hook="une petite médina blanche couverte de fresques, au bord de l'océan",
  summary="Asilah est une petite ville blanche et bleue entourée de remparts portugais. Ses murs se couvrent de fresques à l'occasion de son moussem culturel d'été. On y vient pour flâner, manger du poisson et profiter de la plage.",
  ideal="les couples, les artistes et un week-end tranquille", days="1 à 2 jours",
  food=["poissons et fruits de mer", "paella et fritures", "petit-déjeuner beghrir et thé"],
  areas=["Médina : maisons d'hôtes et calme", "Front de mer : hôtels simples"],
  tips=["Regardez le coucher du soleil depuis le bastion de Krikia.", "En été, la ville est très fréquentée : réservez.", "Les fresques changent chaque année."],
  shopping=["galeries d'art", "artisanat de la médina"],
  family=["plage de la ville", "balade sur les remparts"], night="Restaurants de poisson et promenade.",
  trips=["Tanger", "Larache et le site de Lixus", "cromlech de M'zora"]),
"taroudant": dict(region="plaine du Souss", cost=0.85, hook="la « petite Marrakech », authentique et tranquille",
  summary="Taroudant est surnommée la « petite Marrakech » pour ses remparts ocre et ses souks, mais avec bien moins de touristes. Entre Haut Atlas et Anti-Atlas, elle offre un rythme lent et un artisanat vivant.",
  ideal="un séjour authentique, l'artisanat et un petit budget", days="1 à 2 jours",
  food=["tajine à l'huile d'argan", "amlou", "miel et olives du Souss"],
  areas=["Médina : petits hôtels près de la place Assarag", "Extérieur des remparts : maisons d'hôtes avec jardin"],
  tips=["Faites le tour des remparts à vélo ou en calèche en fin de journée.", "Les souks sont calmes : bon endroit pour acheter sans pression."],
  shopping=["bijoux berbères en argent", "cuir et tapis", "épices et huile d'argan"],
  family=["tour des remparts en calèche", "palmeraie de Tioute"], night="Vie locale sur la place Assarag.",
  trips=["Tioute", "Agadir", "route du Tizi n'Test vers Marrakech"]),
"zagora": dict(region="vallée du Drâa, sud-est", cost=0.85, hook="palmeraies du Drâa et premières dunes",
  summary="Zagora est la grande étape de la vallée du Drâa, longue palmeraie bordée de ksour et de kasbahs. Elle est célèbre pour son panneau « Tombouctou, 52 jours » et sert de départ vers les dunes, dont l'Erg Chegaga.",
  ideal="l'aventure, le désert et les road trips", days="1 à 2 nuits",
  food=["dattes du Drâa", "tajine au bivouac", "pain de sable"],
  areas=["Palmeraie d'Amezrou : hôtels avec jardin", "Bivouacs vers Tinfou ou M'Hamid"],
  tips=["Pour de grandes dunes, continuez jusqu'à l'Erg Chegaga avec un 4x4 et un guide.", "Évitez l'été : chaleur très forte.", "Les dunes proches de Zagora sont petites : pour les plus hautes, choisissez Merzouga ou Chegaga."],
  shopping=["poterie verte de Tamegroute", "bijoux et tapis d'Amezrou"],
  family=["balade à dromadaire dans la palmeraie", "poteries de Tamegroute"], night="Bivouac, musique et étoiles.",
  trips=["Tamegroute", "M'Hamid et Erg Chegaga", "Ouarzazate par la vallée du Drâa"]),
"safi": dict(region="côte atlantique", cost=0.8, hook="la capitale marocaine de la poterie, face à l'océan",
  summary="Safi est un port atlantique réputé pour sa poterie. Son patrimoine portugais et sa colline des potiers, où l'on voit travailler les artisans, en font une étape originale et peu touristique. Les surfeurs connaissent aussi ses vagues.",
  ideal="l'artisanat, un petit budget et une étape sur la côte", days="1 jour",
  food=["sardines grillées ou en boulettes, grande spécialité", "tajine de poisson"],
  areas=["Plateau (ville nouvelle) : hôtels", "Près de la médina : pour visiter à pied"],
  tips=["Visitez la colline des potiers le matin, quand les ateliers travaillent.", "Certains monuments, comme le Château de Mer, peuvent être fermés : vérifiez sur place."],
  shopping=["poterie et céramique, directement chez les artisans"],
  family=["ateliers de poterie", "plage de Lalla Fatna en été"], night="Calme : cafés du front de mer.",
  trips=["Oualidia", "Essaouira", "plage de Lalla Fatna"]),
"oujda": dict(region="Oriental, près de la frontière algérienne", cost=0.85, hook="la capitale de l'Oriental, terre de musique et de bonne table",
  summary="Oujda est la grande ville de l'Oriental, fondée au Xe siècle. Elle est connue pour sa médina commerçante, sa musique gharnatie et le raï. C'est une bonne base pour la plage de Saïdia et les monts des Beni Snassen.",
  ideal="la musique, la cuisine régionale et la découverte de l'Est du pays", days="1 à 2 jours",
  food=["karane (flan de pois chiches)", "mechoui", "makrout et pâtisseries de l'Oriental"],
  areas=["Centre-ville, près de la gare et de la médina", "Saïdia : pour la plage, à une soixantaine de kilomètres"],
  tips=["La frontière terrestre avec l'Algérie est fermée.", "Associez Oujda et Saïdia en été.", "Goûtez la cuisine locale, différente du reste du pays."],
  shopping=["tissus, caftans et robes traditionnelles de l'Oriental", "souks de la médina"],
  family=["plage de Saïdia", "parc Lalla Aïcha"], night="Cafés du centre ; festival de raï certains étés.",
  trips=["Saïdia", "grotte des Pigeons à Taforalt", "Figuig (longue route)"]),
}

DISHES = [  # titre Wikipédia | nom affiché | alias ; alias | villes où c'est une spécialité
 "Tajine|Tajine|tagine;tajines|", "Couscous|Couscous|seksou;kseksou|", "Pastilla|Pastilla|bastilla;bestila;pastela|fes",
 "Harira|Harira|hrira|fes", "Tangia|Tanjia|tangia;tanjia;tanjiya|marrakech", "Rfissa|Rfissa|trid|", "Méchoui|Méchoui|mechoui|marrakech",
 "Thé à la menthe|Thé à la menthe|atay;the marocain|", "Zaalouk|Zaalouk|zaalouk|", "Msemen|Msemen|msemen;meloui|", "Baghrir|Baghrir|beghrir;baghrir|",
 "Amlou|Amlou|amlou|essaouira;agadir;taroudant", "Sellou|Sellou|sellou;sfouf|", "Chebakia|Chebakia|chebakia;chebbakia|", "Bissara|Bissara|bissara;bessara|tanger;chefchaouen",
 "Corne de gazelle|Cornes de gazelle|kaab el ghzal;corne de gazelle|fes", "Khlea|Khlii|khlii;khlea;khlia|fes", "Calentica|Kalinté|kalinte;caliente;karane|tanger;oujda",
 "Huile d'argan|Huile d'argan|argan|essaouira;agadir;taroudant", "Medfouna|Medfouna|medfouna;madfouna|merzouga",
]

EVENTS = [  # titre Wikipédia | nom affiché | période habituelle | ville | alias
 "Festival Gnaoua et musiques du monde|Festival Gnaoua et musiques du monde|juin|essaouira|gnaoua;festival gnaoua",
 "Festival international du film de Marrakech|Festival international du film|fin novembre - décembre|marrakech|festival du film",
 "Festival de Fès des musiques sacrées du monde|Festival des musiques sacrées du monde|printemps|fes|musiques sacrees",
 "Mawazine|Mawazine|mai - juin|rabat|mawazine", "Festival Timitar|Festival Timitar|été|agadir|timitar",
 "Moussem culturel international d'Assilah|Moussem culturel international|été|asilah|moussem d'asilah",
 "Festival national des arts populaires de Marrakech|Festival national des arts populaires|été|marrakech|arts populaires",
 "Tanjazz|Tanjazz (festival de jazz)|septembre|tanger|tanjazz",
 "Jazzablanca|Jazzablanca|été|casablanca|jazzablanca",
 "Moussem de Moulay Abdellah Amghar|Moussem de Moulay Abdellah Amghar (fantasia)|août|el-jadida|moussem moulay abdellah",
]

COUNTRY = {  # questions générales sur le Maroc : clé -> (mots-clés normalisés, réponse)
 "traditions": ("tradition;traditions;coutume;coutumes;politesse;savoir vivre;usages;3adat;hospitalite",
  "Quelques usages utiles au Maroc :\n• On se salue avec « Salam alaykoum » ; on demande des nouvelles de la famille avant de parler affaires.\n• Le thé à la menthe est un geste d'accueil : l'accepter fait plaisir.\n• On mange et on donne de préférence avec la main droite.\n• On enlève ses chaussures en entrant dans une maison, si l'hôte le fait.\n• Demandez toujours avant de photographier quelqu'un.\n• Les démonstrations d'affection restent discrètes en public.\n• Le vendredi midi est le moment de la grande prière et du couscous : certaines boutiques ferment."),
 "tenue": ("tenue;habiller;habille;habits;vetement;vetements;s'habiller;hwayj;dress;wear",
  "Il n'y a pas de code vestimentaire imposé, mais une tenue qui couvre épaules et genoux est appréciée dans les médinas, les villages et les lieux religieux. À la plage et dans les stations balnéaires, le maillot est normal ; couvrez-vous en quittant la plage. Prévoyez aussi une couche chaude : les soirées sont fraîches en montagne, dans le désert et en hiver."),
 "ramadan": ("ramadan;ramadane;ftour;iftar",
  "Pendant le Ramadan, la vie change de rythme :\n• Beaucoup de cafés et restaurants ferment en journée, sauf dans les zones touristiques.\n• Les horaires des monuments, des commerces et des transports sont réduits.\n• Évitez de manger, boire ou fumer en public dans la journée, par respect.\n• Le soir, après le ftour, les villes sont très animées : c'est une belle période pour partager une harira.\nLes dates avancent d'environ 11 jours chaque année : vérifiez-les avant de réserver."),
 "argent": ("argent;monnaie;dirham;dirhams;carte bancaire;carte;distributeur;change;changer;flouss;flous;pourboire;pourboires;tip;tipping;currency",
  "La monnaie est le dirham (DH / MAD).\n• Changez dans les banques, les bureaux de change officiels, ou retirez au distributeur.\n• Gardez du liquide : souks, taxis et petits restaurants prennent rarement la carte.\n• Pourboire habituel : on arrondit au café, et environ 5 à 10 % au restaurant si le service n'est pas compris.\n• Le dirham s'échange difficilement hors du Maroc : évitez de changer trop."),
 "negocier": ("negocier;negociation;marchander;marchandage;souks;bargain;haggle;chtara",
  "Négocier fait partie du jeu dans les souks :\n• Demandez le prix, puis proposez calmement moins, avec le sourire.\n• Fixez votre prix maximum avant de commencer.\n• Si le prix ne va pas, remerciez et partez : on vous rappellera souvent.\n• N'annoncez pas un prix si vous ne voulez pas acheter.\n• Pas de négociation dans les supermarchés, les pharmacies, les restaurants et les ensembles artisanaux à prix affichés."),
 "alcool": ("alcool;biere;vin;boire un verre;bars",
  "L'alcool est autorisé pour les visiteurs, mais discret :\n• On en trouve dans certains hôtels, restaurants, bars et grandes surfaces, surtout dans les grandes villes et les zones touristiques.\n• Il est rare dans les médinas et les petites villes.\n• Boire dans la rue est interdit et mal vu.\n• Pendant le Ramadan, la vente est très limitée.\n• Au volant, la tolérance est très faible : ne buvez pas si vous conduisez."),
"securite": ("securite;danger;dangereux;dangereuse;est sur;est sure;risque;safe;safety;arnaque;arnaques;vol;scam;seule;agression;khatar",
  "Le Maroc accueille beaucoup de voyageurs et la plupart des séjours se passent bien. Les bons réflexes :\n• Gardez vos affaires devant vous dans les médinas et les marchés.\n• Refusez poliment les faux guides ; un guide officiel porte un badge.\n• Fixez les prix avant (taxi, calèche, henné, photos).\n• La nuit, préférez les rues animées et un taxi.\n• Une femme seule peut recevoir des remarques : ignorer et entrer dans un commerce suffit souvent.\nNuméros utiles : police 19, gendarmerie 177, pompiers et ambulance 15. Consultez aussi les conseils officiels de votre pays."),
 "sante": ("sante;eau;eau du robinet;vaccin;vaccins;pharmacie;medecin;hopital;malade;water",
  "Côté santé :\n• Buvez plutôt de l'eau en bouteille, surtout les premiers jours.\n• Lavez ou épluchez les fruits, et choisissez les stands où il y a du monde.\n• Les pharmacies sont nombreuses en ville, avec un système de garde la nuit.\n• Prenez une assurance voyage et vos médicaments habituels.\n• Protégez-vous du soleil, surtout dans le sud.\nPour les vaccins, demandez à un médecin : je ne donne pas d'avis médical. Urgences : 15."),
 "visa": ("visa;passeport;passport;formalites;entrer au maroc;douane",
  "Beaucoup de nationalités peuvent entrer au Maroc sans visa pour un séjour touristique allant jusqu'à 90 jours, avec un passeport valide. Les règles dépendent de votre pays et peuvent changer : vérifiez auprès du consulat du Maroc avant de réserver."),
 "internet": ("internet;wifi;wi-fi;sim;carte sim;reseau mobile;reseau;4g;prise;prises;electricite;plug",
  "Pour rester connecté :\n• Trois opérateurs vendent des cartes SIM prépayées : Maroc Telecom, Orange et Inwi (passeport demandé).\n• Le Wi-Fi est courant dans les hôtels et les cafés.\n• Prises électriques de type C et E, 220 V, comme en France.\n• Indicatif du Maroc : +212."),
 "langues": ("langue;langues;parle t on;parler;mots;phrases;expressions;darija;vocabulaire;bonjour en arabe;language;phrase",
  "Au Maroc, les langues officielles sont l'arabe et l'amazighe ; la darija est la langue de tous les jours et le français est très utilisé.\nQuelques mots en darija :\n• Salam : bonjour\n• Labas ? : ça va ?\n• Chokran : merci\n• 3afak : s'il te plaît\n• Bch7al ? : combien ?\n• Ghali bezzaf : trop cher\n• Fin… ? : où est… ?\n• Bslama : au revoir"),
 "transport": ("transport;transports;se deplacer;train;trains;bus;taxi;taxis;voiture;louer;location;autocar;conduire;permis;tgv;al boraq;oncf;ctm;supratours",
  "Se déplacer au Maroc :\n• Train (ONCF) : pratique entre Tanger, Rabat, Casablanca, Marrakech, Meknès, Fès et Oujda. La ligne à grande vitesse Al Boraq relie Tanger, Rabat et Casablanca.\n• Autocar (CTM, Supratours) : utile là où il n'y a pas de train, comme Agadir, Essaouira, Chefchaouen ou Merzouga.\n• Grand taxi : partagé, entre villes proches, prix par place.\n• Petit taxi : en ville seulement ; demandez le compteur.\n• Voiture : idéale pour l'Atlas et le sud ; respectez les limitations, les contrôles sont fréquents.\nLes horaires changent : vérifiez sur les sites des compagnies."),
 "saison": ("quand partir;quand aller;quand venir;meilleure periode;meilleure saison;quelle saison;quel mois;best time",
  "La meilleure période dépend de l'endroit :\n• Printemps (mars à mai) et automne (septembre à novembre) : idéal presque partout, surtout Marrakech, Fès et le désert.\n• Été : préférez la côte (Essaouira, Asilah, Tanger, Al Hoceïma) ou la montagne (Ifrane) ; il fait très chaud à l'intérieur et dans le sud.\n• Hiver : doux à Agadir, frais ailleurs, neige possible à Ifrane et dans l'Atlas ; nuits froides dans le désert.\nDites-moi un mois et je vous propose des villes."),
}

# Sites sans article Wikipédia français : descriptions rédigées par l'équipe (nom affiché -> texte)
MANUAL = {
"Mosquée Hassan II": "L'une des plus grandes mosquées du monde, inaugurée en 1993 et construite en partie au-dessus de l'océan. Son minaret d'environ 200 mètres se voit de très loin. C'est l'une des rares mosquées du Maroc ouvertes aux non-musulmans, en visite guidée.",
"Jardins exotiques de Bouknadel": "Des jardins au nord de Salé où l'on traverse, par petits sentiers et passerelles, des ambiances végétales de plusieurs régions du monde. Une sortie agréable avec des enfants.",
"Mosquée et université Al Quaraouiyine": "Fondée au IXe siècle, elle est souvent présentée comme la plus ancienne université du monde encore en activité. L'intérieur de la mosquée est réservé aux musulmans, mais on aperçoit la cour depuis les portes de la médina.",
"Légation américaine": "Une ancienne représentation diplomatique des États-Unis dans la médina, offerte par le sultan en 1821. Elle abrite aujourd'hui un musée et un centre culturel, avec une salle consacrée à l'écrivain Paul Bowles.",
"Musée Sidi Mohammed ben Abdellah": "Le musée de la ville, installé dans une belle demeure de la médina : bijoux, armes, tapis, instruments de musique gnaoua et objets en bois de thuya.",
"Agdz": "Une petite ville au pied du djebel Kissane, à l'entrée de la palmeraie du Drâa. C'est une halte classique sur la route de Zagora, avec kasbahs et jardins de palmiers.",
"Kalinté": "Un flan salé de farine de pois chiches cuit au four, servi chaud en part avec du cumin et du piment. C'est l'en-cas de rue typique de Tanger, à quelques dirhams.",
"Moussem culturel d'Asilah": "Le rendez-vous artistique d'Asilah, en été : peintres, écrivains et musiciens s'y retrouvent, et les murs de la médina reçoivent de nouvelles fresques.",
"Khlii": "De la viande séchée au soleil avec des épices, puis confite et conservée dans la graisse. À Fès, on la mange surtout au petit-déjeuner, avec des œufs.",
"Festival Timitar": "Un festival de musique d'Agadir consacré aux musiques amazighes et du monde, avec de grands concerts gratuits.",
"Moussem culturel international": "Le rendez-vous artistique d'Asilah : peintres, écrivains et musiciens s'y retrouvent, et les murs de la médina reçoivent de nouvelles fresques.",
"Moussem de Moulay Abdellah Amghar (fantasia)": "L'un des plus grands moussems du pays, près d'El Jadida, célèbre pour ses spectacles de fantasia avec des centaines de cavaliers.",
"Monts des Beni Snassen": "Un petit massif verdoyant au nord-ouest d'Oujda, avec gorges, grottes et vergers, dont la vallée du Zegzel, connue pour ses mandariniers et ses néfliers.",
"Vallée du Drâa": "Une longue vallée de palmeraies, de ksour et de kasbahs en terre qui descend d'Agdz vers Zagora et M'Hamid, le long du fleuve Drâa. La route elle-même est l'une des plus belles du sud.",
"Cité portugaise de Mazagan": "Une ville fortifiée construite par les Portugais au XVIe siècle, classée au patrimoine mondial de l'UNESCO. On se promène sur les remparts et les bastions face à l'océan, puis dans les ruelles autour de l'église de l'Assomption.",
"Ancienne médina de Casablanca": "Le noyau historique de la ville, entre le port et la place des Nations unies. Plus populaire que touristique, on y voit la vie de quartier, un marché et l'enceinte de la Sqala, avec son café-jardin.",
"Place Mohammed V": "La grande place administrative de Casablanca, entourée de bâtiments néo-mauresques des années 1920 et 1930 comme la poste, le palais de justice et la wilaya. Elle est aussi connue comme la place des pigeons.",
"Villa des Arts": "Une villa Art déco des années 1930 transformée en centre d'art contemporain, avec des expositions temporaires d'artistes marocains.",
"Tannerie Chouara": "La plus grande et la plus connue des tanneries traditionnelles de Fès. Les peaux y sont trempées et teintes à la main dans des cuves en pierre. On observe le travail depuis les terrasses des boutiques de cuir voisines.",
"Jardin Jnan Sbil": "Un grand jardin public historique entre Fès el-Bali et Fès Jdid, avec palmiers, bambous, fontaines et bassins. C'est une pause fraîche et calme après la médina.",
"Mellah de Fès": "L'ancien quartier juif de Fès, voisin du palais royal, reconnaissable à ses maisons à balcons en bois. On y visite la synagogue Ibn Danan et le cimetière juif.",
"Tombeaux des Mérinides (point de vue)": "Les ruines d'une nécropole de la dynastie mérinide, sur une colline au nord de la médina. On y vient surtout pour le panorama sur tout Fès, en particulier au coucher du soleil.",
"Musée Nejjarine": "Un ancien fondouk du XVIIIe siècle restauré, consacré aux arts et métiers du bois. La cour, les galeries sculptées et la terrasse valent autant la visite que la collection.",
"Portes du Palais royal de Fès": "Les grandes portes en laiton doré et zellige du palais royal, à Fès Jdid. Le palais ne se visite pas, mais ses portes sont l'une des photos classiques de la ville.",
"Kasbah de Tanger": "La partie haute et fortifiée de la médina, avec ses ruelles blanches, l'ancien palais du sultan et des vues sur le détroit de Gibraltar.",
"Grand Socco": "La grande place ronde qui sépare la médina de la ville nouvelle, avec sa fontaine, ses terrasses et le cinéma Rif. Officiellement, elle s'appelle place du 9-Avril-1947.",
"Petit Socco": "Une petite place au cœur de la médina, bordée de cafés historiques. Elle fut très fréquentée par les écrivains et les artistes à l'époque de la zone internationale.",
"Église Saint-Andrew": "Une église anglicane du début du XXe siècle, à côté du Grand Socco. Son architecture mêle style anglais et décor mauresque, et son jardin est très paisible.",
"Parc Perdicaris (Rmilat)": "Un grand parc boisé d'eucalyptus et de pins sur la route du cap Spartel, avec des sentiers et de belles vues sur le détroit. Très apprécié des familles le week-end.",
"Gran Teatro Cervantes": "Un théâtre espagnol inauguré en 1913, célèbre pour sa façade Art nouveau en céramique. Il se regarde surtout de l'extérieur.",
"Médina bleue de Chefchaouen": "Des ruelles, des escaliers et des portes peints dans toutes les nuances de bleu, entre boutiques d'artisans et petites places. C'est la visite principale de la ville : on s'y promène sans itinéraire précis.",
"Kasbah de Chefchaouen": "Une petite forteresse de terre ocre fondée au XVe siècle, sur la place principale. Elle abrite un jardin, un musée ethnographique et une tour avec vue sur la médina.",
"Place Outa el Hammam": "La place centrale de la médina, bordée de cafés, de la kasbah et de la Grande Mosquée au minaret octogonal. L'endroit idéal pour un thé en fin de journée.",
"Ras El Ma (source et lavoirs)": "La source qui alimente la ville, à la sortie est de la médina, avec ses lavoirs et ses petites cascades. Point de départ de la montée vers la mosquée espagnole et son panorama.",
"Cascades d'Akchour": "Une randonnée très connue du parc de Talassemtane, à une trentaine de kilomètres de Chefchaouen. Le sentier suit une rivière aux eaux claires vers des cascades et une arche naturelle appelée Pont de Dieu.",
"Médina d'Essaouira": "Une médina fortifiée du XVIIIe siècle, au plan étonnamment régulier, classée au patrimoine mondial de l'UNESCO. Murs blancs, volets bleus, galeries et ateliers de marqueterie se visitent tranquillement à pied.",
"Skala de la Kasbah (remparts)": "Une longue plateforme d'artillerie face à l'océan, avec ses vieux canons de bronze. Au pied des remparts travaillent les marqueteurs du bois de thuya.",
"Port d'Essaouira": "Un port de pêche actif avec ses barques bleues, ses chantiers en bois et ses mouettes. La tour de la Skala du port offre la vue la plus célèbre sur la médina.",
"Plage d'Essaouira": "Une longue baie de sable aux portes de la médina, idéale pour marcher, faire du cheval, du kitesurf ou de la planche à voile. Le vent y est fréquent.",
"Bayt Dakira": "Un espace culturel et historique, dans la médina, consacré à la mémoire juive d'Essaouira et à la cohabitation des communautés. Il comprend une synagogue restaurée.",
"Diabat": "Un petit village au sud d'Essaouira, de l'autre côté de l'oued, connu pour ses dunes, ses balades à cheval et le souvenir du passage de Jimi Hendrix dans la région en 1969.",
"Kasbah d'Agadir Oufella": "Les vestiges d'une forteresse du XVIe siècle sur la colline qui domine la ville, en grande partie détruite par le séisme de 1960 puis restaurée. Le panorama sur la baie, le port et la plage est le plus beau d'Agadir.",
"Plage d'Agadir": "Une immense plage de sable fin en arc de cercle, bordée par une promenade piétonne avec cafés et restaurants. La baie est plutôt abritée, ce qui convient bien aux familles.",
"Souk El Had": "L'un des plus grands marchés du Maroc, entouré de murs, avec des milliers d'étals : fruits, épices, vêtements, artisanat. Il est fermé le lundi.",
"Vallée des Oiseaux": "Un petit parc ombragé entre le centre et la plage, avec volières et quelques animaux. Une promenade courte, agréable avec de jeunes enfants.",
"Marina d'Agadir": "Un port de plaisance moderne au nord de la plage, avec boutiques, restaurants et terrasses face aux bateaux.",
"Musée du patrimoine amazigh": "Un petit musée du centre-ville consacré à la culture amazighe du Souss : bijoux, tapis, objets du quotidien et manuscrits.",
"Mausolée de Moulay Ismaïl": "Le tombeau du sultan Moulay Ismaïl, bâtisseur de Meknès. Ses cours successives, ses zelliges et ses stucs en font l'un des plus beaux monuments de la ville.",
"Place El Hedim": "La grande place de Meknès, face à Bab Mansour, entre la médina et la cité impériale. Conteurs, terrasses et marché couvert l'animent en fin de journée.",
"Musée Dar Jamaï": "Un palais de la fin du XIXe siècle, sur la place El Hedim, avec un jardin andalou et des salles décorées.",
"Greniers et écuries de Moulay Ismaïl (Heri es-Souani)": "D'immenses salles voûtées qui servaient à stocker le grain de la cité impériale, à côté du grand bassin de l'Agdal. Un lieu impressionnant, souvent utilisé pour le cinéma.",
"Place Hassan II de Tétouan": "La grande place devant le palais royal, à la limite entre la médina et la ville espagnole aux façades blanches.",
"Médina de Tétouan": "Une médina compacte et très bien conservée, marquée par l'influence andalouse et classée à l'UNESCO. Ses souks sont organisés par métiers : tanneurs, tisserands, menuisiers.",
"Musée archéologique de Tétouan": "Un musée connu pour ses mosaïques romaines, venues surtout de Lixus, et ses objets du nord du Maroc.",
"Kasbah de Taourirt": "Une grande kasbah en pisé, ancienne résidence de la famille du pacha El Glaoui, aux tours crénelées décorées. On visite quelques salles et on se promène dans le quartier voisin.",
"Studios Atlas": "De grands studios de cinéma en plein désert, où l'on se promène entre des décors de temples égyptiens et de forteresses utilisés pour des films et des séries.",
"Lac El Mansour Eddahbi": "Un grand lac de barrage à l'est de Ouarzazate, avec un beau contraste entre l'eau et les montagnes arides. Les oiseaux migrateurs y font étape.",
"Oasis de Fint": "Une oasis cachée entre des collines de roche noire, à une quinzaine de kilomètres de Ouarzazate, avec palmiers, rivière et villages de terre.",
"Palmeraie de Skoura": "Une vaste palmeraie parsemée de kasbahs, dont celle d'Amridil, l'une des plus connues du pays. Elle se découvre à pied ou à vélo.",
"Rissani et son souk": "Une ville du Tafilalet, berceau de la dynastie alaouite, connue pour son grand souk traditionnel et ses ksour alentour.",
"Village gnaoua de Khamlia": "Un village au sud de Merzouga où des musiciens gnaoua accueillent les visiteurs autour d'un thé et de leur musique.",
"Lion de pierre d'Ifrane": "Une sculpture de lion taillée dans la roche, symbole de la ville et arrêt photo incontournable. Elle rappelle le lion de l'Atlas, disparu à l'état sauvage.",
"Station de Michlifen": "Une petite station de ski dans un ancien cratère entouré de cèdres. La neige n'est pas garantie : renseignez-vous avant de monter.",
"Forêt du Cèdre Gouraud (singes magots)": "Une forêt de grands cèdres de l'Atlas près d'Azrou, où vivent des macaques de Barbarie en liberté. Le cèdre Gouraud lui-même est mort, mais le site reste très visité.",
"Source Vittel": "Une promenade fraîche au bord de l'eau, sous les arbres, tout près du centre d'Ifrane. Très appréciée des familles l'été.",
"Citerne portugaise": "Une salle souterraine du XVIe siècle, soutenue par des colonnes, où une fine couche d'eau reflète les voûtes et le puits de lumière. Orson Welles y tourna des scènes d'Othello.",
"Plage d'El Jadida": "Une longue plage de sable au centre-ville, bordée d'une promenade, très animée en juillet et août.",
"Plage de Sidi Bouzid": "Une plage à quelques kilomètres au sud d'El Jadida, avec rochers, villas et restaurants de poisson.",
"Moulay Abdellah Amghar (Tit)": "Un village côtier qui conserve les restes d'un ribat médiéval. Il accueille en août l'un des plus grands moussems du pays, avec fantasia.",
"Plage Quemado": "La plage du centre d'Al Hoceïma, une crique de sable abritée entre des falaises, avec une eau calme et claire.",
"Cala Iris": "Une baie et un petit port de pêche à l'ouest d'Al Hoceïma, avec une grande plage et des îlots.",
"Plage Cala Bonita": "Une petite crique proche du centre d'Al Hoceïma, avec cafés et eau claire.",
"Plage de Sfiha": "Une longue plage face au rocher du Peñón de Alhucemas, plus spacieuse que celles du centre.",
"Médina et murales d'Asilah": "Des ruelles blanches et bleues décorées de grandes fresques, repeintes par des artistes à l'occasion du moussem culturel d'été.",
"Remparts portugais d'Asilah": "Des remparts construits par les Portugais au XVe siècle, face à l'océan. Le bastion de Krikia est le meilleur endroit pour le coucher du soleil.",
"Palais Raissouni": "Le palais du début du XXe siècle du célèbre chef Raissouni, face à la mer. Il ouvre surtout pendant les événements culturels.",
"Paradise Beach": "Une grande plage sauvage au sud d'Asilah, accessible par une piste, en taxi ou en calèche. Cabanes et grillades y ouvrent en été.",
"Remparts de Taroudant": "Des remparts en pisé ocre de plusieurs kilomètres, parmi les mieux conservés du Maroc. On en fait le tour à pied, à vélo ou en calèche.",
"Palmeraie et kasbah de Tioute": "Une palmeraie au pied de l'Anti-Atlas, dominée par les ruines d'une kasbah, avec une belle vue sur la plaine du Souss.",
"Place Assarag": "La place principale de Taroudant, avec ses terrasses de café et l'animation du soir. Les souks commencent juste à côté.",
"Souks de Taroudant": "Des souks à taille humaine, connus pour les bijoux berbères, le cuir, les épices et l'huile d'argan, avec peu d'insistance de la part des vendeurs.",
"Dunes de Tinfou": "Un petit groupe de dunes au bord de la route entre Zagora et M'Hamid, pratique pour un premier contact avec le sable.",
"Tamegroute (bibliothèque et poteries vertes)": "Un village connu pour sa zaouïa, sa bibliothèque de manuscrits anciens et ses poteries à l'émail vert, fabriquées à la main.",
"Château de Mer": "Une forteresse portugaise du XVIe siècle posée face à l'océan. Fragilisée par l'érosion, elle peut être fermée : on l'admire alors de l'extérieur.",
"Kechla de Safi": "Une citadelle d'origine portugaise dominant la médina, avec une vue sur la ville et le port.",
"Musée national de la céramique": "Un musée consacré à la poterie et à la céramique marocaines, en particulier celles de Safi.",
"Colline des potiers": "Le quartier des potiers de Safi : ateliers, tours et fours traditionnels où l'on voit toutes les étapes de la fabrication, avec vente directe.",
"Cathédrale portugaise": "Le chœur gothique manuélin d'une cathédrale portugaise du XVIe siècle, caché dans la médina.",
"Plage de Lalla Fatna": "Une plage au pied de hautes falaises, au nord de Safi, au cadre spectaculaire.",
"Cap Beddouza": "Un cap avec phare entre Safi et Oualidia, entouré de falaises et de plages.",
"Médina d'Oujda": "Une médina commerçante et animée, avec ses souks, ses places et ses remparts, encore peu touristique.",
"Bab Sidi Abdelouahab": "La porte principale de la médina d'Oujda, très animée, entourée de vendeurs et de petits restaurants.",
"Oasis de Sidi Yahia": "Une oasis à quelques kilomètres d'Oujda, avec palmiers, source et marabouts, lieu de promenade et de pèlerinage.",
"Souks de Marrakech": "Un labyrinthe de ruelles marchandes au nord de Jemaa el-Fna, où chaque souk a sa spécialité : cuir, laine, babouches, lanternes, épices, ferronnerie.",
"Maison de la Photographie": "Un petit musée de photographies anciennes du Maroc, dans un riad de la médina, avec une terrasse offrant une belle vue.",
"Musée Yves Saint Laurent": "Un musée ouvert en 2017 à côté du jardin Majorelle, consacré à l'œuvre du couturier Yves Saint Laurent, avec expositions, bibliothèque et auditorium.",
"Médina de Rabat": "Une médina à taille humaine, aux rues droites et calmes. La rue des Consuls est la plus connue pour les tapis et l'artisanat.",
"Jardin d'essais botaniques": "Un jardin du début du XXe siècle, à l'Agdal, avec des plantes du monde entier et de grandes allées ombragées.",
"Médersa Bou Inania de Meknès": "Une école coranique mérinide du XIVe siècle, au cœur de la médina, avec cour en zellige, stuc et bois de cèdre, et une terrasse sur les toits.",
"Marché central": "Le marché couvert du centre de Casablanca, connu pour ses étals de poissons, de fleurs et ses petits restaurants de fruits de mer.",
"Vue sur le Haut Atlas": "Par temps clair, les sommets du Haut Atlas se voient depuis les remparts et les terrasses de Taroudant.",
"Vue sur le Peñón de Alhucemas": "Un rocher fortifié sous souveraineté espagnole, très visible depuis les plages à l'est d'Al Hoceïma. Il ne se visite pas.",
"École des beaux-arts de Tétouan": "Une école fondée à l'époque espagnole, l'une des grandes écoles d'art du Maroc.",
"Lac Dayet Aoua": "Un lac du Moyen Atlas entre Ifrane et Imouzzer, avec balades à cheval et pique-nique. Son niveau varie beaucoup selon les pluies.",
"Université Al Akhawayn (extérieur)": "Une université réputée au campus d'inspiration alpine, ouverte en 1995. Elle se regarde de l'extérieur, sauf visite organisée.",
}

# Autres écritures à essayer sur la carte (OpenStreetMap) quand le nom affiché n'est pas trouvé
MAP_NAMES = {
"Mosquée et université Al Quaraouiyine": ["Al Quaraouiyine", "Al Qarawiyyin", "Mosquée Al Quaraouiyine"],
"Tannerie Chouara": ["Chouara", "Chouara Tannery", "Tanneries"],
"Jardin Jnan Sbil": ["Jnan Sbil", "Bou Jeloud Garden", "Jardin Boujloud"],
"Tombeaux des Mérinides (point de vue)": ["Tombeaux Mérinides", "Marinid Tombs", "Merenid Tombs"],
"Musée Nejjarine": ["Nejjarine", "Place Nejjarine", "Fondouk Nejjarine"],
"Portes du Palais royal de Fès": ["Palais Royal", "Dar el Makhzen", "Royal Palace"],
"Kasbah de Tanger": ["Place de la Kasbah", "Kasbah"],
"Grand Socco": ["Place du Grand 9 Avril 1947"],
"Petit Socco": ["Place Souk Dakhel"],
"Église Saint-Andrew": ["St Andrew's Church", "Saint Andrew", "Church of Saint Andrew"],
"Médina bleue de Chefchaouen": ["Medina", "Place Outa Hammam"],
"Place Outa el Hammam": ["Place Outa Hammam", "Outa Hammam", "Uta el-Hammam"],
"Cascades d'Akchour": ["Akchour", "Cascade Akchour"],
"Bayt Dakira": ["Bayt Dakira", "Beit Dakira"],
"Musée du patrimoine amazigh": ["Musée Amazighe", "Musée du Patrimoine Amazighe"],
"Greniers et écuries de Moulay Ismaïl (Heri es-Souani)": ["Heri es-Souani", "Heri Souani", "Hri Souani", "Bassin de l'Agdal"],
"École des beaux-arts de Tétouan": ["Institut National des Beaux-Arts", "Beaux Arts"],
"Kasbah de Taourirt": ["Taourirt", "Kasbah Taourirt"],
"Lac El Mansour Eddahbi": ["Barrage El Mansour Eddahbi", "El Mansour Eddahbi"],
"Rissani et son souk": ["Rissani"],
"Village gnaoua de Khamlia": ["Khamlia"],
"Lion de pierre d'Ifrane": ["Lion d'Ifrane", "Lion", "Lion de l'Atlas"],
"Forêt du Cèdre Gouraud (singes magots)": ["Cèdre Gouraud", "Cedre Gouraud"],
"Lac Dayet Aoua": ["Dayet Aoua", "Dayt Aoua"],
"Université Al Akhawayn (extérieur)": ["Al Akhawayn University"],
"Plage d'El Jadida": ["Plage El Jadida", "Plage"],
"Plage de Sidi Bouzid": ["Sidi Bouzid"],
"Plage de Sfiha": ["Sfiha", "Plage Sfiha"],
"Médina et murales d'Asilah": ["Medina", "Bab Homar", "Place Abdellah Guennoun"],
"Remparts portugais d'Asilah": ["Krikia", "Borj Krikia", "Bab Homar"],
"Palais Raissouni": ["Raissouni", "Palais de Raissouni"],
"Paradise Beach": ["Rmilat Beach", "Plage Rmilate"],
"Remparts de Taroudant": ["Bab Kasbah", "Bab El Kasbah"],
"Palmeraie et kasbah de Tioute": ["Tioute", "Tiout"],
"Place Assarag": ["Assarag", "Place Al Alaouyine"],
"Souks de Taroudant": ["Souk", "Souk Berbère", "Grand Souk"],
"Dunes de Tinfou": ["Tinfou"],
"Tamegroute (bibliothèque et poteries vertes)": ["Tamegroute", "Tamgroute"],
"Château de Mer": ["Château de Mer", "Dar El Bahar", "Ksar el Bahr"],
"Kechla de Safi": ["Kechla"],
"Musée national de la céramique": ["Musée National de la Céramique", "Musée de la céramique"],
"Colline des potiers": ["Colline des Potiers", "Quartier des potiers"],
"Cathédrale portugaise": ["Cathédrale portugaise", "Cathédrale"],
"Plage de Lalla Fatna": ["Lalla Fatna"],
"Cap Beddouza": ["Beddouza", "Cap Beddouza"],
"Médina d'Oujda": ["Medina", "Bab El Gharbi"],
"Bab Sidi Abdelouahab": ["Bab Sidi Abdelouahab", "Bab Sidi Abdelwahab"],
"Oasis de Sidi Yahia": ["Sidi Yahia", "Sidi Yahya"],
"Monts des Beni Snassen": ["Zegzel", "Tafoughalt"],
}

# Coordonnées relevées dans les données OpenStreetMap déjà collectées (data/raw/<ville>/osm_attractions.json)
MAP_POINTS = {
"Place Outa el Hammam": (35.16881, -5.26176),              # la kasbah est sur cette place
"Médina bleue de Chefchaouen": (35.16881, -5.26176),       # cœur de la médina
"Kasbah de Taourirt": (30.92012, -6.89943),
"Tombeaux des Mérinides (point de vue)": (34.06981, -4.97941),
"Jardin Jnan Sbil": (34.05856, -4.98784),
"Plage d'El Jadida": (33.24895, -8.49368),
"Bab Sidi Abdelouahab": (34.68108, -1.9097),
}
