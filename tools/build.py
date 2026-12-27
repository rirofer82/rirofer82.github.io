"""Genera las páginas de la web: index.html (portada), privacy/index.html (política común a todas las apps)
y una página por app (deepdoku/index.html, culture-quizzes/index.html).

Los textos de cada idioma (es, en, fr, pt) están aquí abajo; cada página lleva los cuatro y
assets/js/lang.js enseña el del navegador (o el que elija el visitante).

  python3 tools/build.py

Para publicar: commit y push a main; GitHub Pages sirve la rama main tal cual.
"""
import hashlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# versión de los estilos y del JS en la URL (?v=…): así el navegador no mezcla páginas nuevas con estilos viejos en caché
VER = {k: hashlib.md5(open(os.path.join(ROOT, 'assets', d, f), 'rb').read()).hexdigest()[:8]
       for k, d, f in (('css', 'css', 'site.css'), ('js', 'js', 'lang.js'))}
LANGS = ['es', 'en', 'fr', 'pt']
NAMES = {'es': 'Español', 'en': 'English', 'fr': 'Français', 'pt': 'Português'}
EMAIL = 'rr2apps@gmail.com'
DEV = 'RRF-APPS'
PLAY_URL = 'https://play.google.com/store/apps/details?id=io.github.rirofer82.deepdoku'
PLAY_LIVE = True           # Deepdoku ya está publicado en Google Play (False muestra «Muy pronto en Google Play»)
CQ_PLAY_URL = 'https://play.google.com/store/apps/details?id=com.rirofer.culturequestions'
CQ_PLAY_LIVE = True        # Culture Quizzes ya está en Google Play (la versión nueva es una actualización)
BR_PLAY_URL = 'https://play.google.com/store/apps/details?id=io.github.rirofer82.boxrally'
BR_PLAY_LIVE = True        # Box Rally ya está publicado en Google Play (False muestra «Muy pronto en Google Play»)
ST_PLAY_URL = 'https://play.google.com/store/apps/details?id=io.github.rirofer82.sparktown'
ST_PLAY_LIVE = False       # Spark Town aún no está en Google Play: True cuando se publique (y su etiqueta en HOME['st_tag'])
UPDATED = {'es': '25 de diciembre de 2026', 'en': '25 December 2026', 'fr': '25 décembre 2026', 'pt': '25 de dezembro de 2026'}

UI = {
    'nav_apps': {'es': 'Apps', 'en': 'Apps', 'fr': 'Applis', 'pt': 'Apps'},
    'nav_privacy': {'es': 'Privacidad', 'en': 'Privacy', 'fr': 'Confidentialité', 'pt': 'Privacidade'},
    'contact': {'es': 'Contacto', 'en': 'Contact', 'fr': 'Contact', 'pt': 'Contato'},
    'play': {'es': 'Descargar en Google Play', 'en': 'Get it on Google Play', 'fr': 'Disponible sur Google Play', 'pt': 'Disponível no Google Play'},
    'soon': {'es': 'Muy pronto en Google Play', 'en': 'Coming soon to Google Play', 'fr': 'Bientôt sur Google Play', 'pt': 'Em breve no Google Play'},
    'privacy': {'es': 'Política de privacidad', 'en': 'Privacy policy', 'fr': 'Politique de confidentialité', 'pt': 'Política de privacidade'},
}

HOME = {
    'title': {'es': 'RRF-APPS', 'en': 'RRF-APPS', 'fr': 'RRF-APPS', 'pt': 'RRF-APPS'},
    'h1': {'es': 'Juegos y utilidades <span>para tu móvil</span>', 'en': 'Games and tools <span>for your phone</span>',
           'fr': 'Jeux et outils <span>pour ton mobile</span>', 'pt': 'Jogos e utilitários <span>para o seu celular</span>'},
    'lead': {'es': 'En RRF-APPS desarrollamos juegos y utilidades para móviles Android. Aquí encontrarás todas nuestras apps, con su descripción, capturas y enlace a Google Play.',
             'en': 'At RRF-APPS we develop games and tools for Android phones. Here you will find all our apps, with their description, screenshots and Google Play link.',
             'fr': 'Chez RRF-APPS, nous développons des jeux et des outils pour les téléphones Android. Tu trouveras ici toutes nos applis, avec leur description, des captures d\'écran et le lien vers Google Play.',
             'pt': 'Na RRF-APPS desenvolvemos jogos e utilitários para celulares Android. Aqui você encontra todos os nossos apps, com descrição, capturas de tela e link para o Google Play.'},
    'more_h': {'es': 'Contacto', 'en': 'Contact', 'fr': 'Contact', 'pt': 'Contato'},
    'more': {'es': '¿Tienes una sugerencia o has encontrado un fallo en alguna app? Escríbenos.',
             'en': 'Have a suggestion or found a bug in one of our apps? Write to us.',
             'fr': 'Tu as une suggestion ou tu as trouvé un bug dans une de nos applis ? Écris-nous.',
             'pt': 'Tem uma sugestão ou encontrou um erro em algum app? Escreva para nós.'},
    'games': {'es': 'Juegos', 'en': 'Games', 'fr': 'Jeux', 'pt': 'Jogos'},
    'apps': {'es': 'Apps', 'en': 'Apps', 'fr': 'Applis', 'pt': 'Apps'},
    'dd_short': {'es': 'Puzzle de lógica: encuentra las parejas de animales en el fondo del mar.',
                 'en': 'Logic puzzle: find the pairs of deep-sea animals hiding on the ocean floor.',
                 'fr': 'Puzzle de logique : trouve les paires d\'animaux cachées au fond de la mer.',
                 'pt': 'Quebra-cabeça de lógica: encontre os pares de animais no fundo do mar.'},
    'dd_tag': {'es': 'Puzzle · Disponible', 'en': 'Puzzle · Available', 'fr': 'Puzzle · Disponible', 'pt': 'Quebra-cabeça · Disponível'},
    'cq_short': {'es': 'Preguntas de cultura general: arte, cine, geografía, historia, ciencia y filosofía.',
                 'en': 'General knowledge quiz: art, cinema, geography, history, science and philosophy.',
                 'fr': 'Quiz de culture générale : art, cinéma, géographie, histoire, sciences et philosophie.',
                 'pt': 'Perguntas de conhecimentos gerais: arte, cinema, geografia, história, ciência e filosofia.'},
    'cq_tag': {'es': 'Quiz · Disponible', 'en': 'Quiz · Available', 'fr': 'Quiz · Disponible', 'pt': 'Quiz · Disponível'},
    'br_short': {'es': 'Reparte paquetes por la ciudad, persigue ladrones y gana carreras al volante.',
                 'en': 'Deliver parcels across town, chase thieves and win races behind the wheel.',
                 'fr': 'Livre des colis en ville, poursuis des voleurs et gagne des courses au volant.',
                 'pt': 'Entregue pacotes pela cidade, persiga ladrões e vença corridas ao volante.'},
    'br_tag': {'es': 'Carreras · Disponible', 'en': 'Racing · Available', 'fr': 'Course · Disponible', 'pt': 'Corrida · Disponível'},
    'st_short': {'es': 'Puzzle de cables: gira las piezas, lleva la corriente y enciende todas las farolas del pueblo.',
                 'en': 'Cable puzzle: rotate the pieces, guide the current and light up every lamp in town.',
                 'fr': 'Puzzle de câbles : fais pivoter les pièces, guide le courant et allume tout le village.',
                 'pt': 'Quebra-cabeça de cabos: gire as peças, leve a corrente e acenda todos os postes da cidade.'},
    'st_tag': {'es': 'Puzzle · Muy pronto', 'en': 'Puzzle · Coming soon', 'fr': 'Puzzle · Bientôt', 'pt': 'Quebra-cabeça · Em breve'},
}

# Box Rally (las capturas son horizontales: 1920 × 1080 en la ficha, 960 × 540 aquí)
BR = {
    'title': {'es': 'Box Rally: repartos y carreras', 'en': 'Box Rally: deliveries and races', 'fr': 'Box Rally : livraisons et courses', 'pt': 'Box Rally: entregas e corridas'},
    'tag': {'es': 'Entregas · Persecuciones · Carreras', 'en': 'Deliveries · Chases · Races', 'fr': 'Livraisons · Poursuites · Courses', 'pt': 'Entregas · Perseguições · Corridas'},
    'lead': {'es': 'Eres el nuevo repartidor de Box Rally, una pequeña empresa de mensajería que se juega el contrato de la ciudad frente a Flash Logística, la gran competidora que no siempre juega limpio. Coge el volante, sigue la flecha y lleva cada paquete a tiempo.',
             'en': 'You are the new driver at Box Rally, a small courier company fighting for the city contract against Flash Logistics, a big rival that does not always play fair. Take the wheel, follow the arrow and get every parcel there on time.',
             'fr': 'Tu es le nouveau livreur de Box Rally, une petite société de livraison qui joue le contrat de la ville face à Flash Logistique, un grand concurrent qui ne joue pas toujours franc jeu. Prends le volant, suis la flèche et livre chaque colis à temps.',
             'pt': 'Você é o novo entregador da Box Rally, uma pequena empresa de entregas que disputa o contrato da cidade com a Flash Logística, uma grande concorrente que nem sempre joga limpo. Assuma o volante, siga a seta e leve cada pacote a tempo.'},
    'jobs_h': {'es': 'Muchos tipos de encargo', 'en': 'Plenty of job types', 'fr': 'De nombreux types de missions', 'pt': 'Muitos tipos de serviço'},
    'jobs': {
        'es': ['Entregas y rutas con varias paradas por toda la ciudad.', 'Urgentes, con el reloj en contra.', 'Frágiles: cada golpe se descuenta del pago.', 'Huidas de las furgonetas de Flash y persecuciones de ladrones.', 'Carreras de paquetes y la Copa de Repartidores en el circuito del Polígono.', 'Carrera con amigos: reta a hasta 3 amigos que estén cerca, sin internet, cada uno con su vehículo del taller, o juega una persecución a dos: uno huye y el otro persigue.'],
        'en': ['Deliveries and routes with several stops all over town.', 'Urgent jobs against the clock.', 'Fragile loads: every bump comes off your pay.', 'Getaways from the Flash vans and chases after thieves.', 'Parcel races and the Couriers Cup at the Industrial Park circuit.', 'Race with friends: challenge up to 3 friends nearby, no internet needed, each in your own garage vehicle, or play a two-player chase: one flees, the other gives chase.'],
        'fr': ['Livraisons et tournées avec plusieurs arrêts dans toute la ville.', 'Urgences, contre la montre.', 'Colis fragiles : chaque choc est retenu sur ta paie.', 'Fuites face aux fourgons de Flash et poursuites de voleurs.', 'Courses de colis et Coupe des Livreurs sur le circuit de la Zone Industrielle.', 'Course entre amis : défie jusqu’à 3 amis à proximité, sans internet, chacun avec son véhicule du garage, ou joue une poursuite à deux : l’un s’enfuit, l’autre le poursuit.'],
        'pt': ['Entregas e rotas com várias paradas pela cidade toda.', 'Urgentes, contra o relógio.', 'Frágeis: cada batida é descontada do pagamento.', 'Fugas das vans da Flash e perseguições a ladrões.', 'Corridas de pacotes e a Copa dos Entregadores no circuito do Distrito Industrial.', 'Corrida com amigos: desafie até 3 amigos por perto, sem internet, cada um com seu veículo da oficina, ou jogue uma perseguição a dois: um foge e o outro persegue.'],
    },
    'more_h': {'es': 'Una historia y un taller', 'en': 'A story and a garage', 'fr': 'Une histoire et un garage', 'pt': 'Uma história e uma oficina'},
    'more': {
        'es': ['Una historia en 10 capítulos; al terminarla puedes seguir con encargos libres.', 'El taller de Toni: mejora motor, frenos, agarre y resistencia, compra furgoneta, moto o deportivo y personaliza tu vehículo.', 'Controles táctiles grandes, en vertical o en horizontal, y la partida se guarda sola.', 'En español, inglés, francés y portugués.'],
        'en': ['A story in 10 chapters; once it is over you can keep taking free jobs.', 'Tony\'s garage: upgrade engine, brakes, grip and toughness, buy a van, a scooter or a sports car and customize your vehicle.', 'Big touch controls in portrait or landscape, and automatic saving.', 'In English, Spanish, French and Portuguese.'],
        'fr': ['Une histoire en 10 chapitres ; une fois terminée, tu peux continuer les courses libres.', 'Le garage de Tony : améliore moteur, freins, adhérence et résistance, achète un fourgon, un scooter ou une sportive et personnalise ton véhicule.', 'Grandes commandes tactiles, en portrait ou en paysage, et sauvegarde automatique.', 'En français, anglais, espagnol et portugais.'],
        'pt': ['Uma história em 10 capítulos; depois dela você pode continuar fazendo serviços livres.', 'A oficina do Toninho: melhore motor, freios, aderência e resistência, compre uma van, uma moto ou um esportivo e personalize seu veículo.', 'Controles de toque grandes, na vertical ou na horizontal, e salvamento automático.', 'Em português, inglês, espanhol e francês.'],
    },
    'alt_feature': {'es': 'Una camioneta roja derrapa por la ciudad perseguida por una furgoneta, con el título Box Rally', 'en': 'A red pickup drifts through the city chased by a van, with the Box Rally title',
                    'fr': 'Un pick-up rouge dérape en ville, poursuivi par un fourgon, avec le titre Box Rally', 'pt': 'Uma picape vermelha derrapa pela cidade perseguida por uma van, com o título Box Rally'},
    'alt_shot': {'es': 'Captura de Box Rally', 'en': 'Box Rally screenshot', 'fr': 'Capture d\'écran de Box Rally', 'pt': 'Captura de tela do Box Rally'},
}

# Spark Town (textos sacados de su ficha de Google Play, repo spark-town)
ST = {
    'title': {'es': 'Spark Town: Puzzle de cables', 'en': 'Spark Town: Cable Puzzle', 'fr': 'Spark Town : Puzzle de câbles', 'pt': 'Spark Town: Puzzle de cabos'},
    'tag': {'es': 'Cables y luces', 'en': 'Cables & lights', 'fr': 'Câbles et lampes', 'pt': 'Cabos e luzes'},
    'lead': {'es': 'Se ha ido la luz en Spark Town. Gira los cables, lleva la corriente desde la central y enciende todas las farolas del pueblo, barrio a barrio.',
             'en': 'The power has gone out in Spark Town. Rotate the cables, carry the current from the power station and light up every lamp in town, one district at a time.',
             'fr': 'Il y a une panne de courant à Spark Town. Fais pivoter les câbles, amène le courant depuis la centrale et allume tous les lampadaires du village, quartier par quartier.',
             'pt': 'Acabou a luz em Spark Town. Gire os cabos, leve a corrente desde a usina e acenda todos os postes da cidade, bairro por bairro.'},
    'rules_h': {'es': 'Cómo se juega', 'en': 'How to play', 'fr': 'Comment jouer', 'pt': 'Como jogar'},
    'rules': {
        'es': ['<b>Toca un cable</b> para girarlo.', 'La corriente sale de la central y <b>solo pasa si los cables encajan</b>.', 'Enciende <b>todas las farolas</b> antes de quedarte sin movimientos.', 'Termina con pocos giros para conseguir las <b>tres estrellas</b>.'],
        'en': ['<b>Tap a cable</b> to rotate it.', 'The current flows out of the power station and <b>only passes when the cables line up</b>.', 'Light up <b>every lamp</b> before you run out of moves.', 'Finish in few turns to earn all <b>three stars</b>.'],
        'fr': ['<b>Touche un câble</b> pour le faire pivoter.', 'Le courant part de la centrale et <b>ne passe que si les câbles se rejoignent</b>.', 'Allume <b>tous les lampadaires</b> avant d\'être à court de coups.', 'Termine en peu de rotations pour gagner les <b>trois étoiles</b>.'],
        'pt': ['<b>Toque em um cabo</b> para girá-lo.', 'A corrente sai da usina e <b>só passa quando os cabos se encaixam</b>.', 'Acenda <b>todos os postes</b> antes de ficar sem movimentos.', 'Termine com poucos giros para ganhar as <b>três estrelas</b>.'],
    },
    'more_h': {'es': 'Cinco barrios, 50 niveles', 'en': 'Five districts, 50 levels', 'fr': 'Cinq quartiers, 50 niveaux', 'pt': 'Cinco bairros, 50 fases'},
    'more': {
        'es': ['La Plaza, el Mercado, el Puerto, el Castillo y la Feria; cada barrio termina con un nivel jefe y se ilumina en el mapa.', 'Mercado: piezas atornilladas y engranajes gemelos que giran juntos.', 'Puerto: puentes en cruz y de esquinas, y niveles con niebla.', 'Castillo: centrales roja y azul; si se mezclan, cortocircuito. Y farolas moradas que necesitan las dos.', 'Feria: engranajes desfasados e inversos, y niebla total.', 'Tutorial guiado, una ayuda gratis en cada nivel y funciona sin conexión.', 'En español, inglés, francés y portugués.'],
        'en': ['The Square, the Market, the Harbour, the Castle and the Fair; each district ends with a boss level and lights up on the map.', 'Market: bolted pieces and twin gears that turn together.', 'Harbour: cross and corner bridges, plus foggy levels.', 'Castle: red and blue power stations; if they mix, short circuit! Plus purple lamps that need both.', 'Fair: offset and reverse gears, and thick fog.', 'Guided tutorial, one free help per level, and it works offline.', 'In English, Spanish, French and Portuguese.'],
        'fr': ['La Place, le Marché, le Port, le Château et la Fête foraine ; chaque quartier se termine par un niveau boss et s\'illumine sur la carte.', 'Marché : des pièces vissées et des engrenages jumeaux qui tournent ensemble.', 'Port : des ponts en croix et d\'angle, et des niveaux dans le brouillard.', 'Château : centrales rouge et bleue ; si elles se mélangent, court-circuit ! Et des lampadaires violets qui ont besoin des deux.', 'Fête foraine : des engrenages décalés et inversés, et un brouillard épais.', 'Tutoriel guidé, une aide gratuite par niveau, et le jeu fonctionne hors connexion.', 'En français, anglais, espagnol et portugais.'],
        'pt': ['A Praça, o Mercado, o Porto, o Castelo e a Feira; cada bairro termina com uma fase chefe e se ilumina no mapa.', 'Mercado: peças parafusadas e engrenagens gêmeas que giram juntas.', 'Porto: pontes em cruz e de cantos, e fases com neblina.', 'Castelo: usinas vermelha e azul; se elas se misturarem, curto-circuito! E postes roxos que precisam das duas.', 'Feira: engrenagens defasadas e invertidas, e neblina total.', 'Tutorial guiado, uma ajuda grátis por fase e funciona sem internet.', 'Em português, inglês, espanhol e francês.'],
    },
    'alt_feature': {'es': 'Un pueblo de noche con farolas encendidas y cables de luz, con el título Spark Town', 'en': 'A town at night with glowing street lamps and power cables, with the Spark Town title',
                    'fr': 'Un village la nuit avec des lampadaires allumés et des câbles électriques, avec le titre Spark Town', 'pt': 'Uma cidade à noite com postes acesos e cabos de luz, com o título Spark Town'},
    'alt_shot': {'es': 'Captura de Spark Town', 'en': 'Spark Town screenshot', 'fr': 'Capture d\'écran de Spark Town', 'pt': 'Captura de tela do Spark Town'},
}

# Culture Quizzes (en cada idioma tiene el nombre de la app en ese idioma)
CQ = {
    'name': {'es': 'Preguntas Cultura', 'en': 'Culture Quizzes', 'fr': 'Questions Culture', 'pt': 'Perguntas Cultura'},
    'title': {'es': 'Preguntas Cultura: quiz de cultura general', 'en': 'Culture Quizzes: general knowledge trivia', 'fr': 'Questions Culture : quiz de culture générale', 'pt': 'Perguntas Cultura: quiz de conhecimentos gerais'},
    'tag': {'es': 'Cultura general', 'en': 'General knowledge', 'fr': 'Culture générale', 'pt': 'Conhecimentos gerais'},
    'lead': {'es': '¿Cuánto sabes? Más de 1000 preguntas de cultura general en seis categorías: Arte y Literatura, Cine, Geografía, Historia, Ciencia y Filosofía. Empiezan fáciles y se van poniendo difíciles.',
             'en': 'How much do you know? Over 1,000 general knowledge questions in six categories: Art and Literature, Cinema, Geography, History, Science and Philosophy. They start easy and get harder as you go.',
             'fr': 'Que savez-vous vraiment ? Plus de 1 000 questions de culture générale dans six catégories : Art et Littérature, Cinéma, Géographie, Histoire, Sciences et Philosophie. Elles commencent faciles et deviennent de plus en plus difficiles.',
             'pt': 'Quanto você sabe? Mais de 1.000 perguntas de conhecimentos gerais em seis categorias: Arte e Literatura, Cinema, Geografia, História, Ciência e Filosofia. Começam fáceis e vão ficando difíceis.'},
    'rules_h': {'es': 'Cómo se juega', 'en': 'How to play', 'fr': 'Comment jouer', 'pt': 'Como jogar'},
    'rules': {
        'es': ['Elige una <b>categoría</b> y un cuestionario de <b>10, 24 o 40</b> preguntas.', 'Cada pregunta tiene <b>cuatro respuestas</b> y solo una es correcta.', 'Tienes <b>tres vidas</b>, y cuanto más avanzas, más difíciles son las preguntas y menos tiempo tienes.'],
        'en': ['Choose a <b>category</b> and a quiz of <b>10, 24 or 40</b> questions.', 'Each question has <b>four answers</b> and only one is right.', 'You have <b>three lives</b>, and the further you get, the harder the questions and the less time you have.'],
        'fr': ['Choisissez une <b>catégorie</b> et un quiz de <b>10, 24 ou 40</b> questions.', 'Chaque question propose <b>quatre réponses</b> et une seule est correcte.', 'Vous avez <b>trois vies</b>, et plus vous avancez, plus les questions sont difficiles et moins vous avez de temps.'],
        'pt': ['Escolha uma <b>categoria</b> e um quiz de <b>10, 24 ou 40</b> perguntas.', 'Cada pergunta tem <b>quatro respostas</b> e só uma é correta.', 'Você tem <b>três vidas</b>, e quanto mais avança, mais difíceis ficam as perguntas e menos tempo você tem.'],
    },
    'more_h': {'es': 'Además', 'en': 'And also', 'fr': 'Et aussi', 'pt': 'E mais'},
    'more': {
        'es': ['Contrarreloj: todas las preguntas que puedas en 180 segundos, mezclando categorías.', 'Clasificación de Google Play Juegos para comparar tu puntuación.', 'Medallas de bronce, plata y oro en cada categoría, y tu récord en cada una.', 'En español, inglés, francés, italiano y portugués, con preguntas pensadas para cada idioma.', 'En vertical y en horizontal, en móvil y en tablet.'],
        'en': ['Time trial: as many questions as you can in 180 seconds, mixing all categories.', 'Google Play Games leaderboard to compare your score.', 'Bronze, silver and gold medals in every category, and your record in each one.', 'In English, Spanish, French, Italian and Portuguese, with questions written for each language.', 'Portrait and landscape, on phones and tablets.'],
        'fr': ['Contre-la-montre : un maximum de questions en 180 secondes, toutes catégories confondues.', 'Classement Google Play Jeux pour comparer votre score.', 'Des médailles de bronze, d\'argent et d\'or dans chaque catégorie, et votre record dans chacune.', 'En français, anglais, espagnol, italien et portugais, avec des questions écrites pour chaque langue.', 'En mode portrait et paysage, sur téléphone et tablette.'],
        'pt': ['Contra o relógio: o máximo de perguntas que puder em 180 segundos, misturando as categorias.', 'Ranking do Google Play Games para comparar sua pontuação.', 'Medalhas de bronze, prata e ouro em cada categoria, e seu recorde em cada uma.', 'Em português, inglês, espanhol, francês e italiano, com perguntas feitas para cada idioma.', 'Na vertical e na horizontal, no celular e no tablet.'],
    },
    'alt_feature': {'es': 'Logo de Preguntas Cultura con dos capturas del juego', 'en': 'Culture Quizzes logo with two screenshots of the game',
                    'fr': 'Logo de Questions Culture avec deux captures du jeu', 'pt': 'Logo do Perguntas Cultura com duas capturas do jogo'},
    'alt_shot': {'es': 'Captura de Preguntas Cultura', 'en': 'Culture Quizzes screenshot', 'fr': 'Capture d\'écran de Questions Culture', 'pt': 'Captura de tela do Perguntas Cultura'},
}

DD = {
    'title': {'es': 'Deepdoku: Parejas del abismo', 'en': 'Deepdoku: Pairs of the Abyss', 'fr': 'Deepdoku : paires des abysses', 'pt': 'Deepdoku: Pares do abismo'},
    'tag': {'es': 'Parejas del abismo', 'en': 'Pairs of the abyss', 'fr': 'Les paires des abysses', 'pt': 'Pares do abismo'},
    'lead': {'es': 'Baja al fondo del mar y encuentra las parejas de animales que se esconden en cada zona. Un puzzle de lógica nuevo, con reglas que se entienden en un minuto y niveles que dan mucho que pensar.',
             'en': 'Dive to the bottom of the sea and find the pairs of animals hiding in every zone. A new logic puzzle with rules you learn in a minute and levels that really make you think.',
             'fr': 'Plonge au fond de la mer et trouve les paires d\'animaux cachées dans chaque zone. Un nouveau puzzle de logique, avec des règles qu\'on comprend en une minute et des niveaux qui font vraiment réfléchir.',
             'pt': 'Mergulhe até o fundo do mar e encontre os pares de animais escondidos em cada zona. Um quebra-cabeça de lógica novo, com regras que você aprende em um minuto e níveis que fazem pensar de verdade.'},
    'rules_h': {'es': 'Tres reglas', 'en': 'Three rules', 'fr': 'Trois règles', 'pt': 'Três regras'},
    'rules': {
        'es': ['Cada <b>zona de color</b> esconde <b>una pareja</b>: dos animales pegados, lado con lado.', 'Los <b>números</b> de los bordes dicen cuántos animales hay en cada fila y columna.', 'Las parejas <b>no se tocan</b> entre sí, ni siquiera en diagonal.'],
        'en': ['Each <b>coloured zone</b> hides <b>one pair</b>: two animals side by side.', 'The <b>numbers</b> on the edges tell how many animals are in each row and column.', 'Pairs <b>never touch</b> each other, not even diagonally.'],
        'fr': ['Chaque <b>zone de couleur</b> cache <b>une paire</b> : deux animaux collés, côte à côte.', 'Les <b>nombres</b> sur les bords indiquent combien d\'animaux il y a dans chaque ligne et colonne.', 'Les paires <b>ne se touchent pas</b>, même en diagonale.'],
        'pt': ['Cada <b>zona colorida</b> esconde <b>um par</b>: dois animais grudados, lado a lado.', 'Os <b>números</b> nas bordas dizem quantos animais há em cada linha e coluna.', 'Os pares <b>não se tocam</b>, nem na diagonal.'],
    },
    'more_h': {'es': 'De la superficie a la fosa', 'en': 'From the surface to the trench', 'fr': 'De la surface à la fosse', 'pt': 'Da superfície até a fossa'},
    'more': {
        'es': ['30 niveles en seis zonas de profundidad, de 4×4 a 8×8, todos con una única solución que se encuentra solo con lógica.', '3 burbujas de oxígeno por nivel: cada animal mal colocado gasta una.', 'Pistas que explican el porqué del siguiente paso.', 'Ocho especies de las profundidades, cada una con un dato curioso real.', 'En español, inglés, francés y portugués.'],
        'en': ['30 levels across six depth zones, from 4×4 to 8×8, each with a single solution you can reach with logic alone.', '3 oxygen bubbles per level: every misplaced animal uses one.', 'Hints that explain why the next step works.', 'Eight deep-sea species, each with a real fun fact.', 'In English, Spanish, French and Portuguese.'],
        'fr': ['30 niveaux dans six zones de profondeur, de 4×4 à 8×8, chacun avec une seule solution qu\'on trouve uniquement par la logique.', '3 bulles d\'oxygène par niveau : chaque animal mal placé en coûte une.', 'Des indices qui expliquent pourquoi l\'étape suivante fonctionne.', 'Huit espèces des abysses, chacune avec une vraie anecdote.', 'En français, anglais, espagnol et portugais.'],
        'pt': ['30 níveis em seis zonas de profundidade, de 4×4 a 8×8, todos com uma única solução que se encontra só com lógica.', '3 bolhas de oxigênio por nível: cada animal no lugar errado gasta uma.', 'Dicas que explicam o porquê do próximo passo.', 'Oito espécies do fundo do mar, cada uma com uma curiosidade real.', 'Em português, inglês, espanhol e francês.'],
    },
    'alt_feature': {'es': 'Tablero de puzzle con parejas de animales de las profundidades que brillan en el fondo del mar', 'en': 'Puzzle board with glowing pairs of deep-sea animals on the ocean floor',
                    'fr': 'Plateau de puzzle avec des paires d\'animaux des abysses qui brillent au fond de la mer', 'pt': 'Tabuleiro de quebra-cabeça com pares de animais do fundo do mar brilhando no oceano'},
    'alt_shot': {'es': 'Captura de Deepdoku', 'en': 'Deepdoku screenshot', 'fr': 'Capture d\'écran de Deepdoku', 'pt': 'Captura de tela do Deepdoku'},
}

# Apps a las que se aplica la política (añade aquí cada app nueva)
APPS = ['Deepdoku', 'Culture Quizzes', 'Box Rally', 'Spark Town']

# Política de privacidad común a todas las apps: (título de sección, HTML) por idioma
def _apps(l):
    return ', '.join(APPS)

POLICY = {
    'es': {
        'title': f'Política de privacidad de {DEV}',
        'meta': f'Última actualización: {UPDATED["es"]}',
        'intro': f'Esta política se aplica a todas las apps y juegos que {DEV} publica en Google Play (actualmente: {_apps("es")}). Resumen: <b>nuestras apps no piden registro ni recogen tu nombre, tu correo ni otros datos que te identifiquen</b>; tu progreso se guarda solo en tu móvil, los anuncios los sirve Google AdMob, que puede usar el ID de publicidad del dispositivo, y Culture Quizzes y Deepdoku usan Google Analytics para obtener estadísticas de uso.',
        'sections': [
            ('Responsable', f'<p>{DEV}. Contacto: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
            ('Datos que no recogemos', '<p>Nuestras apps no tienen cuentas de usuario propias y no recogen tu nombre, correo electrónico, ubicación, contactos, fotos ni ningún otro dato personal. No tenemos servidores propios: no recibimos ni almacenamos información sobre ti, salvo las estadísticas de uso de Google Analytics descritas más abajo.</p>'),
            ('Datos que se guardan en tu móvil', '<p>Las apps guardan en su almacenamiento local tu progreso (por ejemplo, niveles superados, puntuaciones o estrellas) y tus ajustes (sonido, idioma). Estos datos no salen de tu dispositivo y se borran si desinstalas la app o borras sus datos desde los ajustes de Android.</p>'),
            ('Juego con móviles cercanos (Box Rally)', '<p>La opción «Carrera con amigos» de Box Rally conecta tu móvil directamente con los de alrededor mediante Nearby Connections de los servicios de Google Play, por Bluetooth y wifi, sin internet ni servidores. Para ello pide el permiso de dispositivos cercanos (en versiones antiguas de Android, el de ubicación, que solo se usa para encontrar esos móviles: la ubicación no se guarda ni se envía). Solo se pide al entrar en esa opción. Entre los móviles de la carrera se intercambian el nombre que escribas, el aspecto de tu vehículo y su posición durante la carrera; no se guardan al terminar.</p>'),
            ('Publicidad (Google AdMob)', '<p>Nuestras apps muestran anuncios de Google AdMob, un servicio de Google. Para mostrar los anuncios, medirlos, evitar el fraude y, si lo aceptas, personalizarlos, el SDK de Google Mobile Ads puede recoger y tratar:</p><ul><li>el ID de publicidad de tu dispositivo;</li><li>la dirección IP y una ubicación aproximada deducida de ella;</li><li>información del dispositivo y del sistema (modelo, versión de Android, idioma);</li><li>tus interacciones con los anuncios y datos de diagnóstico y rendimiento de la app.</li></ul><p>Algunas apps ofrecen anuncios bonificados: los ves solo si quieres, a cambio de una ventaja en el juego (por ejemplo, una pista), y no se recoge ningún dato adicional por ello.</p><p>Google trata estos datos según su propia política: <a href="https://policies.google.com/privacy">Política de privacidad de Google</a> y <a href="https://policies.google.com/technologies/partner-sites">cómo usa Google la información de las apps que utilizan sus servicios</a>.</p>'),
            ('Estadísticas de uso (Google Analytics para Firebase)', '<p>Culture Quizzes y Deepdoku usan Google Analytics para Firebase, un servicio de Google, para saber cómo se usan las apps y mejorarlas: qué pantallas se abren, qué categorías o niveles se juegan y cómo terminan, las pistas usadas, las puntuaciones y los logros conseguidos. Para ello, el SDK de Google Analytics recoge:</p><ul><li>un identificador de instalación de la app, que no está asociado a tu identidad;</li><li>las pantallas que visitas, las sesiones y los eventos del juego indicados arriba;</li><li>una ubicación aproximada deducida de la dirección IP enmascarada de tu dispositivo.</li></ul><p>No usamos estos datos para publicidad: las apps no envían a Google Analytics el ID de publicidad y tienen desactivadas sus señales de publicidad. Google trata estos datos según su <a href="https://policies.google.com/privacy">Política de privacidad</a>.</p>'),
            ('Clasificaciones y logros (Google Play Juegos)', '<p>Si una app tiene clasificaciones o logros, usa Google Play Juegos. Si decides iniciar sesión, Google comparte con la app tu nombre de jugador, tu avatar y tus puntuaciones para mostrarlos en las clasificaciones. Lo gestiona Google según su <a href="https://policies.google.com/privacy">Política de privacidad</a> y puedes cambiar la visibilidad de tu perfil en la app Google Play Juegos.</p>'),
            ('Consentimiento', '<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, al abrir la app se te pide el consentimiento para el uso de datos en la publicidad. Puedes cambiar tu elección cuando quieras en <b>Opciones de privacidad</b>, dentro de la información o los ajustes de cada app. También puedes restablecer o eliminar el ID de publicidad en <b>Ajustes de Android → Google → Anuncios</b>.</p>'),
            ('Menores', '<p>Nuestras apps no están dirigidas a menores de 13 años, aunque su contenido sea apto para todos los públicos. No recogemos a sabiendas datos de menores. Si crees que un menor nos ha facilitado datos, escríbenos y los eliminaremos.</p>'),
            ('Con quién se comparten los datos', '<p>No vendemos ni compartimos datos personales. Los únicos datos que salen del dispositivo son los que tratan los servicios de Google descritos arriba, siempre transmitidos de forma cifrada, y, en Box Rally, lo que se intercambia con los móviles de una carrera con amigos.</p>'),
            ('Tus derechos', '<p>De acuerdo con el RGPD tienes derecho de acceso, rectificación, supresión, oposición, limitación y portabilidad. Como nosotros no guardamos datos tuyos, para los datos de los servicios de Google puedes ejercerlos directamente ante Google o escribirnos y te ayudaremos. También puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>'),
            ('Cambios en esta política', '<p>Si cambiamos esta política, publicaremos la nueva versión en esta misma página con la fecha de actualización.</p>'),
        ],
    },
    'en': {
        'title': f'{DEV} privacy policy',
        'meta': f'Last updated: {UPDATED["en"]}',
        'intro': f'This policy applies to all apps and games that {DEV} publishes on Google Play (currently: {_apps("en")}). In short: <b>our apps do not ask you to sign up and do not collect your name, email or other data that identifies you</b>; your progress is stored only on your phone, ads are served by Google AdMob, which may use the device\'s advertising ID, and Culture Quizzes and Deepdoku use Google Analytics for usage statistics.',
        'sections': [
            ('Controller', f'<p>{DEV}. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
            ('Data we do not collect', '<p>Our apps have no user accounts of their own and do not collect your name, email address, location, contacts, photos or any other personal data. We have no servers of our own: we do not receive or store any information about you, except the Google Analytics usage statistics described below.</p>'),
            ('Data stored on your phone', '<p>The apps store your progress (for example completed levels, scores or stars) and your settings (sound, language) in their local storage. This data never leaves your device and is deleted if you uninstall the app or clear its data in Android settings.</p>'),
            ('Playing with nearby phones (Box Rally)', '<p>The “Race with friends” option in Box Rally connects your phone directly with phones around you using Nearby Connections from Google Play services, over Bluetooth and Wi‑Fi, with no internet or servers. To do so it asks for the nearby devices permission (on older Android versions, the location permission, used only to find those phones: your location is not stored or sent). It is only requested when you open that option. The phones in the race exchange the name you type, your vehicle’s look and its position during the race; none of this is kept afterwards.</p>'),
            ('Advertising (Google AdMob)', '<p>Our apps show ads from Google AdMob, a Google service. To show ads, measure them, prevent fraud and, if you agree, personalise them, the Google Mobile Ads SDK may collect and process:</p><ul><li>your device\'s advertising ID;</li><li>your IP address and an approximate location derived from it;</li><li>device and system information (model, Android version, language);</li><li>your interactions with ads, and app diagnostics and performance data.</li></ul><p>Some apps offer rewarded ads: you only watch them if you want to, in exchange for an in-game advantage (for example, a hint), and no additional data is collected for this.</p><p>Google processes this data under its own policy: <a href="https://policies.google.com/privacy">Google Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>.</p>'),
            ('Usage statistics (Google Analytics for Firebase)', '<p>Culture Quizzes and Deepdoku use Google Analytics for Firebase, a Google service, to understand how the apps are used and improve them: which screens are opened, which categories or levels are played and how they end, hints used, scores and achievements earned. To do this, the Google Analytics SDK collects:</p><ul><li>an app installation identifier, which is not associated with your identity;</li><li>the screens you visit, sessions and the game events listed above;</li><li>an approximate location derived from your device\'s masked IP address.</li></ul><p>We do not use this data for advertising: the apps do not send the advertising ID to Google Analytics and have their advertising signals turned off. Google processes this data under its <a href="https://policies.google.com/privacy">Privacy Policy</a>.</p>'),
            ('Leaderboards and achievements (Google Play Games)', '<p>If an app has leaderboards or achievements, it uses Google Play Games. If you choose to sign in, Google shares your player name, avatar and scores with the app to show them on the leaderboards. This is handled by Google under its <a href="https://policies.google.com/privacy">Privacy Policy</a>, and you can change your profile visibility in the Google Play Games app.</p>'),
            ('Consent', '<p>If you are in the European Economic Area, the United Kingdom or Switzerland, the app asks for your consent to the use of data for advertising when you open it. You can change your choice at any time in <b>Privacy options</b>, in each app\'s information or settings. You can also reset or delete your advertising ID in <b>Android Settings → Google → Ads</b>.</p>'),
            ('Children', '<p>Our apps are not directed at children under 13, even when their content is suitable for everyone. We do not knowingly collect data from children. If you believe a child has given us data, contact us and we will delete it.</p>'),
            ('Who data is shared with', '<p>We do not sell or share personal data. The only data that leaves the device is the data processed by the Google services described above, always transmitted in encrypted form, and, in Box Rally, what is exchanged with the phones in a race with friends.</p>'),
            ('Your rights', '<p>Under the GDPR you have the right of access, rectification, erasure, objection, restriction and portability. As we do not hold any of your data, you can exercise these rights for data processed by Google services directly with Google, or write to us and we will help you. You can also complain to your local data protection authority.</p>'),
            ('Changes to this policy', '<p>If we change this policy, we will publish the new version on this page with the date it was updated.</p>'),
        ],
    },
    'fr': {
        'title': f'Politique de confidentialité de {DEV}',
        'meta': f'Dernière mise à jour : {UPDATED["fr"]}',
        'intro': f'Cette politique s\'applique à toutes les applications et à tous les jeux que {DEV} publie sur Google Play (actuellement : {_apps("fr")}). En résumé : <b>nos applications ne demandent pas de créer de compte et ne collectent ni ton nom, ni ton e-mail, ni d\'autres données qui t\'identifient</b> ; ta progression est enregistrée uniquement sur ton téléphone, les publicités sont diffusées par Google AdMob, qui peut utiliser l\'identifiant publicitaire de l\'appareil, et Culture Quizzes et Deepdoku utilisent Google Analytics pour obtenir des statistiques d\'utilisation.',
        'sections': [
            ('Responsable', f'<p>{DEV}. Contact : <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
            ('Données que nous ne collectons pas', '<p>Nos applications n\'ont pas de comptes utilisateur propres et ne collectent ni ton nom, ni ton adresse e-mail, ni ta position, ni tes contacts, ni tes photos, ni aucune autre donnée personnelle. Nous n\'avons pas de serveurs : nous ne recevons ni ne stockons aucune information sur toi, sauf les statistiques d\'utilisation de Google Analytics décrites plus bas.</p>'),
            ('Données enregistrées sur ton téléphone', '<p>Les applications enregistrent ta progression (par exemple niveaux terminés, scores ou étoiles) et tes réglages (son, langue) dans leur stockage local. Ces données ne quittent pas ton appareil et sont supprimées si tu désinstalles l\'application ou effaces ses données dans les paramètres d\'Android.</p>'),
            ('Jeu avec des téléphones à proximité (Box Rally)', '<p>L’option « Course entre amis » de Box Rally connecte directement ton téléphone à ceux qui sont autour grâce à Nearby Connections des services Google Play, par Bluetooth et Wi‑Fi, sans internet ni serveurs. Pour cela, elle demande l’autorisation « Appareils à proximité » (sur les anciennes versions d’Android, celle de localisation, utilisée uniquement pour trouver ces téléphones : ta position n’est ni enregistrée ni envoyée). Elle n’est demandée qu’en ouvrant cette option. Les téléphones de la course échangent le nom que tu saisis, l’apparence de ton véhicule et sa position pendant la course ; rien n’est conservé ensuite.</p>'),
            ('Publicité (Google AdMob)', '<p>Nos applications affichent des publicités Google AdMob, un service de Google. Pour afficher les publicités, les mesurer, prévenir la fraude et, si tu l\'acceptes, les personnaliser, le SDK Google Mobile Ads peut collecter et traiter :</p><ul><li>l\'identifiant publicitaire de ton appareil ;</li><li>ton adresse IP et une localisation approximative qui en est déduite ;</li><li>des informations sur l\'appareil et le système (modèle, version d\'Android, langue) ;</li><li>tes interactions avec les publicités ainsi que des données de diagnostic et de performance de l\'application.</li></ul><p>Certaines applications proposent des publicités récompensées : tu ne les regardes que si tu le veux, en échange d\'un avantage dans le jeu (par exemple un indice), et aucune donnée supplémentaire n\'est collectée pour cela.</p><p>Google traite ces données selon sa propre politique : <a href="https://policies.google.com/privacy">Règles de confidentialité de Google</a> et <a href="https://policies.google.com/technologies/partner-sites">comment Google utilise les informations des applications qui utilisent ses services</a>.</p>'),
            ('Statistiques d\'utilisation (Google Analytics pour Firebase)', '<p>Culture Quizzes et Deepdoku utilisent Google Analytics pour Firebase, un service de Google, pour savoir comment les applications sont utilisées et les améliorer : quels écrans sont ouverts, quelles catégories ou quels niveaux sont joués et comment ils se terminent, les indices utilisés, les scores et les succès obtenus. Pour cela, le SDK Google Analytics collecte :</p><ul><li>un identifiant d\'installation de l\'application, qui n\'est pas associé à ton identité ;</li><li>les écrans que tu consultes, les sessions et les événements de jeu indiqués ci-dessus ;</li><li>une localisation approximative déduite de l\'adresse IP masquée de ton appareil.</li></ul><p>Nous n\'utilisons pas ces données pour la publicité : les applications n\'envoient pas l\'identifiant publicitaire à Google Analytics et leurs signaux publicitaires sont désactivés. Google traite ces données selon ses <a href="https://policies.google.com/privacy">Règles de confidentialité</a>.</p>'),
            ('Classements et succès (Google Play Jeux)', '<p>Si une application a des classements ou des succès, elle utilise Google Play Jeux. Si tu choisis de te connecter, Google partage avec l\'application ton nom de joueur, ton avatar et tes scores pour les afficher dans les classements. Google gère ces données selon ses <a href="https://policies.google.com/privacy">Règles de confidentialité</a>, et tu peux modifier la visibilité de ton profil dans l\'application Google Play Jeux.</p>'),
            ('Consentement', '<p>Si tu te trouves dans l\'Espace économique européen, au Royaume-Uni ou en Suisse, l\'application te demande ton consentement à l\'utilisation des données pour la publicité à l\'ouverture. Tu peux modifier ton choix à tout moment dans <b>Options de confidentialité</b>, dans les informations ou les réglages de chaque application. Tu peux aussi réinitialiser ou supprimer ton identifiant publicitaire dans <b>Paramètres Android → Google → Annonces</b>.</p>'),
            ('Mineurs', '<p>Nos applications ne s\'adressent pas aux enfants de moins de 13 ans, même lorsque leur contenu convient à tous. Nous ne collectons pas sciemment de données concernant des mineurs. Si tu penses qu\'un enfant nous a fourni des données, contacte-nous et nous les supprimerons.</p>'),
            ('Avec qui les données sont partagées', '<p>Nous ne vendons ni ne partageons de données personnelles. Les seules données qui quittent l\'appareil sont celles traitées par les services Google décrits ci-dessus, toujours transmises de manière chiffrée, et, dans Box Rally, ce qui est échangé avec les téléphones d\'une course entre amis.</p>'),
            ('Tes droits', '<p>Conformément au RGPD, tu disposes d\'un droit d\'accès, de rectification, d\'effacement, d\'opposition, de limitation et de portabilité. Comme nous ne conservons aucune donnée te concernant, tu peux exercer ces droits pour les données traitées par les services Google directement auprès de Google, ou nous écrire et nous t\'aiderons. Tu peux aussi introduire une réclamation auprès de la CNIL (<a href="https://www.cnil.fr">www.cnil.fr</a>) ou de l\'autorité de ton pays.</p>'),
            ('Modifications de cette politique', '<p>Si nous modifions cette politique, nous publierons la nouvelle version sur cette page avec sa date de mise à jour.</p>'),
        ],
    },
    'pt': {
        'title': f'Política de privacidade da {DEV}',
        'meta': f'Última atualização: {UPDATED["pt"]}',
        'intro': f'Esta política se aplica a todos os apps e jogos que a {DEV} publica no Google Play (atualmente: {_apps("pt")}). Em resumo: <b>nossos apps não pedem cadastro e não coletam seu nome, e-mail nem outros dados que identifiquem você</b>; seu progresso fica salvo só no seu celular, os anúncios são exibidos pelo Google AdMob, que pode usar o ID de publicidade do dispositivo, e o Culture Quizzes e o Deepdoku usam o Google Analytics para obter estatísticas de uso.',
        'sections': [
            ('Responsável', f'<p>{DEV}. Contato: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
            ('Dados que não coletamos', '<p>Nossos apps não têm contas de usuário próprias e não coletam seu nome, e-mail, localização, contatos, fotos nem nenhum outro dado pessoal. Não temos servidores próprios: não recebemos nem armazenamos informações sobre você, exceto as estatísticas de uso do Google Analytics descritas mais abaixo.</p>'),
            ('Dados salvos no seu celular', '<p>Os apps salvam no armazenamento local o seu progresso (por exemplo, níveis concluídos, pontuações ou estrelas) e as suas configurações (som, idioma). Esses dados não saem do seu dispositivo e são apagados se você desinstalar o app ou limpar os dados dele nas configurações do Android.</p>'),
            ('Jogo com celulares por perto (Box Rally)', '<p>A opção “Corrida com amigos” do Box Rally conecta seu celular diretamente aos que estão por perto usando o Nearby Connections dos serviços do Google Play, por Bluetooth e Wi‑Fi, sem internet nem servidores. Para isso, pede a permissão de dispositivos por perto (em versões antigas do Android, a de localização, usada só para encontrar esses celulares: a localização não é guardada nem enviada). Ela só é pedida ao abrir essa opção. Os celulares da corrida trocam o nome que você digitar, a aparência do seu veículo e a posição dele durante a corrida; nada disso é guardado depois.</p>'),
            ('Publicidade (Google AdMob)', '<p>Nossos apps exibem anúncios do Google AdMob, um serviço do Google. Para exibir os anúncios, medi-los, evitar fraudes e, se você concordar, personalizá-los, o SDK do Google Mobile Ads pode coletar e tratar:</p><ul><li>o ID de publicidade do seu dispositivo;</li><li>o endereço IP e uma localização aproximada obtida a partir dele;</li><li>informações do dispositivo e do sistema (modelo, versão do Android, idioma);</li><li>suas interações com os anúncios e dados de diagnóstico e desempenho do app.</li></ul><p>Alguns apps oferecem anúncios premiados: você só assiste se quiser, em troca de uma vantagem no jogo (por exemplo, uma dica), e nenhum dado adicional é coletado por isso.</p><p>O Google trata esses dados de acordo com a própria política: <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a> e <a href="https://policies.google.com/technologies/partner-sites">como o Google usa as informações de apps que utilizam seus serviços</a>.</p>'),
            ('Estatísticas de uso (Google Analytics para Firebase)', '<p>O Culture Quizzes e o Deepdoku usam o Google Analytics para Firebase, um serviço do Google, para saber como os apps são usados e melhorá-los: quais telas são abertas, quais categorias ou níveis são jogados e como terminam, as dicas usadas, as pontuações e as conquistas obtidas. Para isso, o SDK do Google Analytics coleta:</p><ul><li>um identificador de instalação do app, que não está associado à sua identidade;</li><li>as telas que você visita, as sessões e os eventos do jogo indicados acima;</li><li>uma localização aproximada obtida a partir do endereço IP mascarado do seu dispositivo.</li></ul><p>Não usamos esses dados para publicidade: os apps não enviam o ID de publicidade ao Google Analytics e têm os sinais de publicidade desativados. O Google trata esses dados de acordo com a <a href="https://policies.google.com/privacy">Política de Privacidade</a> dele.</p>'),
            ('Placares e conquistas (Google Play Games)', '<p>Se um app tiver placares ou conquistas, ele usa o Google Play Games. Se você decidir entrar, o Google compartilha com o app seu nome de jogador, seu avatar e suas pontuações para exibi-los nos placares. Isso é gerenciado pelo Google de acordo com a <a href="https://policies.google.com/privacy">Política de Privacidade</a> dele, e você pode alterar a visibilidade do seu perfil no app Google Play Games.</p>'),
            ('Consentimento', '<p>Se você estiver no Espaço Econômico Europeu, no Reino Unido ou na Suíça, o app pede seu consentimento para o uso de dados em publicidade ao ser aberto. Você pode mudar sua escolha quando quiser em <b>Opções de privacidade</b>, nas informações ou configurações de cada app. Também pode redefinir ou excluir o ID de publicidade em <b>Configurações do Android → Google → Anúncios</b>.</p>'),
            ('Menores de idade', '<p>Nossos apps não são direcionados a menores de 13 anos, mesmo quando o conteúdo é adequado para todos os públicos. Não coletamos intencionalmente dados de menores. Se você acha que uma criança nos forneceu dados, entre em contato e vamos excluí-los.</p>'),
            ('Com quem os dados são compartilhados', '<p>Não vendemos nem compartilhamos dados pessoais. Os únicos dados que saem do dispositivo são os tratados pelos serviços do Google descritos acima, sempre transmitidos de forma criptografada, e, no Box Rally, o que é trocado com os celulares de uma corrida com amigos.</p>'),
            ('Seus direitos', '<p>De acordo com a LGPD e o RGPD, você tem direito de acesso, correção, eliminação, oposição, limitação e portabilidade. Como não guardamos dados seus, para os dados tratados pelos serviços do Google você pode exercer esses direitos diretamente com o Google ou nos escrever, que ajudamos. Você também pode reclamar à ANPD (<a href="https://www.gov.br/anpd">www.gov.br/anpd</a>).</p>'),
            ('Alterações nesta política', '<p>Se alterarmos esta política, publicaremos a nova versão nesta página com a data de atualização.</p>'),
        ],
    },
}

def each(fn):
    """Un bloque por idioma: fn(l) → HTML."""
    return ''.join(f'<div data-l="{l}">{fn(l)}</div>' for l in LANGS)


def span(d):
    return ''.join(f'<span data-l="{l}">{d[l]}</span>' for l in LANGS)


def page(path, titles, body, desc, dark=False):
    depth = len(path.split('/')) if path else 0
    up = '../' * depth
    metas = ''.join(f'<meta name="title-{l}" content="{titles[l]}">' for l in LANGS)
    html = f'''<!doctype html>
<html lang="es" data-lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titles["es"]}</title>
{metas}
<meta name="description" content="{desc}">
<meta name="theme-color" content="{'#081428' if dark else '#1f5fd6'}">
<link rel="icon" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&family=Nunito:wght@500;700;800&display=swap">
<meta property="og:image" content="https://rirofer82.github.io/assets/img/og.jpg">
<link rel="stylesheet" href="{up}assets/css/site.css?v={VER["css"]}">
<script src="{up}assets/js/lang.js?v={VER["js"]}"></script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{up or './'}"><img src="{up}assets/img/rrf-logo.png" alt="">{DEV}</a>
  <nav class="links"><a href="{up or './'}#apps">{span(UI["nav_apps"])}</a><a href="{up}privacy/">{span(UI["nav_privacy"])}</a></nav>
  <div class="langs" id="langs">
    <button type="button" class="lang-toggle" aria-expanded="false" aria-controls="lang-list" aria-label="Idioma / Language"><span class="cur">ES</span><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <div class="lang-list" id="lang-list" role="group" aria-label="Idioma / Language">{''.join(f'<button type="button" data-set="{l}" aria-pressed="{str(l == "es").lower()}"><b>{l.upper()}</b><span class="lname">{NAMES[l]}</span></button>' for l in LANGS)}</div>
  </div>
</div></header>
{body}
<footer class="bottom"><div class="wrap">
  <span>© 2026 {DEV}</span>
  <span>{span(UI["contact"])}: <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></footer>
</body>
</html>
'''
    out = os.path.join(ROOT, path, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(html)
    print(out)


def play_button(l, url=PLAY_URL, live=None):
    if PLAY_LIVE if live is None else live:
        return f'<a class="btn" href="{url}">{UI["play"][l]}</a>'
    return f'<span class="btn soon">{UI["soon"][l]}</span>'


# portada
page('', HOME['title'], f'''
<main class="wrap">
  <section class="hero"><img class="banner" src="assets/img/banner.webp" alt="RRF-APPS" width="1600" height="900">{each(lambda l: f'<h1>{HOME["h1"][l]}</h1><p>{HOME["lead"][l]}</p>')}</section>
  <h2 class="section" id="apps">{span(HOME["games"])}</h2>
  <div class="apps">
    <a class="app" href="deepdoku/"><img src="deepdoku/img/icon.webp" alt="" width="84" height="84">
      <div><h3>Deepdoku</h3>{each(lambda l: f'<p>{HOME["dd_short"][l]}</p><span class="tag">{HOME["dd_tag"][l]}</span>')}</div></a>
    <a class="app" href="culture-quizzes/"><img src="culture-quizzes/img/icon.webp" alt="" width="84" height="84">
      <div>{each(lambda l: f'<h3>{CQ["name"][l]}</h3><p>{HOME["cq_short"][l]}</p><span class="tag">{HOME["cq_tag"][l]}</span>')}</div></a>
    <a class="app" href="box-rally/"><img src="box-rally/img/icon.webp" alt="" width="84" height="84">
      <div><h3>Box Rally</h3>{each(lambda l: f'<p>{HOME["br_short"][l]}</p><span class="tag">{HOME["br_tag"][l]}</span>')}</div></a>
    <a class="app" href="spark-town/"><img src="spark-town/img/icon.webp" alt="" width="84" height="84">
      <div><h3>Spark Town</h3>{each(lambda l: f'<p>{HOME["st_short"][l]}</p><span class="tag{"" if ST_PLAY_LIVE else " soon"}">{HOME["st_tag"][l]}</span>')}</div></a>
  </div>
  <div class="contact-box">{each(lambda l: f'<h2>{HOME["more_h"][l]}</h2><p>{HOME["more"][l]}</p>')}<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></div>
</main>''', 'RRF-APPS: juegos y utilidades para Android.')

# Deepdoku
page('deepdoku', DD['title'], f'''
<main class="dd"><div class="wrap">
  <div class="dd-head"><img src="img/icon.webp" alt="" width="88" height="88"><div><h1>Deepdoku</h1><p>{span(DD["tag"])}</p></div></div>
  {each(lambda l: f'<img class="feature" src="img/feature-{l}.webp" alt="{DD["alt_feature"][l]}" width="1024" height="500"><div class="cta">{play_button(l)}<a href="../privacy/">{UI["privacy"][l]}</a></div>')}
  <div class="dd-body">
    {each(lambda l: f'<p>{DD["lead"][l]}</p><h2>{DD["rules_h"][l]}</h2><ul class="rules">' + ''.join(f'<li><span class="n">{i + 1}</span><span>{r}</span></li>' for i, r in enumerate(DD["rules"][l])) + '</ul>')}
    {each(lambda l: f'<h2>{DD["more_h"][l]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in DD["more"][l]) + '</ul>')}
  </div>
  {each(lambda l: '<div class="shots">' + ''.join(f'<img src="img/{l}-{n}.webp" alt="{DD["alt_shot"][l]}" width="540" height="960" loading="lazy">' for n in ("1_portada", "2_inmersion", "3_partida", "4_victoria", "5_niveles")) + '</div>')}
</div></main>''', 'Deepdoku: puzzle de lógica de parejas de animales de las profundidades para Android.', dark=True)

# Culture Quizzes (mismo diseño que la página de Deepdoku, con el azul de la app)
page('culture-quizzes', CQ['title'], f'''
<main class="dd cq"><div class="wrap">
  <div class="dd-head"><img src="img/icon.webp" alt="" width="88" height="88">{each(lambda l: f'<div><h1>{CQ["name"][l]}</h1><p>{CQ["tag"][l]}</p></div>')}</div>
  {each(lambda l: f'<img class="feature" src="img/feature-{l}.webp" alt="{CQ["alt_feature"][l]}" width="1024" height="500"><div class="cta">{play_button(l, CQ_PLAY_URL, CQ_PLAY_LIVE)}<a href="../privacy/">{UI["privacy"][l]}</a></div>')}
  <div class="dd-body">
    {each(lambda l: f'<p>{CQ["lead"][l]}</p><h2>{CQ["rules_h"][l]}</h2><ul class="rules">' + ''.join(f'<li><span class="n">{i + 1}</span><span>{r}</span></li>' for i, r in enumerate(CQ["rules"][l])) + '</ul>')}
    {each(lambda l: f'<h2>{CQ["more_h"][l]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in CQ["more"][l]) + '</ul>')}
  </div>
  {each(lambda l: '<div class="shots">' + ''.join(f'<img src="img/{l}-{n}.webp" alt="{CQ["alt_shot"][l]}" width="540" height="960" loading="lazy">' for n in ("1_categories", "2_question", "3_right_answer", "4_result", "5_time_trial", "6_achievements")) + '</div>')}
</div></main>''', 'Culture Quizzes: juego de preguntas de cultura general para Android.', dark=True)

# Box Rally (mismo diseño que las otras páginas, con el asfalto y el rojo de la camioneta; capturas horizontales)
page('box-rally', BR['title'], f'''
<main class="dd br"><div class="wrap">
  <div class="dd-head"><img src="img/icon.webp" alt="" width="88" height="88"><div><h1>Box Rally</h1><p>{span(BR["tag"])}</p></div></div>
  {each(lambda l: f'<img class="feature" src="img/feature-{l}.webp" alt="{BR["alt_feature"][l]}" width="1024" height="500"><div class="cta">{play_button(l, BR_PLAY_URL, BR_PLAY_LIVE)}<a href="../privacy/">{UI["privacy"][l]}</a></div>')}
  <div class="dd-body">
    {each(lambda l: f'<p>{BR["lead"][l]}</p><h2>{BR["jobs_h"][l]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in BR["jobs"][l]) + '</ul>')}
    {each(lambda l: f'<h2>{BR["more_h"][l]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in BR["more"][l]) + '</ul>')}
  </div>
  {each(lambda l: '<div class="shots wide">' + ''.join(f'<img src="img/{l}-{n}.webp" alt="{BR["alt_shot"][l]}" width="960" height="540" loading="lazy">' for n in ("1_menu", "2_tablon", "3_reparto", "4_carrera", "5_persecucion", "6_circuito", "7_historia", "8_taller")) + '</div>')}
</div></main>''', 'Box Rally: juego de repartos y carreras en coche por la ciudad para Android.', dark=True)

# Spark Town (mismo diseño que Deepdoku, con los colores del pueblo de noche)
page('spark-town', ST['title'], f'''
<main class="dd st"><div class="wrap">
  <div class="dd-head"><img src="img/icon.webp" alt="" width="88" height="88"><div><h1>Spark Town</h1><p>{span(ST["tag"])}</p></div></div>
  {each(lambda l: f'<img class="feature" src="img/feature-{l}.webp" alt="{ST["alt_feature"][l]}" width="1024" height="500"><div class="cta">{play_button(l, ST_PLAY_URL, ST_PLAY_LIVE)}<a href="../privacy/">{UI["privacy"][l]}</a></div>')}
  <div class="dd-body">
    {each(lambda l: f'<p>{ST["lead"][l]}</p><h2>{ST["rules_h"][l]}</h2><ul class="rules">' + ''.join(f'<li><span class="n">{i + 1}</span><span>{r}</span></li>' for i, r in enumerate(ST["rules"][l])) + '</ul>')}
    {each(lambda l: f'<h2>{ST["more_h"][l]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in ST["more"][l]) + '</ul>')}
  </div>
  {each(lambda l: '<div class="shots">' + ''.join(f'<img src="img/{l}-{n}.webp" alt="{ST["alt_shot"][l]}" width="540" height="960" loading="lazy">' for n in ("1_portada", "2_mapa", "3_tutorial", "4_mercado", "5_victoria")) + '</div>')}
</div></main>''', 'Spark Town: puzzle de cables para encender las farolas de un pueblo, para Android.', dark=True)

# política de privacidad
def policy(l):
    p = POLICY[l]
    secs = ''.join(f'<h2>{i + 1}. {h}</h2>{b}' for i, (h, b) in enumerate(p['sections']))
    return f'<h1>{p["title"]}</h1><p class="meta">{p["meta"]}</p><div class="box"><p>{p["intro"]}</p></div>{secs}'

page('privacy', {l: POLICY[l]['title'] for l in LANGS}, f'<main class="wrap narrow legal">{each(policy)}</main>',
     f'Política de privacidad de las apps de {DEV}.')
