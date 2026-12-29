"""Génère la page Perspective en français, anglais, allemand et italien à partir d'un seul modèle.

    python3 outils/page_perspective.py

Écrit perspective/index.html (fr), puis perspective/en/, perspective/de/ et perspective/it/index.html.
Modifier les textes ici, jamais dans les pages générées. Hors du français, une image
prend sa version « -en » (captures de l'app en anglais) quand elle existe.
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

RACINE = Path(__file__).resolve().parent.parent
SITE = "https://sommerlabs.ch/perspective/"
LANGUES = {"fr": "Français", "en": "English", "de": "Deutsch", "it": "Italiano"}
# Adresse d'envoi du formulaire « Être prévenu » : un formulaire Brevo par langue (« Perspective
# sortie FR / EN / DE », chacun relié à la liste du même nom). Vide : le formulaire s'affiche mais
# dit qu'il n'est pas encore relié.
FORMULAIRES = {
    "fr": "https://56c2ae79.sibforms.com/serve/MUIFAAg73cISZVQn2BELsp4vQBQjgZQZIU2_VbjW-u3Lgbwq5AKficlsOe6nzVCidRhp8YGiLGLuzaOGq2niCbAiDMXxyESOKM_CmA7SS59WlnrGzv4Ofcy-kxqIbyvai5VbREq5Xv65sXdDkqvWP5Qn6ea2cbrYr9Auqb8AH1H-FXl3McYMF1f20IqjOORBBUJBgXRmQayynlZXig==",
    "en": "https://56c2ae79.sibforms.com/serve/MUIFAHlxK7_XfBM4ygWljFGoSZ1R5UrPOt29RTOyjQUc1i15QkZXUGq7GV_OP6In861BNFw92jd_EW_iUyjmt_iEovuvs2bnkogycNCc8m-pOi0Wwnxs0R_KQfxIU17-5NjksP9HkURhjTxrKFpxvztu8LG1smm4plcpFIGl6ipp8ZkPhD4j1RT_8oTdfm2gBUstLr4Xf7n4npIzhg==",
    "de": "https://56c2ae79.sibforms.com/serve/MUIFAE4MEGaQJ_dmODpewAGksiDnFI23GEkaherAsWE2TiblYuE2btLy3UjbhLZp1WXUMgPRZ3ZjO9cyPDj0dlRvUWC4H-byOzhM4-PLVZ1FztrbVW0S1RCPrIy-T2tzzmfrYjPYNKxoDKkumiMo7M_nKtm1d2U52FdZJ9Lz617Bm86zcF_EwECmt6bMVC_9FvViR7k5nJqYe-dVpg==",
    # Pas encore de formulaire italien chez Brevo : celui de l'anglais, donc un e-mail en anglais (la page le dit).
    "it": "https://56c2ae79.sibforms.com/serve/MUIFAHlxK7_XfBM4ygWljFGoSZ1R5UrPOt29RTOyjQUc1i15QkZXUGq7GV_OP6In861BNFw92jd_EW_iUyjmt_iEovuvs2bnkogycNCc8m-pOi0Wwnxs0R_KQfxIU17-5NjksP9HkURhjTxrKFpxvztu8LG1smm4plcpFIGl6ipp8ZkPhD4j1RT_8oTdfm2gBUstLr4Xf7n4npIzhg==",
}

T = {
    "fr": dict(
        titre="Perspective · le nom de chaque sommet, là où il est · Sommer Labs",
        description="Levez l'iPhone vers les montagnes : Perspective reconnaît le relief et affiche le nom de chaque sommet sur l'image de la caméra. Puis survolez les sommets alentour.",
        og_titre="Perspective · le nom de chaque sommet, là où il est",
        og_description="L'app iPhone qui reconnaît le relief et affiche le nom des sommets sur l'image de la caméra. Bientôt sur l'App Store suisse.",
        pour="pour iPhone",
        h1="Le nom de chaque sommet, là où il est.",
        chapeau="Levez l'iPhone vers les montagnes : Perspective reconnaît le relief et affiche le nom de chaque sommet sur l'image de la caméra. Puis survolez les sommets alentour pour comprendre le paysage.",
        etat="Bientôt sur l'App Store, d'abord en Suisse",
        prevenir="Être prévenu de la sortie",
        sujet="Perspective : prévenez-moi de la sortie",
        voir="Voir les quatre gestes",
        alt_accueil="Écran de Perspective près de Zermatt : le Cervin et ses voisins, chacun avec son nom et son altitude",
        distingue="Ce qui la distingue",
        distingue_sous="Trois raisons de choisir Perspective plutôt qu'une autre app de montagne.",
        f1_titre="Un alignement automatique de pointe",
        f1="Perspective compare en continu les crêtes que filme la caméra au relief en 3D de toute la région, et place chaque nom sur son sommet, même quand la boussole du téléphone n'est pas précise. En cas de doute, l'app affiche « Incertain ».",
        cretes="Lignes de crête",
        f1_alt="Vraie photo prise avec l'iPhone : le Bietschhorn et ses voisins, chacun avec son nom posé sur son sommet par l'alignement automatique",
        f2_titre="Le survol, pour gagner en perspective",
        f2="D'un geste, vous quittez le sol et survolez les sommets alentour. Le paysage devient enfin lisible : quelle crête en cache une autre, où mène chaque vallée, d'où vous regardez.",
        f2_alt="Survol des Alpes : sommets et glaciers vus d'en haut, chacun avec son nom",
        f3_titre="Ce que vous voyez, en orange",
        f3="Depuis l'endroit où vous êtes, certaines pentes sont en vue, d'autres restent cachées derrière une crête. Perspective suit la ligne de vue sur tout le relief alentour et colore en orange chaque pente que vous voyez vraiment. D'en haut, vous comprenez d'un coup pourquoi tel sommet est visible et tel autre non.",
        f3_alt="Le Cervin vu d'en haut : les pentes visibles depuis l'endroit où l'on est sont colorées en orange",
        coupe_aria="Coupe du relief : depuis l'endroit où vous êtes, les pentes en vue sont en orange ; la vallée derrière la crête est cachée",
        c_point="Vous êtes ici", c_face="Sommet en face", c_vue="en vue : orange", c_cache="caché derrière la crête", c_rasante="ligne de vue rasante",
        l_vue="visible d'où vous êtes", l_cache="caché par le relief",
        rien="Pas de publicité, pas de compte à créer. Rien ne quitte votre téléphone sans votre accord.",
        gestes="Quatre gestes",
        gestes_sous="Sur le terrain, ou depuis le canapé pour préparer une course.",
        g1="1 · Lever le téléphone", g1_titre="Les noms, en direct sur l'image",
        g1_texte="Visez les montagnes avec la caméra : l'app reconnaît le relief et affiche chaque nom, avec son altitude, au-dessus du bon sommet.",
        g1_alt="Depuis le Gurten : les sommets des Alpes bernoises, chacun avec son nom au-dessus de l'horizon",
        g2="2 · Prendre une photo", g2_titre="Vos photos, avec le nom des sommets",
        g2_texte="Prenez une photo, ou choisissez-en une de vos sorties en montagne. L'app utilise le lieu enregistré avec la photo et ajoute le nom des sommets. Il ne reste qu'à la garder ou à la partager.",
        g2_alt="Depuis le Chasseral : la chaîne des Alpes au-delà du Plateau, avec le nom des sommets",
        g3="3 · Monter", g3_titre="Du sol au survol",
        g3_texte="Faites glisser le curseur au bord de l'écran : la vue quitte le sol et s'élève, jusqu'à survoler le paysage.",
        g3_essai="Essayez vous-même : faites glisser le curseur.",
        t_sol="Sol", t_haut="Survol", demo_aria="Hauteur de la vue",
        demo_alt="L'écran de Perspective à côté du Cervin, de la vue depuis le sol jusqu'au survol",
        g4="4 · Explorer", g4_titre="Le tour d'un sommet",
        g4_texte="Touchez un sommet, puis « En faire le tour » : vous volez jusqu'à lui et vous tournez autour. Avec « + Voisins », le vol continue vers les sommets d'à côté. Vous pouvez partager le vol en vidéo.",
        lumiere="Choisissez l'heure",
        lumiere_sous="Faites glisser le soleil pour voir les ombres et les couleurs du matin, de midi ou du soir. Pendant un vol, touchez l'horloge pour voir passer toute une journée.",
        lum1="Peu après le lever du soleil",
        lum2="À midi et demi",
        lum3="En fin d'après-midi",
        lumiere_alt="Le Cervin, avec son nom",
        g4_alt="Vol vers la Jungfrau, au-dessus de l'Eiger et du Mönch",
        dispo="Disponibilité",
        dispo_texte="Pour iPhone, en français, allemand, italien et anglais. D'abord sur l'App Store suisse.",
        dispo_note="Un seul e-mail, le jour de la sortie. Désinscription en un clic.",
        f_label="Votre adresse e-mail",
        f_exemple="prenom@exemple.ch",
        f_bouton="Me prévenir",
        f_ok="Merci ! Un e-mail vient de partir : ouvrez-le et confirmez votre adresse avec le bouton qu'il contient.",
        confirme="Adresse confirmée, merci ! Vous recevrez un seul e-mail, le jour de la sortie.",
        f_erreur="L'envoi n'a pas abouti. Réessayez dans un instant, ou écrivez à contact@sommerlabs.ch.",
        f_apercu="Aperçu : ce formulaire n'est pas encore relié au service d'envoi.",
        q1="Où marche-t-elle ?", r1="Dans les Alpes et dans les grandes montagnes du monde.",
        q2="Faut-il du réseau ?", r2="Pas dans les Alpes, leur relief est déjà dans l'app. Ailleurs, oui. Avec du réseau, l'image est aussi plus détaillée.",
        q3="Un sommet mal placé ?", r3="Dans l'app, ouvrez l'aide puis « Nous écrire », ou écrivez à {mail}.",
        src_relief="Images de l'app : relief", src_noms="noms", src_satellite="images satellite",
        pied="© 2026 Sommer Labs · Berne",
        confidentialite="Confidentialité", confidentialite_ancre="",
    ),
    "en": dict(
        titre="Perspective · every peak's name, right where it stands · Sommer Labs",
        description="Raise your iPhone towards the mountains: Perspective recognises the terrain and shows the name of each peak on the camera image. Then fly over the surrounding peaks.",
        og_titre="Perspective · every peak's name, right where it stands",
        og_description="The iPhone app that recognises the terrain and shows the names of the peaks on the camera image. Coming soon to the Swiss App Store.",
        pour="for iPhone",
        h1="Every peak's name, right where it stands.",
        chapeau="Raise your iPhone towards the mountains: Perspective recognises the terrain and shows the name of each peak on the camera image. Then fly over the surrounding peaks to make sense of the landscape.",
        etat="Coming soon to the App Store, first in Switzerland",
        prevenir="Notify me at launch",
        sujet="Perspective: please let me know when it launches",
        voir="See the four gestures",
        alt_accueil="Perspective near Zermatt: the Matterhorn and its neighbours, each with its name and elevation",
        distingue="What sets it apart",
        distingue_sous="Three reasons to choose Perspective over other mountain apps.",
        f1_titre="State-of-the-art automatic alignment",
        f1="Perspective continuously matches the ridges the camera sees against a 3D model of the whole region's terrain, and places each name on its summit, even when the phone's compass isn't accurate. If the app isn't sure, it says “Uncertain”.",
        cretes="Ridge lines",
        f1_alt="A real iPhone photo: the Bietschhorn and its neighbours, each name placed on its summit by the automatic alignment",
        f2_titre="Take off for a new perspective",
        f2="With one gesture you leave the ground and fly over the surrounding peaks. At last the landscape makes sense: which ridge hides which, where each valley leads, where you are looking from.",
        f2_alt="Flying over the Alps: peaks and glaciers seen from above, each with its name",
        f3_titre="What you can see, in orange",
        f3="From where you stand, some slopes are in view and others are hidden behind a ridge. Perspective traces the line of sight across all the surrounding terrain and colours every slope you can actually see in orange. From above, you understand at a glance why one peak is visible and another is not.",
        f3_alt="The Matterhorn seen from above: the slopes visible from where you stand are coloured orange",
        coupe_aria="Cross-section of the terrain: from where you stand, the slopes in view are orange; the valley behind the ridge is hidden",
        c_point="You are here", c_face="Peak opposite", c_vue="in view: orange", c_cache="hidden behind the ridge", c_rasante="grazing line of sight",
        l_vue="visible from where you are", l_cache="hidden by the terrain",
        rien="No ads, no account. Nothing leaves your phone unless you choose to send it.",
        gestes="Four gestures",
        gestes_sous="Out in the mountains, or on the sofa planning your next hike.",
        g1="1 · Raise the phone", g1_titre="The names, live on the image",
        g1_texte="Point the camera at the mountains: the app recognises the terrain and shows each name, with its elevation, above the right summit.",
        g1_alt="From the Gurten: the peaks of the Bernese Alps, each with its name above the horizon",
        g2="2 · Take a photo", g2_titre="Your photos, with the names of the peaks",
        g2_texte="Take a photo, or pick one from a day in the mountains. The app uses the location saved with the photo and adds the names of the peaks, ready to keep or share.",
        g2_alt="From the Chasseral: the chain of the Alps beyond the Swiss plateau, with the names of the peaks",
        g3="3 · Rise", g3_titre="From the ground to the sky",
        g3_texte="Drag the slider at the edge of the screen: the view lifts off the ground and climbs until you are flying over the landscape.",
        g3_essai="Try it yourself: drag the slider.",
        t_sol="Ground", t_haut="Overhead", demo_aria="Height of the view",
        demo_alt="Perspective next to the Matterhorn, from the view on the ground up to flying overhead",
        g4="4 · Explore", g4_titre="Fly around a summit",
        g4_texte="Tap a peak, then “Fly around”: you fly to it and circle it. With “+ Neighbours”, you go on to the peaks next to it. You can share the flight as a video.",
        lumiere="Choose the time of day",
        lumiere_sous="Slide the sun to see the shadows and colours of the morning, midday or evening. During a flight, tap the clock to watch a whole day go by.",
        lum1="Just after sunrise",
        lum2="Half past twelve",
        lum3="Late afternoon",
        lumiere_alt="The Matterhorn, with its name",
        g4_alt="Flight towards the Jungfrau, over the Eiger and the Mönch",
        dispo="Availability",
        dispo_texte="For iPhone, in English, French, German and Italian. First on the Swiss App Store.",
        dispo_note="One email, on launch day. Unsubscribe in one click.",
        f_label="Your email address",
        f_exemple="name@example.com",
        f_bouton="Notify me",
        f_ok="Thank you! We've just sent you an email: open it and confirm your address with the button inside.",
        confirme="Address confirmed, thank you! You will get a single email, on launch day.",
        f_erreur="That didn't go through. Please try again in a moment, or write to contact@sommerlabs.ch.",
        f_apercu="Preview: this form is not connected to the mailing service yet.",
        q1="Where does it work?", r1="In the Alps and in the world's great mountain ranges.",
        q2="Does it need an internet connection?", r2="Not in the Alps, their terrain is already in the app. Elsewhere, yes. With a connection, the picture is also more detailed.",
        q3="A peak in the wrong place?", r3="In the app, open Help, then “Write to us”, or write to {mail}.",
        src_relief="App pictures: relief", src_noms="names", src_satellite="satellite images",
        pied="© 2026 Sommer Labs · Bern",
        confidentialite="Privacy", confidentialite_ancre="#en",
    ),
    "de": dict(
        titre="Perspective · der Name jedes Gipfels, genau dort, wo er steht · Sommer Labs",
        description="Halten Sie das iPhone in Richtung Berge: Perspective erkennt das Gelände und zeigt den Namen jedes Gipfels im Kamerabild. Dann überfliegen Sie die Gipfel ringsum.",
        og_titre="Perspective · der Name jedes Gipfels, genau dort, wo er steht",
        og_description="Die iPhone-App, die das Gelände erkennt und die Namen der Gipfel im Kamerabild zeigt. Bald im Schweizer App Store.",
        pour="für iPhone",
        h1="Der Name jedes Gipfels, genau dort, wo er steht.",
        chapeau="Halten Sie das iPhone in Richtung Berge: Perspective erkennt das Gelände und zeigt den Namen jedes Gipfels im Kamerabild. Dann überfliegen Sie die Gipfel ringsum und verstehen die Landschaft.",
        etat="Bald im App Store, zuerst in der Schweiz",
        prevenir="Zum Start benachrichtigen",
        sujet="Perspective: Bitte beim Start benachrichtigen",
        voir="Die vier Gesten ansehen",
        alt_accueil="Perspective bei Zermatt: das Matterhorn und seine Nachbarn, jeder mit Name und Höhe",
        distingue="Was sie auszeichnet",
        distingue_sous="Drei Gründe, Perspective einer anderen Berg-App vorzuziehen.",
        f1_titre="Modernste automatische Ausrichtung",
        f1="Perspective vergleicht laufend die Grate im Kamerabild mit dem 3D-Gelände der ganzen Region und setzt jeden Namen auf seinen Gipfel, auch wenn der Kompass des Telefons ungenau ist. Im Zweifel zeigt die App «Unsicher» an.",
        cretes="Gratlinien",
        f1_alt="Ein echtes iPhone-Foto: das Bietschhorn und seine Nachbarn, jeder Name von der automatischen Ausrichtung auf seinen Gipfel gesetzt",
        f2_titre="Abheben für mehr Perspektive",
        f2="Mit einer Geste heben Sie ab und überfliegen die Gipfel ringsum. So verstehen Sie die Landschaft endlich: welcher Grat welchen verdeckt, wohin jedes Tal führt, von wo aus Sie schauen.",
        f2_alt="Überflug der Alpen: Gipfel und Gletscher von oben, jeder mit seinem Namen",
        f3_titre="Was Sie sehen, in Orange",
        f3="Von Ihrem Standort aus sind manche Hänge sichtbar, andere bleiben hinter einem Grat verborgen. Perspective verfolgt die Sichtlinie über das ganze umliegende Gelände und färbt jeden Hang, den Sie tatsächlich sehen, orange ein. Von oben verstehen Sie auf einen Blick, warum ein Gipfel sichtbar ist und ein anderer nicht.",
        f3_alt="Das Matterhorn von oben: die vom Standort aus sichtbaren Hänge sind orange gefärbt",
        coupe_aria="Geländeschnitt: von Ihrem Standort aus sind die sichtbaren Hänge orange; das Tal hinter dem Grat ist verdeckt",
        c_point="Sie sind hier", c_face="Gipfel gegenüber", c_vue="sichtbar: orange", c_cache="verdeckt hinter dem Grat", c_rasante="streifende Sichtlinie",
        l_vue="sichtbar von Ihrem Standort", l_cache="vom Gelände verdeckt",
        rien="Nichts, was ablenkt: keine Werbung, kein Konto. Nichts verlässt Ihr Telefon ohne Ihre Zustimmung.",
        gestes="Vier Gesten",
        gestes_sous="Unterwegs in den Bergen oder vom Sofa aus, um eine Tour vorzubereiten.",
        g1="1 · Telefon heben", g1_titre="Die Namen, live im Kamerabild",
        g1_texte="Richten Sie die Kamera auf die Berge: Die App erkennt das Gelände und zeigt jeden Namen mit seiner Höhe über dem richtigen Gipfel.",
        g1_alt="Vom Gurten aus: die Gipfel der Berner Alpen, jeder mit seinem Namen über dem Horizont",
        g2="2 · Foto aufnehmen", g2_titre="Ihre Fotos, mit den Gipfelnamen",
        g2_texte="Nehmen Sie ein Foto auf oder wählen Sie eines von einer Bergtour. Die App nutzt den Ort, der mit dem Foto gespeichert ist, und fügt die Gipfelnamen hinzu: bereit zum Aufbewahren oder Teilen.",
        g2_alt="Vom Chasseral aus: die Alpenkette jenseits des Mittellands, mit den Gipfelnamen",
        g3="3 · Aufsteigen", g3_titre="Vom Boden in die Luft",
        g3_texte="Schieben Sie den Regler am Bildschirmrand: Die Ansicht hebt vom Boden ab und steigt, bis Sie über die Landschaft fliegen.",
        g3_essai="Probieren Sie es aus: Ziehen Sie den Regler.",
        t_sol="Boden", t_haut="Überflug", demo_aria="Höhe der Ansicht",
        demo_alt="Perspective neben dem Matterhorn, von der Ansicht am Boden bis zum Überflug",
        g4="4 · Erkunden", g4_titre="Rund um einen Gipfel",
        g4_texte="Tippen Sie auf einen Gipfel, dann auf «Rundflug»: Sie fliegen hin und einmal um ihn herum. Mit «+ Nachbarn» geht der Flug weiter zu den Gipfeln nebenan. Den Flug können Sie als Video teilen.",
        lumiere="Wählen Sie die Tageszeit",
        lumiere_sous="Verschieben Sie die Sonne und sehen Sie Schatten und Farben am Morgen, am Mittag oder am Abend. Tippen Sie während eines Flugs auf die Uhr, um einen ganzen Tag vorbeiziehen zu sehen.",
        lum1="Kurz nach Sonnenaufgang",
        lum2="Um halb eins",
        lum3="Am späten Nachmittag",
        lumiere_alt="Das Matterhorn, mit seinem Namen",
        g4_alt="Flug zur Jungfrau, über Eiger und Mönch",
        dispo="Verfügbarkeit",
        dispo_texte="Für iPhone, auf Deutsch, Französisch, Italienisch und Englisch. Zuerst im Schweizer App Store.",
        dispo_note="Eine einzige E-Mail, am Tag des Starts. Abmelden mit einem Klick.",
        f_label="Ihre E-Mail-Adresse",
        f_exemple="name@beispiel.ch",
        f_bouton="Benachrichtigen",
        f_ok="Danke! Wir haben Ihnen eben eine E-Mail geschickt: Öffnen Sie sie und bestätigen Sie Ihre Adresse mit der Schaltfläche darin.",
        confirme="Adresse bestätigt, danke! Sie erhalten eine einzige E-Mail, am Tag des Starts.",
        f_erreur="Das hat nicht geklappt. Versuchen Sie es gleich noch einmal oder schreiben Sie an contact@sommerlabs.ch.",
        f_apercu="Vorschau: Dieses Formular ist noch nicht mit dem Versanddienst verbunden.",
        q1="Wo funktioniert sie?", r1="In den Alpen und in den grossen Gebirgen der Welt.",
        q2="Braucht sie eine Internetverbindung?", r2="In den Alpen nicht, ihr Gelände ist schon in der App. Anderswo ja. Mit Internet ist das Bild auch detaillierter.",
        q3="Ein Gipfel am falschen Ort?", r3="Öffnen Sie in der App die Hilfe, dann «Schreib uns», oder schreiben Sie an {mail}.",
        src_relief="Bilder der App: Relief", src_noms="Namen", src_satellite="Satellitenbilder",
        pied="© 2026 Sommer Labs · Bern",
        confidentialite="Datenschutz", confidentialite_ancre="#de",
    ),
    "it": dict(
        titre="Perspective · il nome di ogni vetta, proprio dove si trova · Sommer Labs",
        description="Sollevi l'iPhone verso le montagne: Perspective riconosce il rilievo e mostra il nome di ogni vetta sull'immagine della fotocamera. Poi sorvoli le cime tutt'intorno.",
        og_titre="Perspective · il nome di ogni vetta, proprio dove si trova",
        og_description="L'app per iPhone che riconosce il rilievo e mostra i nomi delle vette sull'immagine della fotocamera. Presto sull'App Store svizzero.",
        pour="per iPhone",
        h1="Il nome di ogni vetta, proprio dove si trova.",
        chapeau="Sollevi l'iPhone verso le montagne: Perspective riconosce il rilievo e mostra il nome di ogni vetta sull'immagine della fotocamera. Poi sorvoli le cime tutt'intorno per capire il paesaggio.",
        etat="Presto sull'App Store, prima in Svizzera",
        prevenir="Avvisami al lancio",
        sujet="Perspective: avvisatemi al lancio",
        voir="Scopra i quattro gesti",
        alt_accueil="Perspective vicino a Zermatt: il Cervino e le vette vicine, ognuna con nome e altitudine",
        distingue="Che cosa la distingue",
        distingue_sous="Tre motivi per scegliere Perspective tra le app di montagna.",
        f1_titre="Un allineamento automatico all'avanguardia",
        f1="Perspective confronta di continuo le creste inquadrate dalla fotocamera con il rilievo in 3D di tutta la regione e mette ogni nome sulla sua vetta, anche quando la bussola del telefono non è precisa. In caso di dubbio, l'app mostra «Incerto».",
        cretes="Linee di cresta",
        f1_alt="Una vera foto scattata con l'iPhone: il Bietschhorn e le vette vicine, ogni nome messo sulla sua vetta dall'allineamento automatico",
        f2_titre="Il sorvolo, per cambiare prospettiva",
        f2="Con un gesto si stacca da terra e sorvola le cime tutt'intorno. Il paesaggio diventa finalmente chiaro: quale cresta ne nasconde un'altra, dove porta ogni valle, da dove sta guardando.",
        f2_alt="Sorvolo delle Alpi: vette e ghiacciai visti dall'alto, ognuno con il suo nome",
        f3_titre="Quello che vede, in arancione",
        f3="Dal punto in cui si trova, alcuni versanti sono in vista, altri restano nascosti dietro una cresta. Perspective segue la linea di vista su tutto il rilievo circostante e colora di arancione ogni versante che vede davvero. Dall'alto capisce a colpo d'occhio perché una vetta è visibile e un'altra no.",
        f3_alt="Il Cervino visto dall'alto: i versanti visibili da dove si trova sono colorati di arancione",
        coupe_aria="Sezione del rilievo: dal punto in cui si trova, i versanti in vista sono in arancione; la valle dietro la cresta è nascosta",
        c_point="Lei è qui", c_face="Vetta di fronte", c_vue="in vista: arancione", c_cache="nascosto dietro la cresta", c_rasante="linea di vista radente",
        l_vue="visibile da dove si trova", l_cache="nascosto dal rilievo",
        rien="Nessuna pubblicità, nessun account da creare. Nulla lascia il Suo telefono senza il Suo consenso.",
        gestes="Quattro gesti",
        gestes_sous="In montagna, o dal divano per preparare un'escursione.",
        g1="1 · Sollevare il telefono", g1_titre="I nomi, dal vivo sull'immagine",
        g1_texte="Inquadri le montagne con la fotocamera: l'app riconosce il rilievo e mostra ogni nome, con l'altitudine, sopra la vetta giusta.",
        g1_alt="Dal Gurten: le vette delle Alpi bernesi, ognuna con il suo nome sopra l'orizzonte",
        g2="2 · Scattare una foto", g2_titre="Le Sue foto, con i nomi delle vette",
        g2_texte="Scatti una foto o ne scelga una delle Sue gite in montagna. L'app usa il luogo salvato con la foto e aggiunge i nomi delle vette: è pronta da conservare o condividere.",
        g2_alt="Dallo Chasseral: la catena delle Alpi oltre l'Altopiano svizzero, con i nomi delle vette",
        g3="3 · Salire", g3_titre="Da terra al sorvolo",
        g3_texte="Trascini il cursore sul bordo dello schermo: la vista si stacca da terra e sale, fino a sorvolare il paesaggio.",
        g3_essai="Provi Lei: trascini il cursore.",
        t_sol="Suolo", t_haut="Sorvolo", demo_aria="Altezza della vista",
        demo_alt="Perspective accanto al Cervino, dalla vista da terra fino al sorvolo",
        g4="4 · Esplorare", g4_titre="Il giro di una vetta",
        g4_texte="Tocchi una vetta, poi «Vola intorno»: la raggiunge in volo e ci gira intorno. Con «+ Vicine» il volo prosegue verso le vette accanto. Può condividere il volo come video.",
        lumiere="Scelga l'ora",
        lumiere_sous="Trascini il sole per vedere le ombre e i colori del mattino, di mezzogiorno o della sera. Durante un volo, tocchi l'orologio per veder passare un'intera giornata.",
        lum1="Poco dopo l'alba",
        lum2="A mezzogiorno e mezzo",
        lum3="Nel tardo pomeriggio",
        lumiere_alt="Il Cervino, con il suo nome",
        g4_alt="Volo verso la Jungfrau, sopra l'Eiger e il Mönch",
        dispo="Disponibilità",
        dispo_texte="Per iPhone, in italiano, francese, tedesco e inglese. Prima sull'App Store svizzero.",
        dispo_note="Una sola e-mail, il giorno del lancio, per ora in inglese. Disiscrizione con un clic.",
        f_label="Il Suo indirizzo e-mail",
        f_exemple="nome@esempio.ch",
        f_bouton="Avvisami",
        f_ok="Grazie! Le abbiamo appena inviato un'e-mail (in inglese): la apra e confermi il Suo indirizzo con il pulsante che contiene.",
        confirme="Indirizzo confermato, grazie! Riceverà una sola e-mail, il giorno del lancio.",
        f_erreur="L'invio non è riuscito. Riprovi tra un momento o scriva a contact@sommerlabs.ch.",
        f_apercu="Anteprima: questo modulo non è ancora collegato al servizio di invio.",
        q1="Dove funziona?", r1="Nelle Alpi e nelle grandi montagne del mondo.",
        q2="Serve una connessione a Internet?", r2="Nelle Alpi no: il loro rilievo è già nell'app. Altrove sì. Con la connessione, l'immagine è anche più dettagliata.",
        q3="Una vetta al posto sbagliato?", r3="Nell'app apra l'aiuto, poi «Scrivici», o scriva a {mail}.",
        pied="© 2026 Sommer Labs · Berna",
        src_relief="Immagini dell'app: rilievo", src_noms="nomi", src_satellite="immagini satellitari",
        confidentialite="Privacy", confidentialite_ancre="#it",
    ),
}

MODELE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
{alternates}
<link rel="icon" href="{b}images/perspective-icone-256.png">
<link rel="apple-touch-icon" href="{b}images/perspective-icone-180.png">
<meta property="og:title" content="{og_titre}">
<meta property="og:description" content="{og_description}">
<meta property="og:image" content="{site}images/{img_survol}">
<meta property="og:type" content="website">
<link rel="stylesheet" href="{b}perspective.css">
</head>
<body>
<!-- Page générée par outils/page_perspective.py : modifier les textes là-bas. -->
<p class="confirme" role="status" hidden>{confirme}</p>
<div class="ciel">
  <header class="haut">
    <a class="logo" href="{b}../">Sommer<span>Labs</span></a>
    <nav class="langues">{langues}</nav>
  </header>
  <section class="bande" style="padding-top:24px">
    <div class="large hero">
      <div>
        <div class="nom"><img src="{b}images/perspective-icone-256.png" alt=""><b>Perspective</b><span class="pastille">{pour}</span></div>
        <h1>{h1}</h1>
        <p class="chapeau">{chapeau}</p>
        <span class="etat"><i></i>{etat}</span>
        <div class="boutons">
          <a class="bouton" href="#prevenir">{prevenir}</a>
          <a class="bouton clair" href="#gestes">{voir}</a>
        </div>
      </div>
      <div class="tel"><img src="{b}images/{img_accueil}" width="600" height="1219" alt="{alt_accueil}"></div>
    </div>
  </section>
</div>

<main>
<section class="bande">
  <div class="large">
    <h2>{distingue}</h2>
    <p class="sous">{distingue_sous}</p>
    <div class="forces">
      <article class="force">
        <div class="vue">
          <img src="{b}images/{img_alignement}" width="900" height="612" loading="lazy" alt="{f1_alt}">
          <img class="cretes" src="{b}images/{img_cretes}" width="900" height="612" loading="lazy" alt="">
          <button class="cretes-bouton" type="button" aria-pressed="false"><svg viewBox="0 0 20 12" width="20" height="12" aria-hidden="true"><path d="M1 11 6 4l3 3 4-6 6 10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>{cretes}</button>
        </div>
        <h3>{f1_titre}</h3>
        <p>{f1}</p>
      </article>
      <article class="force">
        <div class="vue"><img src="{b}images/{img_survol}" width="900" height="612" loading="lazy" alt="{f2_alt}"></div>
        <h3>{f2_titre}</h3>
        <p>{f2}</p>
      </article>
      <article class="force zone">
        <div class="zone-texte">
          <h3>{f3_titre}</h3>
          <p>{f3}</p>
          <svg class="coupe" viewBox="0 0 600 262" role="img" aria-label="{coupe_aria}">
            <defs>
              <pattern id="hachures" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                <rect class="hachure-fond" width="7" height="7"/><line class="hachure" x1="0" y1="0" x2="0" y2="7" stroke-width="2.4"/>
              </pattern>
            </defs>
            <path class="relief" d="M0,176 L70,104 L190,213 L230,208 L280,146 L330,198 L370,208 L520,48 L600,138 L600,262 L0,262 Z"/>
            <path d="M280,146 L401,175 L370,208 L330,198 Z" fill="url(#hachures)"/>
            <g class="rayon" stroke-width="1.2">
              <line x1="70" y1="96" x2="150" y2="177"/>
              <line x1="70" y1="96" x2="215" y2="210"/>
              <line x1="70" y1="96" x2="262" y2="168"/>
              <line x1="70" y1="96" x2="460" y2="112"/>
              <line x1="70" y1="96" x2="520" y2="48"/>
            </g>
            <line class="rasante" x1="70" y1="96" x2="401" y2="175" stroke-width="1.6" stroke-dasharray="5 4"/>
            <path class="en-vue" d="M70,104 L190,213 L230,208 L280,146" fill="none" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
            <path class="en-vue" d="M401,175 L520,48" fill="none" stroke-width="7" stroke-linecap="round"/>
            <path class="cache" d="M280,146 L330,198 L370,208 L401,175" fill="none" stroke-width="3" stroke-linejoin="round"/>
            <path class="cache" d="M520,48 L600,138" fill="none" stroke-width="3"/>
            <circle cx="70" cy="96" r="7" fill="#2f7cf6" stroke="#fff" stroke-width="3"/>
            <text class="t-fort" x="70" y="72" text-anchor="middle">{c_point}</text>
            <text class="t-fort" x="596" y="28" text-anchor="end">{c_face}</text>
            <text class="t-orange" x="446" y="90" text-anchor="end">{c_vue}</text>
            <text class="t-orange" x="24" y="244">{c_vue}</text>
            <text class="t-doux" x="384" y="248" text-anchor="middle">{c_cache}</text>
            <text class="t-vue" transform="translate(168,114) rotate(13.4)">{c_rasante}</text>
          </svg>
        </div>
        <div class="vue zone-vue">
          <img src="{b}images/{img_zone}" width="700" height="951" loading="lazy" alt="{f3_alt}">
          <span class="legende"><span><i></i>{l_vue}</span><span><i class="cache"></i>{l_cache}</span></span>
        </div>
      </article>
    </div>
    <p class="rien">{rien}</p>
  </div>
</section>

<section class="bande" id="gestes" style="padding-top:0">
  <div class="large">
    <h2>{gestes}</h2>
    <p class="sous">{gestes_sous}</p>

    <div class="parcours">
      <div>
        <p class="geste">{g1}</p>
        <h3>{g1_titre}</h3>
        <p>{g1_texte}</p>
      </div>
      <div class="tel-col petit"><div class="tel"><img src="{b}images/{img_camera}" width="600" height="1219" loading="lazy" alt="{g1_alt}"></div></div>
    </div>

    <div class="parcours">
      <div>
        <p class="geste">{g2}</p>
        <h3>{g2_titre}</h3>
        <p>{g2_texte}</p>
      </div>
      <div class="tel-col petit"><div class="tel"><img src="{b}images/{img_photo}" width="600" height="1219" loading="lazy" alt="{g2_alt}"></div></div>
    </div>

    <div class="parcours">
      <div>
        <p class="geste">{g3}</p>
        <h3>{g3_titre}</h3>
        <p>{g3_texte}</p>
        <p class="essai">{g3_essai}</p>
      </div>
      <div class="tel-col petit">
        <div class="demo" data-base="{b}images/" data-images="{demo_images}">
          <div class="tel demo-ecran" role="img" aria-label="{demo_alt}"><img src="{b}images/{demo_premiere}" width="600" height="1219" alt=""></div>
          <div class="demo-glissiere" role="slider" tabindex="0" aria-label="{demo_aria}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-valuetext="{t_sol}" data-sol="{t_sol}" data-haut="{t_haut}">
            <span class="demo-fin">{t_haut}</span>
            <span class="demo-piste"><span class="demo-plein"></span><span class="demo-poignee"></span></span>
            <span class="demo-fin">{t_sol}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="parcours">
      <div>
        <p class="geste">{g4}</p>
        <h3>{g4_titre}</h3>
        <p>{g4_texte}</p>
      </div>
      <div class="tel-col petit"><div class="tel"><video src="{b}images/{film_explorer}" poster="{b}images/{img_explorer_affiche}" width="600" height="1174" autoplay muted loop playsinline preload="metadata" aria-label="{g4_alt}"></video></div></div>
    </div>
  </div>
</section>

<section class="bande lumiere-fond" id="lumiere">
  <div class="large">
    <h2>{lumiere}</h2>
    <p class="sous">{lumiere_sous}</p>
    <div class="heures">
      <figure><div class="tel"><img src="{b}images/{img_matin}" width="600" height="1219" loading="lazy" alt="{lumiere_alt}"></div><figcaption>{lum1}</figcaption></figure>
      <figure><div class="tel"><img src="{b}images/{img_midi}" width="600" height="1219" loading="lazy" alt="{lumiere_alt}"></div><figcaption>{lum2}</figcaption></figure>
      <figure><div class="tel"><img src="{b}images/{img_soir}" width="600" height="1219" loading="lazy" alt="{lumiere_alt}"></div><figcaption>{lum3}</figcaption></figure>
    </div>
  </div>
</section>

<section class="bande dispo-fond">
  <div class="large dispo">
    <div>
      <h2>{dispo}</h2>
      <p>{dispo_texte}</p>
      <form class="inscription" id="prevenir" method="post"{action} data-ok="{f_ok}" data-erreur="{f_erreur}" data-apercu="{f_apercu}">
        <label for="courriel">{f_label}</label>
        <div class="champ">
          <input type="email" id="courriel" name="EMAIL" required autocomplete="email" inputmode="email" placeholder="{f_exemple}">
          <button class="bouton" type="submit">{f_bouton}</button>
        </div>
        <input class="piege" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
        <input type="hidden" name="locale" value="{lang}">
        <input type="hidden" name="html_type" value="simple">
        <p class="note">{dispo_note} <a href="{b}confidentialite.html{confidentialite_ancre}">{confidentialite}</a></p>
        <p class="statut" role="status" hidden></p>
      </form>
    </div>
    <dl class="faq">
      <dt>{q1}</dt><dd>{r1}</dd>
      <dt>{q2}</dt><dd>{r2}</dd>
      <dt>{q3}</dt><dd>{r3}</dd>
    </dl>
  </div>
</section>
</main>

<footer class="pied">
  <span>{pied}</span>
  <a href="{b}confidentialite.html{confidentialite_ancre}">{confidentialite}</a>
  <a href="mailto:contact@sommerlabs.ch">contact@sommerlabs.ch</a>
  <span class="sources">{src_relief} © <a href="https://mapterhorn.com/attribution">Mapterhorn</a> · {src_noms} © <a href="https://www.geonames.org">GeoNames</a> (CC BY 4.0), swisstopo · {src_satellite} © <a href="https://www.swisstopo.admin.ch">swisstopo</a>, © <a href="https://geoservices.ign.fr">IGN</a>, <a href="https://s2maps.eu">Sentinel-2 cloudless</a> by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 &amp; 2017, CC BY 4.0)</span>
</footer>
<script>
  // « Être prévenu » : le bouton du haut descend au formulaire et place le curseur dans le champ
  const formulaire = document.getElementById('prevenir');
  document.querySelector('a[href="#prevenir"]').addEventListener('click', () => setTimeout(() => formulaire.elements.EMAIL.focus({{ preventScroll: true }}), 500));
  formulaire.addEventListener('submit', async e => {{
    e.preventDefault();
    const statut = formulaire.querySelector('.statut'), bouton = formulaire.querySelector('button');
    if (formulaire.elements.email_address_check.value) return;
    statut.hidden = false;
    if (!formulaire.getAttribute('action')) {{ statut.textContent = formulaire.dataset.apercu; return; }}
    bouton.disabled = true;
    try {{
      const r = await fetch(formulaire.action, {{ method: 'POST', body: new FormData(formulaire) }});
      const reponse = await r.json().catch(() => ({{}}));
      if (!r.ok || reponse.success === false) throw new Error(r.status);
      statut.textContent = formulaire.dataset.ok;
      formulaire.classList.add('envoye');
    }} catch (_) {{
      statut.textContent = formulaire.dataset.erreur;
      bouton.disabled = false;
    }}
  }});
  // Retour du lien de confirmation de l'e-mail : bandeau « Adresse confirmée »
  if (/[?&]confirme\\b/.test(location.search)) document.querySelector('.confirme').hidden = false;
  // Bouton « Lignes de crête » : montre par-dessus la photo les crêtes du relief 3D que l'alignement a posées
  document.querySelectorAll('.cretes-bouton').forEach(b => b.addEventListener('click', () => {{
    const oui = b.getAttribute('aria-pressed') !== 'true';
    b.setAttribute('aria-pressed', oui);
    b.closest('.vue').classList.toggle('avec-cretes', oui);
  }}));
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Pas de film en boucle pour qui a demandé moins d'animations
  if (calme) document.querySelectorAll('video[autoplay]').forEach(v => {{ v.removeAttribute('autoplay'); v.pause(); v.controls = true; }});
  // Démo « Du sol au survol » : le curseur fait défiler des captures de l'app prises à différentes hauteurs,
  // en fondu de l'une à l'autre, comme le curseur de hauteur de l'app.
  const demo = document.querySelector('.demo');
  if (demo) {{
    const ecran = demo.querySelector('.demo-ecran'), glissiere = demo.querySelector('.demo-glissiere');
    const piste = demo.querySelector('.demo-piste'), poignee = demo.querySelector('.demo-poignee'), plein = demo.querySelector('.demo-plein');
    const noms = demo.dataset.images.split(' '), images = [ecran.querySelector('img')];
    let valeur = 0, charge = false, touche = false;
    const montrer = v => {{
      valeur = Math.min(1, Math.max(0, v));
      // Fondu court au milieu de chaque intervalle : la plupart du temps, une seule capture nette à l'écran.
      const x = valeur * (images.length - 1), i = Math.floor(x), f = Math.min(1, Math.max(0, (x - i - 0.3) / 0.4));
      images.forEach((im, k) => {{ im.style.opacity = k === i ? 1 : k === i + 1 ? f : 0; }});
      poignee.style.bottom = plein.style.height = (valeur * 100) + '%';
      glissiere.setAttribute('aria-valuenow', Math.round(valeur * 100));
      glissiere.setAttribute('aria-valuetext', valeur < 0.05 ? glissiere.dataset.sol : valeur > 0.95 ? glissiere.dataset.haut : Math.round(valeur * 100) + ' %');
    }};
    const charger = () => {{
      if (charge) return Promise.resolve();
      charge = true;
      return Promise.all(noms.slice(1).map(n => new Promise(ok => {{
        const im = new Image(); im.alt = ''; im.onload = im.onerror = ok; im.src = demo.dataset.base + n;
        im.style.opacity = 0; ecran.appendChild(im); images.push(im);
      }}))).then(() => montrer(valeur));
    }};
    const depuis = e => {{ const r = piste.getBoundingClientRect(); montrer(1 - (e.clientY - r.top) / r.height); }};
    glissiere.addEventListener('pointerdown', e => {{ touche = true; charger(); glissiere.setPointerCapture(e.pointerId); depuis(e); glissiere.classList.add('actif'); }});
    glissiere.addEventListener('pointermove', e => {{ if (glissiere.hasPointerCapture(e.pointerId)) depuis(e); }});
    glissiere.addEventListener('lostpointercapture', () => glissiere.classList.remove('actif'));
    glissiere.addEventListener('keydown', e => {{
      const pas = {{ ArrowUp: 0.05, ArrowRight: 0.05, ArrowDown: -0.05, ArrowLeft: -0.05, PageUp: 0.25, PageDown: -0.25 }}[e.key];
      if (pas === undefined && e.key !== 'Home' && e.key !== 'End') return;
      e.preventDefault(); touche = true; charger();
      montrer(e.key === 'Home' ? 0 : e.key === 'End' ? 1 : valeur + pas);
    }});
    // Les autres captures se chargent quand la démo approche de l'écran ; puis un petit mouvement montre que ça bouge.
    new IntersectionObserver((entrees, obs) => {{
      if (!entrees.some(e => e.isIntersecting)) return;
      obs.disconnect();
      charger().then(() => {{
        if (calme || touche) return;
        const debut = performance.now();
        const pas = t => {{ if (touche) return; const u = Math.min(1, (t - debut) / 1800); montrer(0.35 * Math.sin(Math.PI * u)); if (u < 1) requestAnimationFrame(pas); }};
        setTimeout(() => requestAnimationFrame(pas), 400);
      }});
    }}, {{ rootMargin: '200px' }}).observe(demo);
    montrer(0);
  }}
</script>
</body>
</html>
"""

IMAGES = {
    "img_accueil": "perspective-accueil.jpg",
    "img_alignement": "perspective-alignement.jpg",
    "img_cretes": "perspective-alignement-cretes.jpg",
    "img_survol": "perspective-survol-massif.jpg",
    "img_zone": "perspective-zone.jpg",
    "img_camera": "perspective-camera.jpg",
    "img_photo": "perspective-photo.jpg",
    "img_matin": "perspective-lumiere-matin.jpg",
    "img_midi": "perspective-lumiere-midi.jpg",
    "img_soir": "perspective-lumiere-soir.jpg",
    "film_explorer": "perspective-explorer.mp4",
    "img_explorer_affiche": "perspective-explorer-affiche.jpg",
}

# Démo « Du sol au survol » : captures de l'app de la plus basse à la plus haute (même cadre, même lieu).
DEMO = [f"perspective-demo-{i}.jpg" for i in range(9)]


def variante(nom, lang):
    """Hors du français, la capture « -en » quand elle existe."""
    if lang != "fr":
        en = nom.replace(".", "-en.", 1)
        if (RACINE / "perspective" / "images" / en).exists():
            return en
    return nom


def typo(texte, lang):
    """Apostrophe typographique ; en français, espaces insécables devant : ; ! ? et dans les guillemets."""
    texte = texte.replace("'", "\u2019")
    if lang == "fr":
        texte = texte.replace(" :", "\u00a0:")
        for signe in ";!?":
            texte = texte.replace(" " + signe, "\u202f" + signe)
        texte = texte.replace("« ", "«\u202f").replace(" »", "\u202f»")
    return texte


def chemin(lang):
    return "" if lang == "fr" else f"{lang}/"


def page(lang):
    t = {k: escape(typo(v, lang), quote=True) for k, v in T[lang].items()}
    b = "" if lang == "fr" else "../"
    mail = '<a href="mailto:contact@sommerlabs.ch">contact@sommerlabs.ch</a>'
    t["r3"] = t["r3"].replace("{mail}", mail)
    images = {cle: variante(nom, lang) for cle, nom in IMAGES.items()}
    demo = [variante(n, lang) for n in DEMO]
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}">' for l in LANGUES)
    langues = " · ".join(
        f'<a class="langue" href="{b}{chemin(l)}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANGUES.items() if l != lang
    )
    mailto = "mailto:contact@sommerlabs.ch?subject=" + quote(T[lang]["sujet"])
    action = f' action="{escape(FORMULAIRES[lang], quote=True)}"' if FORMULAIRES[lang] else ""
    return MODELE.format(lang=lang, b=b, site=SITE, url=SITE + chemin(lang), alternates=alternates, langues=langues,
                         mailto=escape(mailto, quote=True), action=action, demo_images=" ".join(demo),
                         demo_premiere=demo[0], **images, **t)


def main():
    for lang in LANGUES:
        sortie = RACINE / "perspective" / chemin(lang) / "index.html"
        sortie.parent.mkdir(parents=True, exist_ok=True)
        sortie.write_text(page(lang), encoding="utf-8")
        print(sortie.relative_to(RACINE))
    if not all(FORMULAIRES.values()):
        print("attention : formulaire « Être prévenu » pas encore relié (FORMULAIRES vide)")


if __name__ == "__main__":
    main()
