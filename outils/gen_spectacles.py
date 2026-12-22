"""Génère les pages spectacles du site Sarah Prod à partir des données ci-dessous.
Usage, depuis la racine du dépôt : python3 outils/gen_spectacles.py
"""
import sys, html, os

SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(s, quote=True)
AC = '<span class="a-completer">À compléter</span>'

TOUS = [  # slug, titre court, catégorie, couleurs de secours
    ("grease", "Grease Is The Word", "Comédie musicale", "#7A1F1F", "#D94F2B"),
    ("flashdance", "Flashdance The Musical", "Comédie musicale", "#5B1B5E", "#E0457B"),
    ("dirty-dancing", "Dirty Dancing Tribute Concert", "Concert hommage", "#1E3A5F", "#C98A3C"),
    ("sardou", "Générations Connemara - Tribute Michel Sardou", "Concert hommage", "#1F4034", "#8FBF6A"),
    ("mamma-mia", "Mama Mia ! Célébration ABBA", "Concert hommage", "#2B2170", "#F2C14E"),
    ("gitans", "Gitan(s) Le Musical", "Comédie musicale", "#6B2414", "#E0A030"),
    ("jungle-book", "Le Livre de la Jungle le Musical", "Spectacle familial", "#1F4034", "#8FBF6A"),
    ("cendrillon", "Cendrillon Le Musical", "Spectacle familial", "#4B2A6B", "#C9A2E0"),
    ("aladin", "Aladin Le Musical", "Spectacle familial", "#1B3A6B", "#E8B23A"),
    ("petite-sirene", "La Petite Sirène le Musical", "Spectacle familial", "#0E3A52", "#45C4C0"),
    ("pinocchio", "Pinocchio Le Voyage Musical", "Spectacle familial", "#6B3410", "#E0A030"),
]

MOIS = {"01": "janv", "02": "fév", "03": "mars", "04": "avr", "05": "mai", "06": "juin",
        "07": "juil", "08": "août", "09": "sept", "10": "oct", "11": "nov", "12": "déc"}
MOIS_LONG = {"01": "Janvier", "02": "Février", "03": "Mars", "04": "Avril", "05": "Mai", "06": "Juin",
             "07": "Juillet", "08": "Août", "09": "Septembre", "10": "Octobre", "11": "Novembre", "12": "Décembre"}

SPECTACLES = {
 "grease": dict(
    titre="Grease Is The Word", t1="Grease", t2="Is The Word", cat="Comédie musicale",
    seo_title="Grease Is The Word : le spectacle Grease en tournée | Sarah Prod",
    seo_desc="Grease Is The Word, la comédie musicale rock'n'roll des années 50 avec les chansons culte du film. Dates de la tournée en France, billets en ligne.",
    accroche="Replongez dans l'univers électrisant des années 50 ! Rock'n'roll, romance et rébellion se mêlent dans ce spectacle culte qui fait vibrer toutes les générations.",
    infos=[("11", "dates"), ("2027", "tournée"), ("1", "pays : France")],
    texte=["Replongez dans l'univers électrisant des années 50 !",
           "Rock'n'roll, romance et rébellion se mêlent dans ce spectacle culte qui fait vibrer toutes les générations.",
           "Des chorégraphies endiablées, des tubes inoubliables et une énergie contagieuse."],
    fiche=[("Genre", "Comédie musicale"), ("Tournée", "Mars à novembre 2027"), ("Pays", "France"),
           ("Durée", AC), ("Distribution", AC), ("Tarifs", AC)],
    dates=[('26/03/27', 'Guilherand-Granges', '', 'France'),
           ('09/04/27', 'Fourmies', '', 'France'),
           ('10/04/27', 'Fourmies', '', 'France'),
           ('23/04/27', 'Vias', '', 'France'),
           ('21/05/27', 'Saint-Vulbas', '', 'France'),
           ('31/10/27', 'Barbières', '', 'France'),
           ('06/11/27', 'Hem', '', 'France'),
           ('07/11/27', 'Péronne', 'Espace Mac Orlan', 'France'),
           ('13/11/27', 'Valenciennes', 'Cité des Congrès Watteau', 'France'),
           ('14/11/27', 'Évry', "L'Agora", 'France'),
           ('21/11/27', 'Hyères', '', 'France')],
    fond="fond.jpg", fond_pos="center 55%",
    video="/videos/grease-teaser.mp4", poster="photo-10.jpg",
    grandes=[(10, "Danny et Sandy au bal"), (8, "Portée devant le décor de Rydell School"), (13, "La troupe au salut"),
             (11, "Sandy en cuir noir"), (12, "Les T-Birds"), (14, "La troupe en coulisses"), (9, "Les T-Birds au garage")],
    vignettes=list(range(1, 8)),
    credit="Certaines photos : crédit Bureau France pour La République des Pyrénées.",
    final_titre="Grease passe près de chez vous",
    final_texte="Onze soirs en France, de mars à novembre 2027.",
 ),
 "flashdance": dict(
    titre="Flashdance The Musical", t1="Flashdance", t2="The Musical", cat="Comédie musicale",
    seo_title="Flashdance The Musical 2027 : spectacle, dates et billets",
    mise_en_scene="Philippe Hersen",
    cast=[["Alex", "Carla Dona", "flashdance-carla-dona-alex.webp", "Passionnée de danse depuis son plus jeune âge, Carla se forme auprès de Jamel Nabili à Antibes et remporte à 12 ans le concours Shake It Up Dance Talents. Elle présente ensuite l'émission Kids20 sur Teletoon+ et décroche l'un de ses premiers rôles dans une série Disney Channel. À 18 ans, elle intègre les Cours Florent et débute dans le spectacle musical avec Ghost au Théâtre Mogador en 2019. Elle enchaîne avec Chantons sous la pluie, Les Producteurs mis en scène par Alexis Michalik, Mamma Mia! dans le rôle de Sophie, puis Flashdance dans celui d'Alexandra Owens, en tournée dans toute la France. En parallèle, elle participe à la Star Academy en 2022 et développe son projet d'artiste pop. Après plusieurs singles, elle sort son premier EP, À cœur ouvert, en 2024, et assure les premières parties de Christophe Maé en 2023 et de Louane au Zénith de Paris en décembre 2025. Elle rejoint aussi la troupe de La Légende de Monte-Cristo, dans le rôle d'Eugénie Danglars, au Dôme de Paris."], ["Nick Hurley", "Mickaël Alkemia", "flashdance-mickael-alkemia-nick-hurley.webp", "Comédien et chanteur ténor, Mickaël Alkemia se forme au chant lyrique et fait ses débuts sur les scènes rock. En 2015, il est choisi pour incarner Enjolras dans Les Misérables en concert, un rôle qu'il porte en France, en Belgique, en Chine, en Corée du Sud et à Taïwan. Il poursuit sa formation avec la technique chanteur moderne, la comédie musicale à l'AICOM et le jeu au Paris Meisner Studio. En 2024, il rejoint Les Misérables mis en scène par Ladislas Chollat au Théâtre du Châtelet, Molière du spectacle musical 2025, dans l'ensemble et comme doublure d'Enjolras et de Feuilly. Il reprend ensuite le rôle d'Enjolras en tournée nationale en 2026, avant de retrouver la troupe du Châtelet pour la reprise 2026-2027. En 2025, il chante au Royal Albert Hall pour la Royal Variety Performance et part en tournée européenne comme ténor du ciné-concert Attack on Titan, Beyond the Walls World Tour. On l'a vu aussi dans Merlin, la légende musicale aux Folies Bergère et dans Quand la guerre sera finie à l'Opéra de Reims. À l'écran, il incarne Eliot Ness pour France 2 et Lorenzo Ghiberti pour Canal+."], ["Harry", "Thierry Sauzé", "flashdance-thierry-sauze-harry.webp", "Thierry Sauzé a joué dans de nombreuses pièces de théâtre, notamment Le Petit Coiffeur de Jean-Philippe Daguerre. À la télévision, on l'a vu dans des téléfilms et des séries comme Clem, Capitaine Marleau ou Master Crimes. Au cinéma, il était dernièrement à l'affiche des Misérables réalisé par Fred Cavayé. Il s'est ensuite orienté vers le spectacle musical. On l'a vu récemment dans Dirty Dancing, dans le rôle de Monsieur Schumacher, joué pendant deux mois au Dôme de Paris."], ["Hannah", "Laure Balon", "flashdance-laure-balon-hannah.webp", "Chanteuse, danseuse et comédienne, Laure Balon s'est formée entre la France, l'Allemagne et les États-Unis, en danse, en chant, en théâtre et en comédie musicale. À l'étranger, elle a joué Cassie dans A Chorus Line, Anita dans West Side Story et Liliane La Fleur dans Nine, et s'est produite dans On the Town, Sunset Boulevard et Sweet Charity en Autriche et en Allemagne. En France, on l'a vue dans Cats, à Paris et en tournée européenne, dans No No Nanette, Barnum et Piaf je t'aime. Elle a joué Madame Thénardier dans Les Misérables, Claire dans On the Town et s'est produite dans Belles Belles Belles à l'Olympia. Elle a aussi joué dans Oliver Twist de Ned Grujic, dans Hairspray aux Folies Bergère et, au théâtre, dans Court sucré et long sans sucre à la Comédie Bastille et dans La Maison de Bernarda Alba. Elle a été coach d'expression scénique à la Star Academy et est aussi coach vocale. Elle parle couramment anglais et allemand."], ["Louise · Miss Wilde", "Daisy D'Alba", "flashdance-daisy-d-alba-louise.webp", "C'est pendant ses études de photographie que Daisy écrit ses premières chansons, avant d'entrer en formation de comédie musicale à l'Aicom en 2013, puis à l'École d'art dramatique Périmony. Elle joue au Festival Off d'Avignon 2016 et 2017 dans Famille je vous aime !, puis au Théâtre Le Splendid dans le spectacle jeune public SOS Père Noël. En 2017, elle part en tournée avec Amour et Piano (Feydeau) et La Fiole (Maurey), et en 2018 elle joue la Volière dans Le Bossu de Notre Dame, à l'église Saint-Merri et en tournée. En 2023, elle interprète Miss Lynch dans Grease pour une tournée des Casinos Barrière. Elle coécrit, met en scène et interprète Tu voulais un coup de foudre ?, joué à guichets fermés au Festival d'Avignon en 2022 et 2023 puis au Théâtre du Marais, et récompensé du prix du meilleur spectacle d'humour aux Cyranos 2025. En 2024, elle fait une première tournée des Zéniths avec Flashdance, en double distribution sur Miss Wilde et Louise, puis tient le premier rôle de Miss Bacci dans Swing High. Professeure de théâtre à l'Aicom depuis 2021 et choriste de concert, elle a aussi créé Lune & L'Autre Production."], ["Frank", "Jimmy Bourcereau", "flashdance-jimmy-bourcereau-frank.webp", "Artiste polyvalent, danseur, chanteur et comédien, Jimmy Bourcereau s'est forgé une solide expérience sur scène comme à l'écran. Il débute comme breakdancer, avec un titre de champion de France et une 3e place mondiale. Il danse ensuite pour Anggun à l'Eurovision à Bakou, puis sort ses propres compositions en clips et assure l'une des premières parties de Hoshi en 2022. À la télévision, il joue Sidi dans Les Mystères de l'amour. En 2026, il incarne le gardien dans Le Donjon des secrets sur France 3 et un patron de bar dans Haute Saison 2. Sur scène, il tient le rôle principal de Bradley dans Priscilla, folle du désert au Casino de Paris. Il a déjà joué Frank dans la tournée française de Flashdance, des Zéniths aux Arènes, au Casino de Paris et au Théâtre Bobino."], ["Jimmy", "Joshua Nyamey", "flashdance-joshua-nyamey-jimmy.webp", "Bercé par la musique depuis sa plus tendre enfance, Joshua vit pour sa passion. À 8 ans, il découvre la batterie et fait ses premiers pas sur scène grâce au hip-hop. Il intègre ensuite le conservatoire, où il pratique la basse électrique pendant plus de huit ans. Le bac tout juste en poche, il passe l'audition du Cours Florent Comédie musicale, qu'il intègre en septembre 2020. Pendant sa formation, il présente un extrait de la version française d'Hamilton sur le plateau de l'émission 42e rue fait son show sur France Musique. Diplômé en 2023, il rejoint la comédie musicale Kalla, le mythe de l'océan Indien, dans le rôle de Mahafaty. Il incarne aussi Eugène dans le spectacle Grease Is The Word."], ["Kiki", "Alyssa Pottier", "flashdance-alyssa-pottier-kiki.webp", "Alyssa débute la danse classique à 11 ans au Conservatoire de Versailles, en sport-études. Admise à l'institut de formation professionnelle Rick Odums à Paris, elle y découvre la danse jazz et obtient son examen d'aptitude technique. En 2014, elle intègre la compagnie Armstrong Jazz Ballet de Géraldine Armstrong et suit en parallèle une formation élite à l'AICOM. Elle découvre le gospel avec Tinah Devret, qui dirige la chorale Excholive, chante comme choriste aux concerts de Fadaa Freddy, puis rejoint en 2017 le chœur Gospel pour 100 voix pour une tournée européenne. Elle part ensuite en tournée en France et au Canada avec un spectacle jeune public Nickelodeon. De retour à Paris, elle participe à La France a un incroyable talent avec la RB Dance Company, puis intègre Ghost, le musical, au Théâtre Mogador en 2019. À Disneyland Paris, elle chante dans la première saison de La Fabrique des Rêves de Disney Junior, puis joue Nala dans Le Roi Lion et les Rythmes de la Terre pendant deux saisons. Au festival Bruxellons!, elle incarne Rosalia dans West Side Story."], ["Kiki", "Clémentine Amedo-Konate", "flashdance-clementine-amedo-konate-kiki.webp", "Passionnée de scène depuis son plus jeune âge, Clémentine se forme dès 15 ans à l'école Choreia, où elle apprend les bases de la danse et de la comédie musicale. Après son bac, elle intègre la 6e promotion de la classe libre Comédie musicale du Cours Florent, qui l'amène sur la scène du Théâtre Mogador. C'est pendant cette année qu'elle rejoint la troupe de Flashdance comme doublure des rôles de Kiki et de Tess sur la tournée 2024. Ce contrat lui donne le goût de l'évasion : elle enchaîne les saisons à la montagne et à la mer comme chanteuse, danseuse et MC, notamment à La Folie Douce et à l'Opéra Saint-Tropez. Fin 2026, elle signe avec Royal Caribbean et se produit comme chanteuse soliste sur le plus grand bateau de croisière du monde. Elle retrouve aujourd'hui le cast de Flashdance pour incarner à nouveau Kiki, le rôle qui l'a fait débuter trois ans plus tôt."], ["Tess", "Julie Clergerie", "flashdance-julie-clergerie-tess.webp", "Après l'obtention de son baccalauréat, Julie Clergerie se forme à la comédie musicale, au cinéma et au théâtre classique. Elle étudie au T. Schreiber Studio à New York, au cours Cochet-Delavène à Paris, à l'American Musical and Dramatic Academy et à Steps on Broadway, à New York. Ces formations lui permettent de se consacrer pleinement à sa passion pour la scène. Elle fait ses débuts dans Dogfight avec la compagnie LYMPA, dirigée par Ylan Assefy-Waterdrinker, où elle incarne Marcy. Elle se produit régulièrement comme chanteuse dans un groupe de blues et de rock entre Paris et Marseille. Elle fait aussi ses premiers pas au cinéma dans le segment « Heartbeat » du film d'horreur V/H/S/Mixtape (2026), où elle tient le rôle principal de Maya. Elle intègre aujourd'hui la tournée de Flashdance dans le rôle de Tess."], ["Gloria", "Mathilde Friboulet", "flashdance-mathilde-friboulet-gloria.webp", "Mathilde arrive à Paris en 2015 pour intégrer l'AICOM, dont elle sort diplômée trois ans plus tard. Elle joue d'abord dans plusieurs spectacles jeune public. En 2021, elle rejoint le Puy du Fou pour deux saisons, comme chanteuse et comédienne. En 2023, elle intègre le spectacle Frozen: A Musical Invitation à Disneyland Paris, ainsi que la comédie musicale Grease. En 2024, elle tient déjà le rôle de Gloria dans la tournée des Zéniths de Flashdance, et joue à Paris dans La Belle et la Bête au Grand Hôtel des Rêves. Cette année, elle retrouve Disneyland Paris pour une nouvelle saison, et Grease, cette fois dans le rôle de Sandy."], ["Gloria", "Constance Lawuy", "flashdance-constance-lawuy-gloria.webp", "Constance commence la musique et la flûte traversière à l'âge de six ans. Après avoir obtenu sa licence, elle intègre à Paris une formation d'artiste pluridisciplinaire à l'AICOM, dont elle sort major de sa promotion. Elle interprète le rôle de Maureen dans Rent. Elle foule des scènes mythiques comme le Théâtre du Châtelet pour le Grand opening du Châtelet Musical Club, le Casino de Paris pour les Trophées de la Comédie Musicale, ou La Défense Arena pour le concert événement des cent ans de Disney. Plus récemment, elle découvre la scène du Théâtre Libre en rejoignant la troupe de Gitans le Musical, dans le rôle de Jenny. Depuis septembre 2024, elle chante avec le Chœur à l'Horizon, sous la direction de Nima Santonja. Elle intègre aussi la troupe des Brosters, une troupe engagée avec qui elle joue le spectacle Encrées au festival d'Avignon 2025."], ["Andy · danseur", "Mickaël Palmieri", "flashdance-mickael-palmieri-andy.webp", "Danseur, comédien et chorégraphe, Mickaël Palmieri se passionne depuis son plus jeune âge pour la scène et le spectacle vivant. Formé à la danse classique, contemporaine, jazz et hip-hop, notamment au sein du Groupe Grenade de Josette Baïz, il construit un parcours nourri par la diversité des disciplines. Il participe à de nombreuses productions, parmi lesquelles Roméo & Juliette, Oliver Twist, Cubanista, Gitans Le Musical, Starmusical, Grease Generation, le retour et Le Sel et le Miel aux Folies Bergère. Il danse aussi pour La Grande Tournée d'Adieux de Sylvie Vartan, à l'America's Cup aux Bermudes et à La Folie Douce. À l'écran, il tourne dans des clips de La Zarra, M. Pokora ou Christophe Willem, et pour la publicité Givenchy. Il participe au film Emilia Pérez aux côtés de Zoe Saldaña et Selena Gomez, à Celebrity Duets sur MTV, à la Cérémonie des César et aux Flammes sur Canal+, ainsi qu'à plusieurs productions pour Disneyland Paris. Il est aujourd'hui chorégraphe de la tournée Tendances 80/90 et assistant directeur artistique du cabaret immersif Zouzou Pigalle. Dans Flashdance, il joue Andy et danse dans l'ensemble, réunissant ses deux univers, la comédie et la danse."], ["Joe · danseur", "Zoltan Zmarzlik", "flashdance-zoltan-zmarzlik-joe.webp", "Zoltan Zmarzlik est chorégraphe, danseur, chanteur et acrobate. Il se forme à la danse classique, au modern'jazz, aux claquettes, à la danse de caractère, aux portés, à l'acrobatie, au chant et à la comédie. Il découvre la comédie musicale en 2005 et joue dans Aladin, Grease, Cendrillon ou encore Scooby-Doo. Il participe à La Veuve joyeuse à l'Opéra national de Paris comme danseur et acrobate, et à South Pacific à l'Opéra de Toulon. En parallèle, il assiste, crée et met en scène plusieurs spectacles. Il est assistant chorégraphe de Laurence Fanon pour La Veuve joyeuse à l'Opéra de Saint-Étienne, et de Johan Nus pour South Pacific à l'Opéra de Toulon. Il a aussi participé à Un violon sur le toit à l'Opéra national du Rhin en 2019."], ["Danseur", "Mehdi Mamine", "flashdance-mehdi-mamine-danseur.webp", "Danseur venu du sud de la France, Mehdi Mamine se passionne pour la danse dès l'âge de 5 ans. Influencé surtout par Michael Jackson, il s'intéresse aussi au modern jazz, au street jazz et au new style, et se forme au conservatoire d'Avignon et dans différentes écoles. Il s'installe à Paris en 2010 et enchaîne les spectacles, dont Le Foresti Party aux côtés de Florence Foresti, et de nombreux plateaux télé avec Shy'm, Keen'V ou Alizée. Dès 2014, la danse en talons devient l'une de ses disciplines principales : il est finaliste de Britain's Got Talent aux côtés du chorégraphe Yanis Marshall et du danseur Arnaud Boursain. Il danse ensuite deux ans en talons dans la comédie musicale Priscilla, folle du désert au Casino de Paris. Il participe à la tournée Stars 80 et au jeu vidéo Just Dance d'Ubisoft, puis rejoint la revue du Paradis Latin de Kamel Ouali et le Nu-Cabaret de Yanis Marshall. En 2026, il joue dans le show immersif Effrontés de Willy Laury et Scott Schneider, tout en enchaînant les plateaux télé chorégraphiés par Kamel Ouali. Après 16 ans de carrière, il reste toujours aussi passionné."], ["Danseuse", "Pauline Parize", "flashdance-pauline-parize-danseuse.webp", "Pauline est animée par l'artistique depuis l'âge de 10 ans, entre chant, saxophone, théâtre et danse. Elle suit des études en horaires aménagés danse et se forme au Conservatoire de Paris, où elle obtient son diplôme d'études chorégraphiques en jazz. Elle commence sa carrière sur scène en 2016 avec A+Prod, une collaboration fidèle qui se poursuit aujourd'hui à travers des cabarets, des spectacles musicaux et des événements privés. Elle danse pour la cérémonie d'ouverture des Jeux olympiques et paralympiques de Paris 2024 et dans Gitans le Musical. Elle rejoint ensuite Disneyland Paris dans le spectacle Mickey et le Magicien. Depuis 2019, elle fait partie de la compagnie Yes Brazil, avec laquelle elle pratique la samba brésilienne et se produit à l'international. Curieuse de tout, elle perfectionne aujourd'hui son jeu de comédienne chez Pygmalion."], ["Danseuse", "Margot Naït Aïssa", "flashdance-margot-nait-aissa-danseuse.webp", "Passionnée de danse depuis son plus jeune âge, Margot se forme à l'Institut Choreia Art Studio à Paris, où elle obtient son diplôme de professeure de danse. Elle débute sa carrière dans l'événementiel et le divertissement, entre cabarets, spectacles et productions artistiques. Elle rejoint Disneyland Paris en 2017 comme danseuse et y occupe depuis 2022 les fonctions de Dance Captain et de Capitaine Claquettes, notamment sur le spectacle Mickey et le Magicien. En parallèle, elle participe à plusieurs tournées nationales et internationales aux côtés de Chantal Goya. Elle collabore aussi avec la Maîtrise des Hauts-de-Seine comme assistante chorégraphe, notamment sur Casse-Noisette avec le Ballet national de Chine. En 2025, elle rejoint la troupe de Gitans, la comédie musicale, comme danseuse et Dance Captain. Elle poursuit aujourd'hui son parcours avec Flashdance."], ["Danseuse", "Lara Bonnel", "flashdance-lara-bonnel-danseuse.webp", "Lara étudie la danse classique et contemporaine au Pôle national supérieur de danse Rosella Hightower, à Cannes. À 20 ans, elle est engagée au Landestheater de Linz, en Autriche, où elle reste huit ans sous la direction de Mei-Hong Lin, entre répertoire contemporain et danse-théâtre, en Autriche et en tournée en Asie. De retour en France, elle obtient son diplôme d'État de professeure de danse classique. Désormais free-lance, elle danse au Theater an der Wien de Vienne et à l'Opéra de Graz comme artiste invitée par Beate Vollack. Elle participe au projet Chiroptera de Damien Jalet et JR à l'Opéra de Paris, et danse à La Fenice de Venise et à l'Opéra Bastille. On l'a vue aussi dans Gitans au Théâtre Libre et dans le spectacle musical La Dame de Pierre. Elle enseigne en parallèle aux stages du PNSD Rosella Hightower et dans des conservatoires de la région parisienne, et danse dans La Calisto au Staatsoper de Berlin avant la tournée Flashdance."]],
    seo_desc="La comédie musicale Flashdance fête les 40 ans du film : 16 artistes, 32 dates de janvier à avril 2027, de la Salle Pleyel à Lyon, Marseille et Bordeaux. Billets à 49 €.",
    accroche="Célébrant son 40e anniversaire, le phénomène du film à succès Flashdance revient sur scène au Casino de Paris puis en tournée dans toutes les villes de France !",
    infos=[("32", "représentations"), ("JANVIER - AVRIL", "2027"), ("16", "artistes sur scène")],
    prix="49",
    texte=["Une comédie musicale avec une bande son qui comprend les plus grands hits dance des années 80.",
           "Le spectacle Flashdance raconte l'histoire inoubliable d'Alex, ouvrière dans une aciérie de Pittsburgh le jour, et danseuse dans un bar la nuit, rêvant de devenir un jour une star de la danse.",
           "Quand une romance avec son patron à l'usine, menace de compliquer ses ambitions, Alex apprend la signification de l'amour et se sert de son talent afin de réaliser son rêve.",
           "Retrouvez sur scène 16 artistes qui vous feront danser sur les plus grands titres tels que « What a Feeling », « Maniac », « Gloria », « Manhunt », « I Love Rock & Roll », « Cameleon Girls »..."],
    fiche=[("Genre", "Comédie musicale"), ("Tournée", "Janvier à avril 2027"), ("Pays", "France"),
           ("Sur scène", "16 artistes"), ("Durée", AC), ("Tarifs", "49 € (hors frais de location)")],
    dates=[('29/01/27', 'Évry', "L'Agora", ''),
           ('30/01/27', 'Châteauneuf-sur-Isère', 'OLAC', ''),
           ('31/01/27', 'Clermont-Ferrand', 'Zénith', ''),
           ('05/02/27', 'Toulon', 'Zénith', ''),
           ('06/02/27', 'Montpellier', 'Zénith', ''),
           ('07/02/27', 'Toulouse', 'Casino · 14h30', ''),
           ('07/02/27', 'Toulouse', 'Casino · 18h00', ''),
           ('12/02/27', 'Montélimar', 'Palais des Congrès', ''),
           ('13/02/27', 'Mâcon', 'Le Spot', ''),
           ('14/02/27', 'Bordeaux', 'Arkéa Arena', ''),
           ('20/02/27', 'Saint-Omer', 'Scénéo', ''),
           ('21/02/27', 'Compiègne', 'Le Tigre', ''),
           ('26/02/27', 'Rennes', 'Le Liberté', ''),
           ('28/02/27', 'Nantes', 'Zénith', ''),
           ('06/03/27', 'Orléans', 'Zénith', ''),
           ('07/03/27', 'Paris', 'Salle Pleyel · 14h00', ''),
           ('07/03/27', 'Paris', 'Salle Pleyel', ''),
           ('18/03/27', 'Strasbourg', 'Zénith', ''),
           ('19/03/27', 'Dunkerque', 'Kursaal', ''),
           ('20/03/27', 'Amnéville', 'Galaxie', ''),
           ('27/03/27', 'Enghien-les-Bains', 'Casino', ''),
           ('28/03/27', 'Le Touquet', 'Casino', ''),
           ('01/04/27', 'Brest', 'Zénith', ''),
           ('02/04/27', 'Mouilleron-le-Captif', 'Vendéespace', ''),
           ('03/04/27', 'Niort', "L'Acclameur", ''),
           ('04/04/27', 'Caen', 'Zénith', ''),
           ('10/04/27', 'Nice', 'Nikaïa', ''),
           ('11/04/27', 'Marseille', 'Le Dôme', ''),
           ('16/04/27', 'Lyon', 'Amphithéâtre', ''),
           ('17/04/27', 'Saint-Étienne', 'Zénith', ''),
           ('18/04/27', 'Annecy', 'Arcadium', ''),
           ('25/04/27', 'Biarritz', 'Gare du Midi', '')],
    fond="photo-02.jpg", fond_pos="38% 50%",
    video="/videos/flashdance-teaser.mp4", poster="photo-01.jpg",
    grandes=[(1, "La troupe en bleus de travail à l'aciérie"), (2, "Alex sous la pluie, sur sa chaise"), (4, "L'audition devant le jury"),
             (6, "Alex chante"), (5, "Le grand saut de l'audition"), (3, "Tableau dans la fumée rose"), (7, "Chorégraphie autour du lit")],
    vignettes=[],
    credit="Photos de scène prises au Zénith de Toulon, signées par le photographe.",
    final_titre="Flashdance passe près de chez vous",
    final_texte="32 représentations de janvier à avril 2027, d'Évry à Biarritz.",
 ),
 "dirty-dancing": dict(
    titre="Dirty Dancing Tribute Concert", t1="Dirty Dancing", t2="Tribute Concert", cat="Concert hommage",
    seo_title="Spectacle Dirty Dancing 2027 : Tribute Concert, dates et billets",
    seo_desc="Dirty Dancing Tribute Concert : les chansons culte du film en live avec band, choristes et danseurs. 10 dates de janvier à avril 2027, de Melun à Lille. Durée 1h30, billets sur la billetterie officielle de chaque date.",
    accroche="Basé sur les musiques du film Dirty Dancing sorti il y a plus de 38 ans, la tournée 26/27 passera par plus de 30 villes, dans toute la France ainsi qu'en Suisse et en Belgique.",
    infos=[("10", "dates annoncées"), ("JANVIER - AVRIL", "2027"), ("LIVE", "band, choristes et danseurs")],
    texte=["L'intrigue se déroule à l'été 1963. Baby Houseman (Jennifer Grey) et sa famille passent des vacances au Kellerman's, une magnifique station balnéaire des Catskills.",
           "Intriguée par le professeur de danse de l'équipe, Johnny Castle (Patrick Swayze), et par le mode de vie très différent des autres, Baby apprend à danser tout en s'amusant et en tombant amoureuse. Un été qu'elle n'oubliera jamais !",
           "À sa sortie en 1987, le film fut un véritable phénomène au box-office international et a donné naissance à une bande originale de deux albums platine et à de nombreux singles, dont \"(I've Had) The Time of My Life\".",
           "Magnifique expérience que celle du Dirty Dancing Le Tribute Concert avec la Song List des chansons culte qui ont marqué plusieurs générations. Le spectacle accompagnera un band de chanteurs, choristes et danseurs interprétant en live la plupart des titres ayant fait le succès du film.",
           "Pendant le spectacle plusieurs passages permettront une interaction avec le public ou celui-ci sera invité à chanter et danser avec la troupe. Un véritable show sur scène et en salle.",
           "Dirty Dancing Le Tribute Concert, une soirée exceptionnelle à ne pas rater. Un classique pour toutes les générations."],
    fiche=[("Genre", "Concert hommage"), ("Tournée", "Janvier à avril 2027"), ("Pays", "France"),
           ("Sur scène", "Band, chanteurs, choristes et danseurs en live"), ("Durée", "1h30"), ("Tarifs", "Selon la date et la catégorie, hors frais : le prix de chaque date est indiqué dans la liste")],
    dates=[('30/01/27', 'Melun', "L'Escale", ''),
           ('06/02/27', 'Sanary-sur-Mer', 'Galli', ''),
           ('20/03/27', 'Péronne', 'Espace Mac Orlan', ''),
           ('21/03/27', 'Compiègne', 'Le Tigre', ''),
           ('02/04/27', 'Bordeaux', 'Casino Barrière', ''),
           ('03/04/27', 'Saint-Grégoire', 'EMC2', ''),
           ('08/04/27', 'Châteauneuf-sur-Isère', 'O Lac', ''),
           ('16/04/27', 'Beauvais', 'Elispace', ''),
           ('17/04/27', 'Arras', "Casino, La Grand'Scène", ''),
           ('18/04/27', 'Lille', 'Théâtre Sébastopol', '')],
    fond="photo-02.jpg", fond_pos="50% 35%",
    video="/videos/dirty-dancing-teaser.mp4", poster="photo-01.jpg", video_vertical=True,
    grandes=[(1, "Le band et les chanteurs sur scène, sous les projecteurs"), (2, "Le visuel du spectacle")],
    vignettes=[],
    credit="®, ™ & © 2022 Lions Gate Entertainment Inc. All rights reserved.",
    final_titre="Dirty Dancing passe près de chez vous",
    final_texte="10 dates de janvier à avril 2027, de Melun à Lille.",
 ),
 "sardou": dict(
    titre="Générations Connemara", t1="Générations", t2="Connemara", cat="Concert hommage",
    seo_title="Générations Connemara : hommage à Sardou, tournée 2028",
    seo_desc="Générations Connemara, le concert hommage à Michel Sardou : 34 dates en France et en Suisse de janvier à avril 2028 (Lyon, Nice, Genève, Lille…). Billets dès 39 €.",
    accroche="Un hommage grandiose à l'un des plus grands artistes français.",
    infos=[("34", "représentations"), ("JANVIER - AVRIL", "2028")],
    prix="39",
    texte=["Un hommage grandiose à l'un des plus grands artistes français.",
           "Les chansons emblématiques de Michel Sardou reprises avec puissance et émotion dans un concert spectaculaire qui traverse les générations."],
    fiche=[("Genre", "Concert hommage à Michel Sardou"), ("Tournée", "Janvier à avril 2028"), ("Pays", "France, Suisse"),
           ("Durée", AC), ("Distribution", AC), ("Tarifs", "À partir de 39 € (hors frais de location)")],
    dates=[('13/01/28', 'Évry', "L'Agora · avant-première", ''),
           ('14/01/28', 'Saint-Quentin', 'Le Splendid', ''),
           ('15/01/28', 'Lille', 'Théâtre Sébastopol', ''),
           ('22/01/28', 'Troyes', 'Le Cube', ''),
           ('23/01/28', 'Amiens', 'Zénith', ''),
           ('29/01/28', 'Mouilleron-le-Captif', 'Vendéespace', ''),
           ('30/01/28', 'Niort', "L'Acclameur", ''),
           ('12/02/28', 'Tours', 'Le Vinci, Palais des Congrès', ''),
           ('13/02/28', 'Poitiers', 'Palais des Congrès du Futuroscope', ''),
           ('18/02/28', 'Rennes', 'Le Liberté', ''),
           ('19/02/28', 'Saint-Brieuc', "L'Hermione", ''),
           ('25/02/28', 'Orléans', 'Zénith', ''),
           ('04/03/28', 'Le Mans', 'Le Forum', ''),
           ('05/03/28', 'Le Havre', 'Le Carré des Docks', ''),
           ('10/03/28', 'Avignon', 'Confluences', ''),
           ('11/03/28', 'Châteauneuf-sur-Isère', 'O Lac', ''),
           ('17/03/28', 'Pau', 'Zénith', ''),
           ('18/03/28', 'Bordeaux', 'Théâtre Fémina', ''),
           ('24/03/28', 'Roanne', 'Le Scarabée', ''),
           ('25/03/28', 'Annecy', 'Arcadium', ''),
           ('26/03/28', 'Grenoble', 'Summum', ''),
           ('31/03/28', 'Montélimar', 'Palais des Congrès', ''),
           ('01/04/28', 'Lyon', 'Amphithéâtre', ''),
           ('02/04/28', 'Toulouse', 'Casino Barrière · séance 1', ''),
           ('02/04/28', 'Toulouse', 'Casino Barrière · séance 2', ''),
           ('07/04/28', 'Nice', 'Nikaïa', ''),
           ('08/04/28', 'Toulon', 'Zénith', ''),
           ('15/04/28', 'Genève', '', 'Suisse'),
           ('20/04/28', 'Nantes', 'Zénith', ''),
           ('21/04/28', 'Caen', 'Zénith', ''),
           ('22/04/28', 'Rouen', 'Zénith', ''),
           ('23/04/28', 'Beauvais', 'Elispace', ''),
           ('28/04/28', 'Perpignan', 'Auditorium Charles Trenet', ''),
           ('29/04/28', 'Biarritz', 'Gare du Midi', '')],
    fond="fond.jpg", fond_pos="30% 50%",
    video="/videos/sardou-teaser.mp4", poster="poster.jpg",
    grandes=[], vignettes=[], credit="",
    final_titre="Générations Connemara passe près de chez vous",
    final_texte="34 représentations de janvier à avril 2028, d'Évry à Biarritz, et Genève.",
 ),
 "jungle-book": dict(
    titre="Le Livre de la Jungle le Musical", t1="Le Livre de la Jungle", t2="le Musical", cat="Spectacle familial",
    seo_title="Le Livre de la Jungle le Musical, Apollo Théâtre Paris | Sarah Prod",
    seo_desc="Le Livre de la Jungle le Musical à l'Apollo Théâtre, Paris 11e : 18 séances à 14h pendant les vacances de Noël et en février, du 19 décembre 2026 au 21 février 2027. Un spectacle musical pour toute la famille.",
    accroche="L'aventure magique de Mowgli prend vie dans un spectacle féerique pour toute la famille.",
    infos=[("APOLLO", "Théâtre, Paris"), ("+", "en tournée")],
    texte=["L'aventure magique de Mowgli prend vie dans un spectacle féerique pour toute la famille.",
           "Des décors luxuriants, des costumes époustouflants et une mise en scène enchanteresse transportent petits et grands au cœur de la jungle."],
    fiche=[("Genre", "Spectacle familial"), ("Lieu", "Apollo Théâtre, 18 rue du Faubourg du Temple, Paris 11e"),
           ("Dates", "18 séances du 19 décembre 2026 au 21 février 2027 : vacances de Noël (19 décembre au 2 janvier) et février (6 au 21 février)"), ("Horaire", "14h00"),
           ("Tournée", "6 dates du 31 octobre au 21 novembre 2027 : Barbières, Hem, Péronne, Valenciennes, Évry et Hyères"),
           ("Durée", AC), ("Tarifs", AC)],
    dates=[('19/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('22/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('23/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('24/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('26/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('28/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('29/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('30/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('31/12/26', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('02/01/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('06/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('07/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('08/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('13/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('14/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('15/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('20/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('21/02/27', 'Paris', 'Apollo Théâtre · 14h00', 'France'), ('31/10/27', 'Barbières', ' · 14h00', 'France'), ('06/11/27', 'Hem', ' · 14h00', 'France'), ('07/11/27', 'Péronne', 'Espace Mac Orlan · 14h00', 'France'), ('13/11/27', 'Valenciennes', 'Cité des Congrès Watteau · 14h00', 'France'), ('14/11/27', 'Évry', "L'Agora · 14h00", 'France'), ('21/11/27', 'Hyères', ' · 14h00', 'France')],
    periode=("2026-12-19", "2027-02-21", "18 rue du Faubourg du Temple", "75011"),
    salle_unique=("Apollo Théâtre", "Paris", "https://www.billetreduc.com/v2/purchasetunnel#/ShowSelection?eventId=406893"),
    fond="photo-01.jpg", fond_pos="30% 40%", h1_size="clamp(48px,6.4vw,98px)",
    video="/videos/jungle-book-teaser.mp4", poster="photo-03.jpg",
    grandes=[(1, "Mowgli et Baloo"), (3, "Le roi Louie et ses singes"), (8, "Mowgli et Bagheera"), (2, "La meute des loups recueille Mowgli"),
             (9, "Le roi Louie sur son trône"), (4, "Les lionnes autour de Mowgli et Baloo"), (6, "Shere Khan"), (10, "Kaa, le serpent"),
             (5, "Les loups en costume"), (7, "La danse des papillons")],
    vignettes=[], credit="",
    final_titre="Une sortie en famille au cœur de la jungle",
    final_texte="À l'Apollo Théâtre, à Paris : pendant les vacances de Noël et en février, jusqu'au 21 février 2027.",
 ),
 "cendrillon": dict(
    titre="Cendrillon Le Musical", t1="Cendrillon", t2="Le Musical", cat="Spectacle familial",
    seo_title="Cendrillon Le Musical, spectacle familial | Sarah Prod",
    seo_desc="Cendrillon Le Musical : un spectacle familial haut en couleurs, de magnifiques costumes et la Fée Toctoc. Bientôt en tournée.",
    accroche="Un spectacle haut en couleurs doté de magnifiques costumes et qui fera rêver toutes les générations.",
    infos=[("BIENTÔT", "en tournée")],
    texte=["Cendrillon, est une jeune fille laissée à la garde de sa belle-mère à la mort de son père. Bien que maltraitée par celle-ci, elle vit avec sa demi-sœur dans une masure dans la forêt entourée de personnages plus attachants les uns que les autres.",
           "Rentrant de la guerre, le jeune Prince doit trouver une épouse afin d'être couronné roi et c'est au cours d'un bal donné au château que celui-ci désignera sa promise.",
           "Toutes les jeunes filles du village se voient déjà sur le trône sauf Cendrillon mais c'est sans compter sur la Fée Toctoc qui veille sur elle.",
           "Ira-t-elle au bal ? Rencontrera-t-elle le Prince ? Sera-t-elle rentrée avant minuit ? La citrouille se transformera-t-elle en carrosse ?",
           "Un spectacle haut en couleurs doté de magnifiques costumes et qui fera rêver toutes les générations. Un grand saut dans l'univers des contes de fées."],
    fiche=[("Genre", "Spectacle familial"), ("Tournée", "Bientôt annoncée"), ("Durée", AC), ("Tarifs", AC)],
    dates=[], bientot=True,
    fond="photo-01.jpg", fond_pos="45% 35%", h1_size="clamp(52px,7.6vw,120px)",
    video=None, poster=None,
    grandes=[(1, "Le bal au château"), (4, "Cendrillon et sa pantoufle"), (7, "Le Prince sur son trône"), (6, "La cour chante au château"),
             (2, "Au village"), (5, "Les demi-sœurs reviennent des courses"), (3, "Le bouquet de fleurs")],
    vignettes=[], credit="",
    final_titre="Cendrillon arrive bientôt près de chez vous",
    final_texte="Les premières dates de la tournée seront annoncées ici. Laissez votre email pour être prévenu en premier.",
 ),
 "aladin": dict(
    titre="Aladin Le Musical", t1="Aladin", t2="Le Musical", cat="Spectacle familial",
    seo_title="Aladin Le Musical, spectacle familial | Sarah Prod",
    seo_desc="Aladin Le Musical : la lampe magique, le génie Al et Shéhérazade dans une comédie musicale pour toute la famille. Bientôt en tournée.",
    accroche="Issue des 1001 Nuits, l'histoire d'Aladin nous transporte au cœur des trésors de l'Orient et de ses nombreux mystères.",
    infos=[("BIENTÔT", "en tournée")],
    texte=["Issue des 1001 Nuits, l'histoire d'Aladin nous transporte au cœur des trésors de l'Orient et de ses nombreux mystères.",
           "ALADIN, prince des voleurs, passe son temps dans les ruelles de la ville au grand dam de sa mère. Toujours à l'affût du moindre larcin, celui-ci croise un jour le chemin de MASTABAR, le grand vizir du royaume qui ne rêve que d'une chose : prendre le pouvoir de son maître, le Sultan, dont la seule préoccupation est de marier sa fille à un prince aussi riche que lui.",
           "MASTABAR tend un piège à ALADIN afin de récupérer la lampe magique qui lui permettra d'atteindre son but. Dans la grotte magique, le jeune homme trouve la lampe et, en frottant celle-ci par hasard, délivre le puissant génie AL, qui l'aidera par la suite à conquérir la belle SHÉHÉRAZADE, fille unique du sultan, et à vaincre les desseins maléfiques du diabolique vizir.",
           "« ALADIN » est une comédie musicale transportant toute la famille, grands comme petits, dans un monde de rêve et de magie… Cette merveilleuse histoire prend vie grâce aux artistes, parés de magnifiques costumes alliant sublimes chorégraphies et envoûtantes chansons."],
    fiche=[("Genre", "Comédie musicale familiale"), ("Tournée", "Bientôt annoncée"), ("Paroles et musique", "Bernard Poli"),
           ("Mise en scène et chorégraphies", "Jeanne Deschaux"), ("Effets spéciaux", "Dani Lary"), ("Durée", AC)],
    dates=[], bientot=True,
    fond="photo-06.jpg", fond_pos="50% 50%", h1_size="clamp(52px,7.6vw,120px)",
    video=None, youtube="ur0AUEj7Ugo", poster="photo-04.jpg",
    grandes=[(6, "Le marché de la ville"), (4, "La grande danse au palais"), (3, "Le Sultan"), (1, "Aladin et la troupe"),
             (5, "Le génie Al"), (2, "Le génie en costume argenté")],
    vignettes=[], credit="",
    final_titre="Aladin arrive bientôt près de chez vous",
    final_texte="Les premières dates de la tournée seront annoncées ici. Laissez votre email pour être prévenu en premier.",
 ),
 "petite-sirene": dict(
    titre="La Petite Sirène le Musical", t1="La Petite Sirène", t2="le Musical", cat="Spectacle familial",
    seo_title="La Petite Sirène, comédie musicale familiale | Sarah Prod",
    seo_desc="La Petite Sirène le Musical : le conte d'Andersen en comédie musicale, 12 artistes sur scène, pour toute la famille. Bientôt en tournée.",
    accroche="La Petite Sirène, fille du Roi de la Mer, rêve de découvrir le monde des humains.",
    infos=[("DATES", "à venir"), ("12", "artistes sur scène")],
    texte=["La Petite Sirène, fille du Roi de la Mer, rêve de découvrir le monde des humains. Le jour de son 15e anniversaire elle monte à la surface de l'eau et observe émerveillée un navire en fête.",
           "Soudain une violente tempête éclate et le bateau sombre dans les fonds marins. Elle parvient à sauver un jeune et beau marin de la noyade dont elle tombe follement amoureuse.",
           "Pour rejoindre son amour sur terre elle fait appel à la terrible Bertha, sorcière de la mer, et sacrifie sa merveilleuse voix contre des jambes qui la rendront humaine. Parviendra-t-elle à séduire son bel amour malgré le sortilège de la sorcière ?",
           "Librement adapté de « La Petite Sirène », l'un des contes les plus connus de l'écrivain Hans Christian Andersen, l'histoire nous transporte au cœur du royaume des fonds marins.",
           "Une comédie musicale, jeune, moderne aux sonorités des plus grands spectacles. 12 artistes survitaminés qui feront danser et chanter sur une musique exceptionnelle."],
    fiche=[("Genre", "Comédie musicale familiale"), ("Sur scène", "12 artistes"), ("Musique", "Bernard Poli"),
           ("Livret et paroles", "Serge Tapierman"), ("Mise en scène et chorégraphies", "Jeanne Deschaux"),
           ("Orchestrations", "Bernard Poli et Gilles Simonet"), ("Durée", AC)],
    dates=[], bientot=True,
    fond="photo-01.jpg", fond_pos="40% 40%", h1_size="clamp(48px,6.4vw,98px)",
    video=None, youtube="pUkRE1CeOkE", poster="photo-02.jpg",
    grandes=[(1, "La Petite Sirène et le marin"), (3, "La Petite Sirène"), (2, "Les sœurs de la Petite Sirène"),
             (4, "Le Roi de la Mer sur son trône"), (5, "Les créatures des fonds marins")],
    vignettes=[], credit="",
    final_titre="La Petite Sirène arrive bientôt près de chez vous",
    final_texte="Les premières dates de la tournée seront annoncées ici. Laissez votre email pour être prévenu en premier.",
 ),
 "pinocchio": dict(
    titre="Pinocchio Le Voyage Musical", t1="Pinocchio", t2="Le Voyage Musical", cat="Spectacle familial",
    seo_title="Pinocchio Le Voyage Musical, en famille | Sarah Prod",
    seo_desc="Pinocchio Le Voyage Musical : Gepetto, la Fée Bleue, le Chat et le Renard dans une comédie musicale familiale. Bientôt en tournée.",
    accroche="Il était une fois… un morceau de bois.",
    infos=[("DATES", "à venir")],
    texte=["Il était une fois… un morceau de bois. Gepetto, un pauvre menuisier, est triste de ne pas avoir eu d'enfant. Il décide de fabriquer un pantin à partir d'un morceau de bois qu'il nomme Pinocchio.",
           "Surprise ! Voilà qu'en pleine nuit la Fée Bleue arrive pour donner vie à la marionnette, qui va devenir vivante et dotée de la parole. Gepetto décide dès lors de l'élever comme son fils.",
           "Très vite, ce petit garçon désobéissant à son père, n'en faisant qu'à sa tête, partira seul à l'aventure de l'école de la vie. En chemin, il rencontre plusieurs personnages amicaux ou brigands — le Chat et le Renard, le Grillon… — qui lui feront vivre de merveilleuses aventures.",
           "Parviendra-t-il à devenir un vrai petit garçon ? Son souhait le plus cher…",
           "Librement adaptée des « Aventures de Pinocchio » de Carlo Collodi, cette comédie musicale prend vie grâce à une troupe d'artistes parés de costumes féeriques, alliant chorégraphies et chansons, évoluant dans de somptueux décors.",
           "Créé en décembre 2009 à l'Amphithéâtre de Lyon et au Zénith de Saint-Étienne, puis joué au théâtre de l'Alhambra à Paris d'octobre 2012 à mars 2013, ce classique intemporel repart aujourd'hui en tournée avec Sarah Prod."],
    fiche=[("Genre", "Comédie musicale familiale"), ("Musique et paroles", "Bernard Poli"), ("Mise en scène et chorégraphies", "Jeanne Deschaux"),
           ("Direction vocale", "Pierre-Yves Duchesne"), ("Costumes", "Edith Vesperini"), ("Décors", "Ludovic Layeux"),
           ("Durée", AC)],
    dates=[], bientot=True,
    fond="photo-08.jpg", fond_pos="50% 60%", h1_size="clamp(48px,6.4vw,98px)",
    video="/videos/pinocchio-teaser.mp4", poster="photo-07.jpg",
    grandes=[(8, "Pinocchio et ses compagnons au village"), (2, "Pinocchio"), (7, "La Fée Bleue donne vie à Pinocchio"), (1, "Le Renard"),
             (6, "Pinocchio au cirque"), (3, "Le Chat"), (4, "Le Grillon"), (9, "Pinocchio sur le chemin de l'école"), (5, "Une marionnette du cirque")],
    vignettes=[], credit="",
    final_titre="Pinocchio arrive bientôt près de chez vous",
    final_texte="Les premières dates de la tournée seront annoncées ici. Laissez votre email pour être prévenu en premier.",
 ),
 "mamma-mia": dict(
    titre="Mama Mia ! Célébration ABBA", t1="Mama Mia !", t2="Célébration ABBA", cat="Concert hommage",
    seo_title="Mama Mia ! Célébration ABBA, création 2028 | Sarah Prod",
    seo_desc="Mama Mia ! Célébration ABBA : Dancing Queen, Waterloo, Super Trouper… un spectacle festif pour toute la famille. Nouvelle création 2028 : 10 dates en avril 2028, d'Évry à Compiègne. Billetterie bientôt ouverte.",
    accroche="Une célébration explosive de l'un des groupes les plus iconiques de l'histoire de la musique pop.",
    infos=[("10", "représentations"), ("AVRIL", "2028")],
    texte=["MAMA MIA ! Célébration ABBA, c'est une célébration explosive de l'un des groupes les plus iconiques de l'histoire de la musique pop.",
           "Revivez la magie des années 70 et 80 à travers les plus grands tubes qui ont fait danser le monde entier : Dancing Queen, Waterloo, Super Trouper, Fernando, The Winner Takes It All, Gimme! Gimme! Gimme!...",
           "Un spectacle coloré, festif et entraînant porté par des artistes talentueux qui rendent un vibrant hommage à ABBA. Costumes pailletés, mise en scène grandiose et énergie communicative garantie — un moment de pur bonheur pour toute la famille !"],
    fiche=[("Genre", "Concert hommage à ABBA"), ("Création", "2028"), ("Tournée", "Avril 2028"), ("Pays", "France"), ("Public", "Toute la famille"), ("Durée", AC), ("Tarifs", AC)],
    dates=[('01/04/28', 'Évry', 'Les Arènes', ''),
           ('02/04/28', 'Melun', "L'Escale", ''),
           ('07/04/28', 'Châteauneuf-sur-Isère', 'O Lac', ''),
           ('08/04/28', 'Le Thor', 'Auditorium Jean Moulin', ''),
           ('09/04/28', 'Sanary-sur-Mer', 'Théâtre Galli', ''),
           ('21/04/28', 'Hem', 'Le Zéphir', ''),
           ('22/04/28', 'Arras', 'Casino', ''),
           ('23/04/28', 'Péronne', 'Espace Mac Orlan', ''),
           ('28/04/28', 'Valenciennes', 'Cité des Congrès', ''),
           ('29/04/28', 'Compiègne', 'Le Tigre', '')],
    fond="fond.jpg", fond_pos="55% 50%", h1_size="clamp(52px,7.6vw,120px)",
    video="/videos/mamma-mia-teaser.mp4", poster="poster.jpg",
    grandes=[], vignettes=[], credit="",
    final_titre="Mama Mia ! passe près de chez vous",
    final_texte="10 représentations en avril 2028, d'Évry à Compiègne.",
 ),
 "gitans": dict(
    titre="Gitan(s) Le Musical", t1="Gitan(s)", t2="Le Musical", cat="Comédie musicale",
    seo_title="Gitan(s) Le Musical, comédie musicale flamenco | Sarah Prod",
    seo_desc="Gitan(s) Le Musical : l'histoire de Tiago et de sa tribu, guitares, flamenco et plus de 15 artistes sur scène. Soyez prévenu des dates.",
    accroche="Plongez dans l'univers vibrant et passionné de GITAN(S) le Musical !",
    infos=[("15+", "artistes sur scène"), ("DATES", "à venir")],
    texte=["Plongez dans l'univers vibrant et passionné de GITAN(S) le Musical ! L'histoire de Tiago et de sa tribu, une communauté gitane fière de ses racines, de sa liberté et de ses traditions.",
           "Sur fond de guitares enflammées, de flamenco et de rythmes chaleureux, ce spectacle raconte l'amour, la fraternité, la transmission et la résistance d'un peuple qui refuse d'abandonner son identité.",
           "La Mame, gardienne de la mémoire, guide les siens à travers les épreuves avec sagesse et tendresse.",
           "Des chansons originales comme « Ven Ven Ven », « Santa Maria », « Caballeros » ou encore « Sans toi » vous transporteront dans un monde de passion et de poésie.",
           "Plus de 15 artistes sur scène — danseurs, guitaristes, chanteurs — pour un spectacle d'une puissance émotionnelle rare."],
    fiche=[("Genre", "Comédie musicale"), ("Diffusion", "Disponible à l'international"), ("Sur scène", "Plus de 15 artistes"),
           ("Mise en scène et chorégraphies", "Jeanne Deschaux"), ("Co-chorégraphe", "Sophie Murguet"), ("Durée", AC), ("Tarifs", AC)],
    dates=[], bientot=True,
    fond="photo-12.jpg", fond_pos="60% 50%",
    video="/videos/gitans-teaser.mp4", poster="photo-06.jpg",
    grandes=[(6, "La troupe chante"), (1, "Les danseuses de flamenco"), (2, "La procession dans la lumière"), (8, "Le mariage"),
             (3, "La tribu"), (7, "Autour du canapé"), (4, "Tiago et la Mame"), (5, "Le drame"), (9, "La fête"),
             (10, "Le deuil"), (11, "Sous le projecteur"), (12, "La danse et le balcon")],
    vignettes=[], credit="",
    final_titre="Gitan(s) arrive bientôt près de chez vous",
    final_texte="Les premières dates seront annoncées ici. Laissez votre email pour être prévenu en premier.",
 ),
}

CSS_LINK = '<link rel="stylesheet" href="/css/spectacle.css">\n<script src="/js/cookies.js" defer></script>\n<script src="/js/menu.js" defer></script>'
FONTS = '<link rel="preload" href="/fonts/antonio-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/css/fonts.css">'


import csv, json as _json, re as _re
LIENS = {
 # Liens d'achat directs par date (sites de vente officiels). Aucune date ne renvoie vers Weezevent.
 # Flashdance : page Ticketmaster de chaque date (relevé du 30/11/2026)
 ("flashdance","Évry"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/657565",
 ("flashdance","Clermont-Ferrand"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643705",
 ("flashdance","Toulon"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643064",
 ("flashdance","Montpellier"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642824",
 ("flashdance","Toulouse"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642967",
 ("flashdance","Montélimar"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642897",
 ("flashdance","Mâcon"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643741",
 ("flashdance","Bordeaux"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642109",
 ("flashdance","Saint-Omer"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643692",
 ("flashdance","Compiègne"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643685",
 ("flashdance","Rennes"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643701",
 ("flashdance","Nantes"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643381",
 ("flashdance","Orléans"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642146",
 ("flashdance","Paris"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642989",
 ("flashdance","Strasbourg"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643105",
 ("flashdance","Dunkerque"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643687",
 ("flashdance","Amnéville"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643113",
 ("flashdance","Brest"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643697",
 ("flashdance","Mouilleron-le-Captif"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643049",
 ("flashdance","Niort"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642386",
 ("flashdance","Caen"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642394",
 ("flashdance","Nice"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643010",
 ("flashdance","Marseille"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643012",
 ("flashdance","Lyon"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642584",
 ("flashdance","Saint-Étienne"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642527",
 ("flashdance","Annecy"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/643699",
 ("flashdance","Biarritz"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/642370",
 ("flashdance","Le Touquet"):"https://www.ticketmaster.fr/fr/manifestation/flashdance-billet/idmanif/656209",
 # Dirty Dancing : page Ticketmaster de chaque date (même numéro de manifestation que E.Leclerc)
 ("dirty-dancing","Melun"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/655852",
 ("dirty-dancing","Sanary-sur-Mer"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/664595",
 ("dirty-dancing","Péronne"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/657873",
 ("dirty-dancing","Compiègne"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/657878",
 ("dirty-dancing","Saint-Grégoire"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/658633",
 ("dirty-dancing","Châteauneuf-sur-Isère"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/663024",
 ("dirty-dancing","Beauvais"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/656539",
 ("dirty-dancing","Arras"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/657146",
 ("dirty-dancing","Lille"):"https://www.ticketmaster.fr/fr/manifestation/dirty-dancing-le-tribute-billet/idmanif/657143",
 # Générations Connemara : page France Billet de chaque date (Toulouse : une page par séance)
 ("sardou","Évry"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-les-arenes-de-grand-paris-sud-21989733/",
 ("sardou","Saint-Quentin"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-splendid-st-quentin-21924885/",
 ("sardou","Lille"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-theatre-sebastopol-21944787/",
 ("sardou","Troyes"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-cube-troyes-22462584/",
 ("sardou","Amiens"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-amiens-metropole-22275505/",
 ("sardou","Mouilleron-le-Captif"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-vendespace-mouilleron-le-captif-22149286/",
 ("sardou","Niort"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-lacclameur-niort-22149287/",
 ("sardou","Tours"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-palais-des-congres-de-tours-22188368/",
 ("sardou","Poitiers"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-palais-des-congres-du-futuroscope-chasseneuil-du-poitou-22239473/",
 ("sardou","Rennes"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-liberte-rennes-22302370/",
 ("sardou","Saint-Brieuc"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-parc-des-expositions-brezillet-st-brieuc-22230409/",
 ("sardou","Orléans"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-orleans-22130131/",
 ("sardou","Le Mans"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-forum-parc-des-expos-le-mans-22202780/",
 ("sardou","Le Havre"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-carre-des-docks-le-havre-normandie-le-havre-22202781/",
 ("sardou","Pau"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-zenith-pau-22351865/",
 ("sardou","Bordeaux"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-theatre-femina-22169233/",
 ("sardou","Roanne"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-le-scarabee-roanne-riorges-21972209/",
 ("sardou","Annecy"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-arcadium-annecy-22061124/",
 ("sardou","Grenoble"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-lauditorium-alpexpo-grenoble-22061125/",
 ("sardou","Montélimar"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-palais-des-congres-de-montelimar-charles-aznavour-22163051/",
 ("sardou","Lyon"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-lamphitheatre-3000-21972228/",
 ("sardou","Nice"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-palais-nikaia-nice-22122576/",
 ("sardou","Toulon"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-de-toulon-22122674/",
 ("sardou","Nantes"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-de-nantes-metropole-22149306/",
 ("sardou","Caen"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-de-caen-normandie-22202782/",
 ("sardou","Rouen"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-zenith-de-rouen-22202783/",
 ("sardou","Beauvais"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-elispace-beauvais-21924886/",
 ("sardou","Perpignan"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-auditorium-charles-trenet-22256338/",
 ("jungle-book","Paris"):"https://www.billetreduc.com/v2/purchasetunnel#/ShowSelection?eventId=406893",
 ("sardou","Biarritz"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-gare-du-midi-biarritz-22157006/",
 ("sardou","Toulouse","Casino Barrière · séance 1"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-casino-barriere-toulouse-22107933/",
 ("sardou","Toulouse","Casino Barrière · séance 2"):"https://www.francebillet.com/event/generations-connemara-tribute-sardou-casino-barriere-toulouse-22107934/",
}
# Lien par spectacle repris de l'ancien site sarahprod.com (bouton « Acheter un billet »), utilisé quand une date n'a pas de lien Weezevent propre.
BILLETTERIE = {
 "grease": "https://www.ticketmaster.fr/fr/resultat?ipSearch=grease",
 "flashdance": "https://www.ticketmaster.fr/fr/artiste/flashdance/idartiste/751",
 "dirty-dancing": "https://www.leclercbilletterie.com/fr/artiste/dirty-dancing-tribute/idartiste/63220",
 "sardou": "https://www.francebillet.com/en/artist/generations-connemara-tribute-sardou/?inApp=true",
 "jungle-book": "https://www.billetreduc.com/v2/purchasetunnel#/ShowSelection?eventId=406893",
}
# Villes dont la billetterie n'est pas encore ouverte : affichage « (Bientôt en vente) » à côté de la ville, sans bouton d'achat.
# Pour ouvrir la vente d'une date : retirer la ville de cette liste (le lien reste dans LIENS).
BIENTOT_EN_VENTE = {("sardou", "Avignon"), ("sardou", "Châteauneuf-sur-Isère"), ("sardou", "Montélimar"), ("sardou", "Genève"), ("mamma-mia", "Châteauneuf-sur-Isère"), ("mamma-mia", "Sanary-sur-Mer")}
NOTE_BIENTOT = "Bientôt en vente"
def note_de(slug, ville):
    return NOTE_BIENTOT if (slug, ville) in BIENTOT_EN_VENTE else ""

def lien_de(slug, ville, salle=None):
    if (slug, ville) in BIENTOT_EN_VENTE:
        return ""
    if slug == "jungle-book" and ville != "Paris":
        return ""  # le lien général de ce spectacle est celui de l'Apollo : pas pour les villes de la tournée
    return LIENS.get((slug, ville, salle)) or LIENS.get((slug, ville)) or BILLETTERIE.get(slug, "")
# Offre affichée à côté du bouton d'achat : uniquement si elle est visible sur la billetterie officielle.
# (spectacle, ville) -> (texte, première date incluse AAAAMMJJ, dernière date incluse AAAAMMJJ)
# Livre de la Jungle : BilletRéduc affiche « À partir de 14,75 € » au lieu de 29,50 € (-50 %), vérifié le 18/12/2026, appliqué aux séances de Noël.
OFFRES = {("jungle-book", "Paris"): ("-50 % · dès 14,75 €", "20261219", "20270102")}
# Prix affiché sur chaque ligne de date (gros chiffre + petite ligne), relevé sur la billetterie officielle.
# Flashdance : 49 € sur Ticketmaster, appliqué à toutes les dates (consigne de Youssef du 22/12/2026).
# Dirty Dancing : E.Leclerc Billetterie, relevé le 22/12/2026.
PRIX_DATE = {  # Dirty Dancing : prix le plus bas encore en vente sur Ticketmaster, relevé le 22/12/2026
    ("dirty-dancing", "Melun"): ("49\u00a0€", "hors frais"),
    ("dirty-dancing", "Sanary-sur-Mer"): ("49,20\u00a0€", "hors frais"),
    ("dirty-dancing", "Péronne"): ("dès 39\u00a0€", "hors frais"),
    ("dirty-dancing", "Compiègne"): ("dès 39\u00a0€", "hors frais"),
    ("dirty-dancing", "Saint-Grégoire"): ("49\u00a0€", "hors frais"),
    ("dirty-dancing", "Châteauneuf-sur-Isère"): ("dès 62\u00a0€", "hors frais"),
    ("dirty-dancing", "Beauvais"): ("dès 39\u00a0€", "hors frais"),
    ("dirty-dancing", "Arras"): ("dès 39\u00a0€", "hors frais"),
    ("dirty-dancing", "Lille"): ("dès 29\u00a0€", "hors frais"),
}
PRIX_SPECTACLE = {"flashdance": ("49\u00a0€", "hors frais")}
def prix_de(slug, ville):
    return PRIX_DATE.get((slug, ville)) or PRIX_SPECTACLE.get(slug)
def offre_de(slug, ville, d):
    o = OFFRES.get((slug, ville))
    if not o:
        px = prix_de(slug, ville)
        return f"{px[0]} · {px[1]}" if px else ""
    j, m, a = d.split("/"); k = "20" + a + m + j
    return o[0] if o[1] <= k <= o[2] else ""
MOIS_NUM = {"janvier":1,"février":2,"mars":3,"avril":4,"mai":5,"juin":6,"juillet":7,"août":8,"septembre":9,"octobre":10,"novembre":11,"décembre":12}
CSV_INFO = {}
try:
    for r in csv.DictReader(open(os.path.join(SITE, "donnees", "dates-horaires.csv"), encoding="utf-8"), delimiter=";"):
        _j, _m, _a = r["Date"].split()[1:4]
        cle = (f"{int(_j):02d}/{MOIS_NUM[_m]:02d}/{_a[2:]}", r["Ville"].strip())
        CSV_INFO[cle] = r
except FileNotFoundError:
    pass

def json_ld(slug, s):
    evts = []
    for d, ville, salle, pays in s["dates"]:
        j, m, a = d.split("/")
        info = CSV_INFO.get((d, ville), {})
        _hs = salle.split(" · ")[1] if " · " in salle else (info.get("Heure") or "")
        h = _re.fullmatch(r"(\d{1,2})h(\d{2})", _hs.strip())
        debut = f"20{a}-{m}-{j}" + (f"T{int(h.group(1)):02d}:{h.group(2)}:00{'+01:00' if int(m) in (1,2,3,11,12) or (int(m)==10 and int(j)>25) else '+02:00'}" if h else "")
        pays_ = pays or info.get("Pays") or ""
        lieu = {"@type": "Place", "name": salle.split(" · ")[0] or ville,
                "address": {"@type": "PostalAddress", "addressLocality": ville, **({"addressCountry": {"France":"FR","Belgique":"BE","Suisse":"CH","Luxembourg":"LU"}.get(pays_, pays_)} if pays_ else {})}}
        e = {"@type": "Event", "name": f"{s['titre']} à {ville}", "startDate": debut,
             "eventStatus": "https://schema.org/EventScheduled",
             "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
             "location": lieu, "description": s["seo_desc"],
             "organizer": {"@type": "Organization", "name": "Sarah Prod", "url": "https://sarahprod.com/"},
             "url": f"https://sarahprod.com/spectacle/{slug}"}
        if s.get("fond"): e["image"] = [f"https://sarahprod.com/images/{slug}/{s['fond']}"]
        if s.get("cast"): e["performer"] = [{"@type": "Person", "name": nom} for _, nom, *_ in s["cast"]]
        lien = lien_de(slug, ville, salle)
        if lien: e["offers"] = {"@type": "Offer", "url": lien, "availability": "https://schema.org/InStock",
                                "priceCurrency": "CHF" if pays_ == "Suisse" else "EUR"}
        evts.append(e)
    su, per = s.get("salle_unique"), s.get("periode")
    if su and per and not s["dates"]:
        e = {"@type": "Event", "name": f"{s['titre']} à l'{su[0]}" if su[0][0] in "AEIOUÉ" else f"{s['titre']} au {su[0]}",
             "startDate": per[0], "endDate": per[1],
             "eventStatus": "https://schema.org/EventScheduled",
             "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
             "location": {"@type": "Place", "name": su[0], "address": {"@type": "PostalAddress", "streetAddress": per[2],
                          "postalCode": per[3], "addressLocality": su[1], "addressCountry": "FR"}},
             "description": s["seo_desc"],
             "organizer": {"@type": "Organization", "name": "Sarah Prod", "url": "https://sarahprod.com/"},
             "url": f"https://sarahprod.com/spectacle/{slug}",
             "offers": {"@type": "Offer", "url": su[2], "availability": "https://schema.org/InStock", "priceCurrency": "EUR"}}
        if s.get("fond"): e["image"] = [f"https://sarahprod.com/images/{slug}/{s['fond']}"]
        evts.append(e)
    if not evts: return ""
    return '<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@graph": evts}, ensure_ascii=False) + '</script>'

import datetime as _dt
JOURS = ["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"]
def orientation(chemin):
    try:
        from PIL import Image
        with Image.open(chemin) as im: w, h = im.size
        return "portrait" if h > w * 1.05 else "paysage"
    except Exception:
        return "paysage"

def disposition_photos(photos, dossier):
    """Range les photos dans une grille de 6 colonnes sans trou.
    Renvoie [(n, alt, classe)]. Les photos verticales vont dans des cases hautes."""
    n = len(photos)
    if n == 0: return []
    ori = {p[0]: orientation(os.path.join(dossier, f"photo-{p[0]:02d}.jpg")) for p in photos}
    if n == 1: return [(photos[0][0], photos[0][1], "plein")]
    if n == 2: return [(a, b, "moitie haute") for a, b in photos]
    tete = photos[0]
    verticales = [p for p in photos[1:] if ori[p[0]] == "portrait"]
    reste = [p for p in photos[1:] if p not in verticales[:1]]
    out = [(tete[0], tete[1], "grande")]
    if verticales:                       # une verticale à côté de la grande, en case haute
        v = verticales[0]; out.append((v[0], v[1], "haute"))
    else:
        out += [(p[0], p[1], "") for p in reste[:2]]; reste = reste[2:]
    # les autres verticales passent en cases simples ; les cases larges reçoivent des horizontales
    r = len(reste)
    if r % 3 == 0: classes = [""] * r
    elif r % 3 == 2: classes = [""] * (r - 2) + ["moitie", "moitie"]
    elif r == 1: classes = ["plein"]
    else: classes = [""] * (r - 4) + ["large", "", "", "large"]
    larges = [k for k, c in enumerate(classes) if c in ("large", "plein", "moitie")]
    paysages = [p for p in reste if ori[p[0]] == "paysage"]
    autres = [p for p in reste if ori[p[0]] != "paysage"]
    # place des horizontales dans les grandes cases si possible
    ordre = [None] * r
    for k in larges:
        if paysages: ordre[k] = paysages.pop(0)
    pile = [p for p in reste if p not in [x for x in ordre if x]]
    for k in range(r):
        if ordre[k] is None: ordre[k] = pile.pop(0)
    out += [(p[0], p[1], c) for p, c in zip(ordre, classes)]
    return out

def taille_h1(t1):
    """Taille du grand titre : le mot le plus long tient toujours sur la largeur, même sur téléphone."""
    mot = max(len(m) for m in t1.split())
    return f"min(clamp(56px,12vw,150px),calc((100vw - 40px) / {mot * 0.56:.2f}),calc(1240px / {mot * 0.56:.2f}))"

def fil_ariane(slug, titre):
    d = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://sarahprod.com/"},
        {"@type": "ListItem", "position": 2, "name": "Spectacles", "item": "https://sarahprod.com/#spectacles"},
        {"@type": "ListItem", "position": 3, "name": titre, "item": f"https://sarahprod.com/spectacle/{slug}"}]}
    return '<script type="application/ld+json">' + _json.dumps(d, ensure_ascii=False) + '</script>'

VENDEURS = [("ticketmaster", "Ticketmaster"), ("leclercbilletterie", "E.Leclerc Billetterie"), ("francebillet", "France Billet"),
             ("fnacspectacles", "Fnac Spectacles"), ("billetreduc", "BilletRéduc"), ("utick", "Utick"), ("trium", "billetterie de la salle")]
def _periode(dates):
    """« de janvier à avril 2027 », « en novembre 2026 » ou « de novembre 2026 à janvier 2027 »."""
    (_, m1, a1), (_, m2, a2) = dates[0][0].split("/"), dates[-1][0].split("/")
    n1, n2 = MOIS_LONG[m1].lower(), MOIS_LONG[m2].lower()
    if (m1, a1) == (m2, a2): return f"en {n1} 20{a1}"
    return f"de {n1} à {n2} 20{a2}" if a1 == a2 else f"de {n1} 20{a1} à {n2} 20{a2}"

def _liste_fr(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " et " + xs[-1]

def faq(slug, s):
    """Questions fréquentes : visibles sur la page et en données FAQPage pour Google et les assistants IA.
    Les réponses ne reprennent que les informations déjà présentes sur la page (dates, salles, billetterie, textes)."""
    t = s["titre"]
    qr = [(f"Qu'est-ce que {t} ?", s["accroche"])]
    dates = s["dates"] if not s.get("bientot") else []
    if dates:
        villes = list(dict.fromkeys(v for _, v, *_ in dates))
        su_ = s.get("salle_unique")
        _ap = [x for x in dates if x[2].startswith(su_[0])] if su_ else dates
        _tr = [x for x in dates if x not in _ap]
        rep = (f"{t} se joue à l'{su_[0]}, 18 rue du Faubourg du Temple, Paris 11e, à 14h : {len(_ap)} séances pendant les vacances de Noël "
               f"(du 19 décembre 2026 au 2 janvier 2027) et en février (du 6 au 21 février 2027)."
               + (f" Le spectacle part ensuite en tournée, à 14h, du 31 octobre au 21 novembre 2027 : {_liste_fr(list(dict.fromkeys(v for _, v, *_x in _tr)))}." if _tr else "")
               + " La liste des dates de cette page donne chaque séance.") if su_ else (f"{t} est en tournée {_periode(dates)}, avec {len(dates)} représentation{'s' if len(dates) > 1 else ''} "
               f"à {_liste_fr(villes)}. La liste des dates de cette page donne pour chacune le jour, la ville et la salle.")
        qr.append((f"Quand et où voir {t} ?", rep))
        hotes = {lien_de(slug, v) for _, v, *_ in dates if lien_de(slug, v)}
        noms = [nom for cle, nom in VENDEURS if any(cle in h for h in hotes)]
        if noms:
            qr.append((f"Comment acheter des billets pour {t} ?",
                       f"Dans la liste des dates, cliquez sur « Acheter un billet » à côté de votre ville : le bouton ouvre directement "
                       f"la billetterie officielle de la représentation ({_liste_fr(noms)})."
                       + (f" Les places sont à partir de {s['prix']}\u00a0€, hors frais de location." if s.get("prix") else "")))
    else:
        if s.get("periode") and slug == "jungle-book":
            qr.append((f"Quand et où voir {t} ?", f"{t} se joue tous les jours du 19 décembre 2026 au 21 février 2027 à l'Apollo Théâtre, 18 rue du Faubourg du Temple, Paris 11e. Les dates de la tournée seront annoncées sur cette page."))
        else:
            qr.append((f"Quand passe {t} près de chez moi ?", f"Les prochaines dates de {t} seront annoncées sur cette page et sur sarahprod.com dès leur ouverture."))
    scene = dict(s["fiche"]).get("Sur scène")
    if scene and scene != AC:
        qr.append((f"Qui est sur scène dans {t} ?", scene + "."))
    if s.get("cast"):
        _roles = {}
        for _r, _n, *_ in s["cast"]:
            _roles.setdefault(_r.split(" · ")[0], []).append(_n)
        _txt = "; ".join(f"{r} : {' et '.join(n)}" for r, n in _roles.items())
        qr.append((f"Qui joue dans {t} ?", f"La distribution de la tournée : {_txt}." + (f" Mise en scène : {s['mise_en_scene']}." if s.get("mise_en_scene") else "")))
    qr.append((f"Qui produit {t} ?", f"{t} est produit et diffusé en tournée par Sarah Productions (Sarah Prod), producteur basé à Paris "
                                      f"de comédies musicales, de concerts hommage et de spectacles familiaux."))
    qr = [(q.replace(" ?", "\u00a0?"), r.replace(" :", "\u00a0:")) for q, r in qr]   # pas de « ? » seul en début de ligne
    html_ = "".join(f'<details><summary>{E(q)}</summary><p>{E(r)}</p></details>' for q, r in qr)
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in qr]}
    return html_, '<script type="application/ld+json">' + _json.dumps(ld, ensure_ascii=False) + '</script>'

def jour_mois(d):
    j, m, a = d.split("/")
    return j, MOIS[m], "20" + a, m

def plan_html(q):
    return (f'      <div class="plan" data-q="{E(q)}"><button type="button" class="plan-btn" aria-expanded="false">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
            'Plan de la salle</button><div class="volet" hidden></div></div>')

def cast_html(slug, s):
    c = s.get("cast")
    if not c: return ""
    cartes = "".join(
        f'<button type="button" class="artiste" data-i="{i}"><img src="/images/{slug}/cast/{E(f)}" alt="{E(nom)}, {E(role)} dans {E(s["titre"])}" width="280" height="350" loading="lazy">'
        f'<b>{E(role)}</b><span>{E(nom)}</span></button>' for i, (role, nom, f, bio) in enumerate(c))
    bios = "".join(f'<template id="bio-{i}"><p>{E(bio)}</p></template>' for i, (role, nom, f, bio) in enumerate(c))
    mes = f'<p class="mes">Mise en scène : <b>{E(s["mise_en_scene"])}</b></p>' if s.get("mise_en_scene") else ""
    return f"""<section class="section g troupe" id="troupe">
  <div class="c">
    <div class="troupe-tete"><h2>La troupe</h2><p>Touchez un artiste pour découvrir son parcours.</p></div>
    <div class="rang" id="rang">{cartes}</div>
    <div class="rang-nav"><button type="button" id="rang-prec" aria-label="Artistes précédents">‹</button><button type="button" id="rang-suiv" aria-label="Artistes suivants">›</button></div>
    {mes}
  </div>
  {bios}
  <div class="feuille" id="feuille" role="dialog" aria-modal="false" aria-labelledby="f-nom" hidden><div class="feuille-in"><button type="button" id="f-fermer">Fermer</button><b id="f-role"></b><span id="f-nom"></span><div id="f-bio"></div></div></div>
</section>
"""

def _rows(slug, s, liste, plans):
    """Lignes de la liste des dates (groupées par mois)."""
    lignes, mois_courant = [], None
    for d, ville, salle, pays in liste:
        j, m, a, mnum = jour_mois(d)
        if (mnum, a) != mois_courant:
            mois_courant = (mnum, a)
            lignes.append(f'      <div class="mois">{MOIS_LONG[mnum]} <span class="an">{a}</span></div>')
        ancre = f"#weezevent-{slug}-{ville.lower().replace(' ', '-').replace('/', '-')}"
        lien = lien_de(slug, ville, salle)
        if lien: ancre = lien
        nom_salle = salle.split(" · ")[0]
        salle_html = f"<small>{E(salle.lstrip(' ·'))}</small>" if salle else ""
        _n = note_de(slug, ville)
        note_html = f' <span class="bientot" style="font-size:.7em;font-weight:400;opacity:.85;white-space:nowrap">({E(_n)})</span>' if _n else ""
        _o = offre_de(slug, ville, d) if lien else ""
        debut = (f'      <a class="d" href="{E(lien)}" target="_blank" rel="noopener"' if lien else '      <div class="d sans-lien"') + f' data-ville="{E(ville)}"' + (f' data-offre="{E(_o)}"' if _o else '') + '>'
        _px = prix_de(slug, ville) if lien and not OFFRES.get((slug, ville)) else None
        offre_html = (f'<span class="px"><b>{E(_px[0])}</b><small>{E(_px[1])}</small></span>' if _px
                      else f'<span class="offre">{E(_o)}</span>' if _o else "")
        fin = '<span class="acheter">Acheter un billet</span></a>' if lien else '<span class="acheter attente">Billetterie bientôt ouverte</span></div>'
        if nom_salle and plans:
            debut = debut.replace('class="d', 'class="d a-plan', 1)
        lignes.append(debut + f'<div class="jour">{j}<span>{JOURS[_dt.date(int(a), int(mnum), int(j)).weekday()]}</span></div>'
                      f'<div class="lieu">{E(ville)}{note_html}{salle_html}</div><div class="pays">{offre_html or E(pays)}</div>' + fin)
        if nom_salle and plans:
            lignes.append(plan_html(salle.split(" · ")[0] + ", " + ville))
    return "\n".join(lignes)

def page(slug, s, existants):
    img = f"/images/{slug}/"
    pays_list = sorted({p for *_, p in s["dates"] if p})
    # Livre de la Jungle : séances de l'Apollo d'un côté, villes de la tournée de l'autre
    _su = s.get("salle_unique")
    apollo = [x for x in s["dates"] if x[2].startswith(_su[0])] if _su else s["dates"]
    tour = [x for x in s["dates"] if x not in apollo]
    dates_html = _rows(slug, s, apollo, not _su)
    tour_html = _rows(slug, s, tour, True) if tour else ""
    filtre = ""
    if len(s["dates"]) > 0:
        filtre = ('    <label class="filtre-ville"><span>Chercher une ville</span>'
                  '<input id="filtre" type="search" placeholder="Ex. Lyon, Nantes, Paris…" autocomplete="off"></label>\n'
                  '    <p class="vide" id="vide" hidden>Pas de date dans cette ville pour l\'instant.</p>\n')
    n = len(s["dates"])
    plus_btn = (f'    <button class="voir-plus" id="voir-plus" type="button" data-n="{n - 10}">Voir les {str(n - 10) + ' ' if n - 10 > 1 else ''}autres dates</button>\n') if n > 10 else ""
    prix_html = (f'        <p class="prix">Places à partir de <b>{E(s["prix"])}\u00a0€</b></p>\n') if s.get("prix") and not s.get("bientot") else ""
    infos = "".join((f'<span><b>{E(a)}</b><i class="an">{E(b)}</i></span>' if _re.fullmatch(r"\d{4}", b) else f'<span><b>{E(a)}</b>{E(b)}</span>') for a, b in s["infos"])
    texte = "".join(f"<p>{E(p)}</p>" for p in s["texte"])
    fiche = "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in s["fiche"] if b != AC)
    faq_html, faq_ld = faq(slug, s)
    photos = [(n, f'{s["titre"]} : {t}') for n, t in s["grandes"]] + [(n, f'{s["titre"]}, photo de scène {n}') for n in s["vignettes"]]
    grandes = "".join(f'      <button class="ph {c}" type="button"><img src="{img}photo-{n:02d}.jpg" alt="{E(a)}" loading="lazy"></button>\n'
                      for n, a, c in disposition_photos(photos, os.path.join(SITE, "images", slug)))
    vign = ""
    su = s.get("salle_unique")
    per = s.get("periode")
    per_txt = "18 séances à 14h à l'Apollo Théâtre, à Paris : pendant les vacances de Noël, du 19 décembre au 2 janvier, puis en février, du 6 au 21. Choisissez votre date, le bouton vous emmène sur la billetterie BilletRéduc." if per and slug == "jungle-book" else ""
    per_jour = "19 DÉC.<span>AU 21 FÉVRIER</span>" if per_txt else "PARIS<span>À L'AFFICHE</span>"
    su_adr = f"{per[2]}, {su[1]} 11e" if per_txt else (su[1] if su else "")
    avis_html = ('      <p class="avis-ext"><b>10/10</b> sur BilletRéduc (33 avis spectateurs au 4 décembre 2026) · '
                 '<a href="https://www.billetreduc.com/spectacle/le-livre-de-la-jungle-406893" target="_blank" rel="noopener">Lire les avis</a></p>') if per_txt else ""
    cache_dates = 'hidden' if su else ''
    tour_section = (f'''<section class="blanc section g" id="tournee">
  <div class="c">
    <div class="entete">
      <h2>Tournée<br><span>2027</span></h2>
      <p>Le spectacle part en tournée à l'automne 2027. La billetterie de chaque ville ouvrira bientôt.</p>
    </div>
    <div class="liste">
{tour_html}
    </div>
  </div>
</section>
''') if tour_html else ""
    if s.get("bientot"):
        cache_dates = 'hidden'
        dates_section = f'''<section class="blanc section g" id="dates">
  <div class="c">
    <div class="entete">
      <h2 class="a-venir">Dates<br><span>à venir</span></h2>
      <p>Les premières villes et salles seront annoncées ici. Soyez prévenu dès l'ouverture de la billetterie.</p>
    </div>
    <div class="liste">
      <a class="d" href="/#alertes"><div class="jour">BIENTÔT<span>TOURNÉE</span></div><div class="lieu">Premières dates<small>Bientôt annoncées</small></div><div class="pays"></div><span class="acheter">Être prévenu</span></a>
      <a class="d" href="/programmateurs"><div class="jour">SALLES<span>PROGRAMMATEURS</span></div><div class="lieu">Accueillir le spectacle<small>Recevoir le dossier de diffusion</small></div><div class="pays"></div><span class="acheter">Nous contacter</span></a>
    </div>
  </div>
</section>'''
    else:
      dates_section = (f'''<section class="blanc section g" id="dates">
  <div class="c">
    <div class="entete">
      <h2 class="a-venir">{"À l'affiche<br><span>à Paris</span>" if per_txt else "Tournée<br><span>à venir</span>"}</h2>
      <p>{E(per_txt) if per_txt else "En attendant les dates de la tournée, le spectacle se joue à l'Apollo Théâtre, à Paris. Laissez votre email pour être prévenu."}</p>
    </div>
    <div class="liste">
{dates_html if s["dates"] else f'      <a class="d{" a-plan" if per else ""}" href="{E(su[2])}" target="_blank" rel="noopener"><div class="jour">{per_jour}</div><div class="lieu">{E(su[0])}<small>{E(su_adr)}</small></div><div class="pays"></div><span class="acheter">Acheter un billet</span></a>'}
{plan_html(su[0] + ", " + (per[2] + ", " + per[3] + " " if per else "") + su[1]) if per else ""}
{avis_html}
      <a class="d" href="/#alertes"><div class="jour">BIENTÔT<span>TOURNÉE</span></div><div class="lieu">Nouvelles villes<small>Dates bientôt annoncées</small></div><div class="pays"></div><span class="acheter">Être prévenu</span></a>
    </div>
  </div>
</section>''') if su else ''
    if s.get("video"):
        video_html = (f'<div class="video{" vertical" if s.get("video_vertical") else ""}" id="teaser">\n'
                      f'      <video controls preload="metadata" playsinline poster="{img}{s["poster"]}" src="{s["video"]}">\n'
                      f'        Votre navigateur ne lit pas cette vidéo. <a href="{s["video"]}">Ouvrir le teaser</a>\n      </video>\n    </div>')
    elif s.get("youtube"):
        yt = s["youtube"]
        video_html = (f'<div class="video" id="teaser"><button class="yt" type="button" data-yt="{yt}" aria-label="Lancer le teaser sur YouTube">'
                      f'<img src="{img}{s["poster"]}" alt="" loading="lazy"><span class="play">▶</span><span class="yt-note">Teaser · la vidéo se charge depuis YouTube</span></button></div>')
    else:
        video_html = ''
    a_video = s.get("video") or s.get("youtube")
    if s.get("bientot"):
        hero_btns = ('          <a class="btn jaune" href="/#alertes">Être prévenu des dates</a>\n'
                     + (('          <a class="btn contour" href="#teaser">▶ Voir le teaser</a>\n' if a_video else '') + ('          <a class="btn contour" href="#photos">Voir les photos</a>' if s["grandes"] else '') or '          <a class="btn contour" href="/programmateurs#' + slug + '">Programmer le spectacle</a>'))
    else:
        hero_btns = ('          <a class="btn jaune" href="#dates">Acheter un billet</a>\n'
                     + ('          <a class="btn contour" href="#teaser">▶ Voir le teaser</a>\n' if a_video else '') + ('          <a class="btn contour" href="#photos">Voir les photos</a>' if s["grandes"] else ''))
    final_btns = ('      <a class="btn noir" href="/#alertes">Être prévenu des dates</a>\n      <a class="btn contour" href="/programmateurs#' + slug + '">Programmer le spectacle</a>') if s.get("bientot") else ('      <a class="btn noir" href="#dates">Acheter un billet</a>\n      <a class="btn contour" href="/#alertes">Être prévenu des nouvelles dates</a>')
    fond_html = (f'  <img class="fond" src="{img}{s["fond"]}" alt="{E(s["titre"])} sur scène">') if s.get("fond") else '  <div class="fond-disco" aria-hidden="true"></div>'
    og_img = (f'<meta property="og:image" content="https://sarahprod.com{img}{s["fond"]}">') if s.get("fond") else ''
    cache_medias = '' if (s["grandes"] or s.get("video") or s.get("youtube")) else 'hidden'
    galerie_html = ('    <h2>En images</h2>\n    <div class="galerie" id="photos">\n' + grandes + '    </div>\n' + f'    <p class="compteur"><span>Faites glisser pour voir les photos</span><span><b id="ph-n">1</b> / {len(photos)}</span></p>\n' + '    <script>(function(){const g=document.getElementById("photos"),n=document.getElementById("ph-n");if(!g||!n)return;g.addEventListener("scroll",()=>{const w=g.firstElementChild.getBoundingClientRect().width+10;n.textContent=Math.min(g.children.length,Math.round(g.scrollLeft/w)+1);},{passive:true});})();</script>\n' + vign + f'    <p class="credit">{E(s["credit"])}</p>') if s["grandes"] else '    <h2>Le teaser</h2>'
    autres = "".join(
        f'<a href="{"/spectacle/" + sl if sl in existants else "#"}"><img src="/images/affiches/{sl}.jpg" alt="{E(t)}" loading="lazy" '
        f'onerror="this.onerror=null;this.src=secours(\'{c1}\',\'{c2}\')"><b>{E(t)}</b><small>{E(cat)}</small></a>'
        for sl, t, cat, c1, c2 in TOUS if sl != slug)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>{E(s["seo_title"])}</title>
<meta name="description" content="{E(s["seo_desc"])}">
<link rel="canonical" href="https://sarahprod.com/spectacle/{slug}">
<meta property="og:url" content="https://sarahprod.com/spectacle/{slug}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sarah Prod">
<meta property="og:title" content="{E(s["titre"])} | Sarah Prod">
<meta property="og:description" content="{E(s["seo_desc"])}">
{og_img}
{json_ld(slug, s)}
{fil_ariane(slug, s["titre"])}
{faq_ld}
<meta name="twitter:card" content="summary_large_image">
{FONTS}
{CSS_LINK}
<style>.hero .fond{{object-position:{s["fond_pos"]}}}.hero h1{{font-size:{taille_h1(s["t1"])};line-height:.95}}</style>
<script>
function secours(c1,c2){{c1=c1||'#3A23A6';c2=c2||'#5B3CD5';const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="420" height="600"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${{c2}}"/><stop offset="1" stop-color="${{c1}}"/></linearGradient></defs><rect width="420" height="600" fill="url(#g)"/><circle cx="330" cy="110" r="140" fill="#fff" opacity=".12"/><rect x="34" y="40" width="60" height="6" fill="#FCDE02"/><text x="34" y="560" font-family="sans-serif" font-weight="800" font-size="18" letter-spacing="3" fill="#fff">SARAH PROD</text></svg>`;return 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);}}
</script>
</head>
<body>

<section class="hero">
{fond_html}
  <div class="g"><div class="c">
    <header class="nav">
      <a class="logo" href="/" aria-label="Sarah Prod, accueil"><img src="/images/commun/logo-clair.png" alt="Sarah Prod"></a>
      <nav class="menu" aria-label="Navigation principale">
        <a href="/#spectacles" aria-current="page">Spectacles</a>
        <a href="/#dates">Dates</a>
        <a href="/actualites">Actualités</a>
        <a href="/qui-sommes-nous">Qui sommes-nous</a>
        <a href="/contact">Contact</a>
        <a class="pro" href="/programmateurs">Programmateurs</a>
      </nav>
    </header>
    <div class="fil"><a href="/">Accueil</a> / <a href="/#spectacles">Spectacles</a> / {E(s["titre"])}</div>
    <div class="scene">
      <div>
        <span class="chip">{E(s["cat"])}</span>
        <h1>{E(s["t1"])}<span>{E(s["t2"])}</span></h1>
        <p class="accroche">{E(s["accroche"])}</p>
        <div class="infos">{infos}</div>
{prix_html}        <div class="actions">
{hero_btns}
        </div>
      </div>
      <div aria-hidden="true"></div>
    </div>
  </div></div>
</section>

{dates_section}
{tour_section}<section class="blanc section g" id="dates" {cache_dates}>
  <div class="c">
    <div class="entete">
      <h2>Les dates<br>de la tournée</h2>
      <p>Choisissez votre ville. Le bouton vous emmène directement sur la billetterie de la date.</p>
    </div>
{"" if su else filtre}    <div class="liste" id="liste">
{"" if su else dates_html}
    </div>
{"" if su else plus_btn}  </div>
</section>

<section class="section g">
  <div class="c histoire">
    <div class="texte">
      <h2 style="margin-bottom:28px">Le spectacle</h2>
      {texte}
    </div>
    <dl class="fiche" style="margin:0">{fiche}</dl>
  </div>
</section>

{cast_html(slug, s)}
<section class="section g faq" style="padding-top:0">
  <div class="c">
    <h2>Questions fréquentes</h2>
    <div class="faq-liste">{faq_html}</div>
  </div>
</section>

<section class="section g" style="padding-top:0" {cache_medias}>
  <div class="c">
{galerie_html}
{video_html}
  </div>
</section>

<section class="section g" style="padding-top:0">
  <div class="c">
    <h2>Les autres spectacles</h2>
    <div class="autres">{autres}</div>
  </div>
</section>

<section class="final section g">
  <div class="c">
    <h2>{E(s["final_titre"])}</h2>
    <p>{E(s["final_texte"])}</p>
    <div class="actions">
{final_btns}
    </div>
  </div>
</section>

<footer class="g">
  <div class="c">
    <img src="/images/commun/logo-clair.png" alt="Sarah Prod">
    <nav aria-label="Pied de page"><a href="/#spectacles">Spectacles</a><a href="/#dates">Dates</a><a href="/actualites">Actualités</a><a href="/programmateurs">Programmateurs</a><a href="/#historique">Notre historique</a><a href="/qui-sommes-nous">Qui sommes-nous</a><a href="/contact">Contact</a><a href="/mentions-legales">Mentions légales</a><a href="/confidentialite">Confidentialité</a></nav>
  </div>
</footer>

<div class="visionneuse" id="visionneuse" hidden><img alt=""><button type="button" id="fermer">Fermer ✕</button></div>
<script>
(function(){{
  const v=document.getElementById('visionneuse'),im=v.querySelector('img');
  document.querySelectorAll('button.ph').forEach(b=>b.addEventListener('click',()=>{{const i=b.querySelector('img');im.src=i.src;im.alt=i.alt;v.hidden=false;}}));
  const fermer=()=>{{v.hidden=true;}};
  document.getElementById('fermer').addEventListener('click',fermer);
  v.addEventListener('click',e=>{{if(e.target===v)fermer();}});
  document.addEventListener('keydown',e=>{{if(e.key==='Escape')fermer();}});
  document.querySelectorAll('button.yt').forEach(b=>b.addEventListener('click',()=>{{const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title='Teaser';b.replaceWith(f);}}));
  const rows=[...document.querySelectorAll('#liste .d')],mois=[...document.querySelectorAll('#liste .mois')],btn=document.getElementById('voir-plus');
  let ouvert=!btn;
  const majMois=()=>mois.forEach(m=>{{let x=m.nextElementSibling,vis=false;while(x&&!x.classList.contains('mois')){{if(!x.hidden)vis=true;x=x.nextElementSibling;}}m.hidden=!vis;}});
  const sync=()=>rows.forEach(d=>{{const p=d.nextElementSibling;if(p&&p.classList.contains('plan'))p.hidden=d.hidden;}});
  const replier=()=>{{rows.forEach((d,i)=>{{d.hidden=!ouvert&&i>=10;}});sync();majMois();if(btn){{btn.innerHTML=ouvert?'Voir moins de dates':'Voir les '+(+btn.dataset.n>1?btn.dataset.n+' ':'')+'autres dates';}}}};
  if(btn){{btn.addEventListener('click',()=>{{ouvert=!ouvert;replier();if(!ouvert)document.getElementById('dates').scrollIntoView({{behavior:'smooth'}});}});}}
  replier();
  const f=document.getElementById('filtre');
  if(f){{
    const norm=t=>t.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
    f.addEventListener('input',()=>{{
      const q=norm(f.value.trim());
      if(!q){{document.getElementById('vide').hidden=true;if(btn)btn.hidden=false;replier();return;}}
      let n=0;rows.forEach(d=>{{const ok=norm(d.dataset.ville).includes(q);d.hidden=!ok;if(ok)n++;}});
      sync();majMois();if(btn)btn.hidden=true;
      document.getElementById('vide').hidden=n>0;
    }});
  }}
  /* plan de la salle : la carte Google n'est chargée qu'au clic, et seulement si le visiteur a accepté les cookies (ou le demande pour cette fois) */
  const okCookies=()=>{{try{{const c=JSON.parse(localStorage.getItem('sp-cookies')||'null');return !!(c&&c.ok);}}catch(e){{return false;}}}};
  const carte=(v,q)=>{{const f=document.createElement('iframe');f.src='https://maps.google.com/maps?q='+encodeURIComponent(q)+'&z=15&output=embed';f.loading='lazy';f.title='Plan : '+q;f.referrerPolicy='no-referrer-when-downgrade';v.querySelector('.zone').replaceChildren(f);}};
  document.querySelectorAll('.plan-btn').forEach(b=>b.addEventListener('click',()=>{{
    const p=b.parentElement,v=p.querySelector('.volet'),q=p.dataset.q,o=b.getAttribute('aria-expanded')==='true';
    b.setAttribute('aria-expanded',String(!o));v.hidden=o;if(o||v.dataset.pret)return;v.dataset.pret='1';
    const gm='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(q);
    v.innerHTML='<div class="zone"></div><a class="gm" target="_blank" rel="noopener">Ouvrir dans Google Maps</a>';v.querySelector('.gm').href=gm;
    if(okCookies())carte(v,q);else{{v.querySelector('.zone').innerHTML='<div class="sans-ck"><p>La carte est fournie par Google, qui dépose des cookies. Vous les avez refusés ou pas encore choisis.</p><button type="button">Afficher la carte cette fois</button></div>';v.querySelector('.sans-ck button').addEventListener('click',()=>carte(v,q));}}
  }}));
  /* la troupe : une ligne qui défile, la bio s'ouvre en bas */
  const rang=document.getElementById('rang');
  if(rang){{
    const fe=document.getElementById('feuille');
    rang.addEventListener('click',e=>{{const a=e.target.closest('.artiste');if(!a)return;document.getElementById('f-role').textContent=a.querySelector('b').textContent;document.getElementById('f-nom').textContent=a.querySelector('span').textContent;document.getElementById('f-bio').replaceChildren(document.getElementById('bio-'+a.dataset.i).content.cloneNode(true));fe.hidden=false;document.getElementById('f-fermer').focus();}});
    const ferme=()=>{{fe.hidden=true;}};
    document.getElementById('f-fermer').addEventListener('click',ferme);
    document.addEventListener('keydown',e=>{{if(e.key==='Escape')ferme();}});
    document.getElementById('rang-prec').addEventListener('click',()=>rang.scrollBy({{left:-rang.clientWidth*.8,behavior:'smooth'}}));
    document.getElementById('rang-suiv').addEventListener('click',()=>rang.scrollBy({{left:rang.clientWidth*.8,behavior:'smooth'}}));
  }}
}})();
</script>
</body>
</html>
"""

existants = set(SPECTACLES)
os.makedirs(os.path.join(SITE, "spectacle"), exist_ok=True)
for slug, s in SPECTACLES.items():
    open(os.path.join(SITE, "spectacle", slug + ".html"), "w", encoding="utf-8").write(page(slug, s, existants))
    print("écrit", slug)
open(os.path.join(SITE, "spectacles.json"), "w").write('["' + '","'.join(sorted(existants)) + '"]\n')

# --- toutes les dates sur l'accueil (index.html) ---
_toutes = []
for _slug, _s in SPECTACLES.items():
    if _s.get("bientot"): continue
    for _d, _v, _salle, _p in _s["dates"]:
        _j, _m, _a = _d.split("/")
        _toutes.append((f"20{_a}{_m}{_j}", {"j": _j, "m": MOIS_LONG[_m], "a": "20" + _a, "ville": _v, "salle": _salle.lstrip(" ·"), "s": _slug,
                                           "l": lien_de(_slug, _v, _salle), **({"n": note_de(_slug, _v)} if note_de(_slug, _v) else {})}))
_toutes.sort(key=lambda x: x[0])
_js = ("const DATES_BRUTES = [\n" + ",\n".join("  " + _json.dumps(x, ensure_ascii=False) for _, x in _toutes) + "\n];"
       "\n/* seules les dates à venir s'affichent : une date passée disparaît d'elle-même le lendemain */"
       "\nconst DATES = (()=>{const M={janvier:0,'février':1,mars:2,avril:3,mai:4,juin:5,juillet:6,'août':7,septembre:8,octobre:9,novembre:10,'décembre':11};"
       "const a=new Date();a.setHours(0,0,0,0);return DATES_BRUTES.filter(d=>new Date(+d.a,M[d.m.toLowerCase()],+d.j)>=a);})();")
_ip = os.path.join(SITE, "index.html"); _html = open(_ip, encoding="utf-8").read()
_html = _re.sub(r"const DATES(?:_BRUTES)? = \[.*?\n\];(?:\n/\* seules les dates[^\n]*\nconst DATES = [^\n]*)?", lambda m: _js, _html, count=1, flags=_re.S)
open(_ip, "w", encoding="utf-8").write(_html)
print("accueil :", len(_toutes), "dates")

# --- version HTML statique de la liste des dates et du mur d'affiches (lisible par Google et les IA sans JavaScript) ---
_html = open(_ip, encoding="utf-8").read()
_t = {sl: (SPECTACLES[sl]["t1"], SPECTACLES[sl]["t2"]) if sl in SPECTACLES else (t, "") for sl, t, *_ in TOUS}
_lignes = []
_auj_iso = _dt.date.today().strftime("%Y%m%d")
_toutes_av = [x for x in _toutes if x[0] >= _auj_iso]
for _, d in _toutes_av:
    t1, t2 = _t[d["s"]]
    href = d["l"] or f'/spectacle/{d["s"]}#dates'
    cible = ' target="_blank" rel="noopener"' if d["l"] else ''
    _lignes.append(f'<a class="d" href="{E(href)}"{cible} data-s="{d["s"]}" data-ville="{E(d["ville"])}"><div class="jour">{d["j"]} <em>{E(d["m"])}</em><span>{d["a"]}</span></div>'
                   f'<div class="lieu">{E(d["ville"])}<small>{E(d["salle"])}</small></div><div class="titre-sp">{E(t1)}<small>{E(t2)}</small></div><span class="resa">Acheter un billet</span></a>')
_aff = "".join(f'<figure class="aff" style="margin-block:0"><span class="punaise"></span><a href="/spectacle/{sl}"><img src="/images/affiches/{sl}.jpg" alt="Affiche {E(t)}" loading="lazy">'
               f'<figcaption><b>{E(_t[sl][0])}</b><i>{E(_t[sl][1])}</i><small>{("Dès " + SPECTACLES[sl]["prix"] + "\u00a0€ · ") if SPECTACLES.get(sl, {}).get("prix") else ""}Voir le spectacle</small></figcaption></a></figure>' for sl, t, *_ in TOUS)
_html = _re.sub(r'<div class="liste" id="liste">.*?</div><!--/liste-->|<div class="liste" id="liste"></div>', lambda m: '<div class="liste" id="liste">' + "".join(_lignes) + '</div><!--/liste-->', _html, count=1, flags=_re.S)
_html = _re.sub(r'<div class="affiches" id="affiches">.*?</div><!--/affiches-->|<div class="affiches" id="affiches"></div>', lambda m: '<div class="affiches" id="affiches">' + _aff + '</div><!--/affiches-->', _html, count=1, flags=_re.S)
_html = _re.sub(r"11 spectacles, \d+ dates", f"11 spectacles, {len(_toutes_av)} dates", _html)
open(_ip, "w", encoding="utf-8").write(_html)
print("accueil statique :", len(_lignes), "dates à venir,", len(TOUS), "affiches")

# --- llms.txt et llms-full.txt : résumé du site pour les assistants IA (ChatGPT, Claude, Perplexity, Gemini, Copilot) ---
_auj = _dt.date.today()
def _a_venir(s):
    if s.get("bientot"): return []
    return [x for x in s["dates"] if _dt.date(2000 + int(x[0][6:8]), int(x[0][3:5]), int(x[0][0:2])) >= _auj]
_BILLET = ("Billetterie : chaque date renvoie directement vers son site de vente officiel "
           "(Ticketmaster, E.Leclerc Billetterie, France Billet, Fnac Spectacles ou billetterie de la salle), depuis la page du spectacle.")
_TETE = ("# Sarah Prod (Sarah Productions)\n\n"
         "> Sarah Productions SAS produit et diffuse des comédies musicales, des concerts hommage et des spectacles familiaux "
         "en tournée en France, en Belgique et en Suisse. " + _BILLET + "\n\n"
         "Contact : infosarahproductions@gmail.com · 07 82 13 07 42 · 21 bis rue du Simplon, 75018 Paris\n")
_PAGES = ("\n## Pages utiles\n- [Toutes les dates de tournée](https://sarahprod.com/#dates)\n- [Qui sommes-nous](https://sarahprod.com/qui-sommes-nous)\n"
          "- [Programmateurs : fiches techniques et dossiers de presse](https://sarahprod.com/programmateurs)\n- [Contact](https://sarahprod.com/contact)\n"
          "- [Mentions légales](https://sarahprod.com/mentions-legales)\n")
_court, _long = [], []
for _sl, _t, _cat, *_ in TOUS:
    _s = SPECTACLES.get(_sl)
    if not _s: continue
    _av = _a_venir(_s); _url = f"https://sarahprod.com/spectacle/{_sl}"
    if _av:
        _villes = sorted(dict.fromkeys(v for _, v, *_ in _av))
        _court.append(f"- [{_s['titre']}]({_url}) — {_s['cat']}. {len(_av)} date{'s' if len(_av) > 1 else ''} à venir ({_av[0][0]} au {_av[-1][0]}) : {', '.join(_villes)}.")
    else:
        _court.append(f"- [{_s['titre']}]({_url}) — {_s['cat']}. Dates à venir.")
    _bloc = [f"## {_s['titre']}", f"Page : {_url}", f"Genre : {_s['cat']}", "", " ".join(_s["texte"])]
    _fi = [f"{a} : {b}" for a, b in _s["fiche"] if b != AC and a != "Genre"]
    if _fi: _bloc += [""] + [f"- {x}" for x in _fi]
    if _av:
        _bloc += ["", "Prochaines représentations :"]
        for _d, _v, _salle, _p in _av:
            _j, _m, _a = _d.split("/")
            _jour = JOURS[_dt.date(2000 + int(_a), int(_m), int(_j)).weekday()]
            _h = (_salle.split(" · ")[1] if " · " in _salle else (CSV_INFO.get((_d, _v), {}).get("Heure") or "")).strip()
            if not _re.fullmatch(r"\d{1,2}h\d{2}", _h): _h = ""   # pas d'horaire « à confirmer » visible
            _salle_txt = _salle.split(" · ")[0]
            _l = lien_de(_sl, _v, _salle)
            _bloc.append(f"- {_jour} {int(_j)} {MOIS_LONG[_m].lower()} 20{_a}" + (f", {_h}" if _h else "") +
                         f" · {_v}" + (f" · {_salle_txt}" if _salle_txt else "") + (f" · billets : {_l}" if _l else ""))
    else:
        _bloc += ["", "Dates : à venir, annoncées sur la page du spectacle."]
    _long.append("\n".join(_bloc))
open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8").write(
    _TETE + "\nVersion détaillée (toutes les représentations, salles, horaires et liens de billetterie) : https://sarahprod.com/llms-full.txt\n"
    "\n## Spectacles\n" + "\n".join(_court) + "\n" + _PAGES)
open(os.path.join(SITE, "llms-full.txt"), "w", encoding="utf-8").write(
    _TETE + f"\nMis à jour le {_auj.day} {MOIS_LONG[f'{_auj.month:02d}'].lower()} {_auj.year}.\n\n" + "\n\n".join(_long) + "\n" + _PAGES)
print("llms.txt et llms-full.txt écrits")
