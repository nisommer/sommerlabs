"""Génère la page Perspective en français, anglais et allemand à partir d'un seul modèle.

    python3 outils/page_perspective.py

Écrit perspective/index.html (fr), perspective/en/index.html et perspective/de/index.html.
Modifier les textes ici, jamais dans les pages générées. En anglais et en allemand, une image
prend sa version « -en » (captures de l'app en anglais) quand elle existe.
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

RACINE = Path(__file__).resolve().parent.parent
SITE = "https://sommerlabs.ch/perspective/"
LANGUES = {"fr": "Français", "en": "English", "de": "Deutsch"}
# Adresse d'envoi du formulaire « Être prévenu » : un formulaire Brevo par langue (« Perspective
# sortie FR / EN / DE », chacun relié à la liste du même nom). Vide : le formulaire s'affiche mais
# dit qu'il n'est pas encore relié.
FORMULAIRES = {
    "fr": "https://56c2ae79.sibforms.com/serve/MUIFAAg73cISZVQn2BELsp4vQBQjgZQZIU2_VbjW-u3Lgbwq5AKficlsOe6nzVCidRhp8YGiLGLuzaOGq2niCbAiDMXxyESOKM_CmA7SS59WlnrGzv4Ofcy-kxqIbyvai5VbREq5Xv65sXdDkqvWP5Qn6ea2cbrYr9Auqb8AH1H-FXl3McYMF1f20IqjOORBBUJBgXRmQayynlZXig==",
    "en": "https://56c2ae79.sibforms.com/serve/MUIFAHlxK7_XfBM4ygWljFGoSZ1R5UrPOt29RTOyjQUc1i15QkZXUGq7GV_OP6In861BNFw92jd_EW_iUyjmt_iEovuvs2bnkogycNCc8m-pOi0Wwnxs0R_KQfxIU17-5NjksP9HkURhjTxrKFpxvztu8LG1smm4plcpFIGl6ipp8ZkPhD4j1RT_8oTdfm2gBUstLr4Xf7n4npIzhg==",
    "de": "https://56c2ae79.sibforms.com/serve/MUIFAE4MEGaQJ_dmODpewAGksiDnFI23GEkaherAsWE2TiblYuE2btLy3UjbhLZp1WXUMgPRZ3ZjO9cyPDj0dlRvUWC4H-byOzhM4-PLVZ1FztrbVW0S1RCPrIy-T2tzzmfrYjPYNKxoDKkumiMo7M_nKtm1d2U52FdZJ9Lz617Bm86zcF_EwECmt6bMVC_9FvViR7k5nJqYe-dVpg==",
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
        alt_accueil="Écran de Perspective au Gornergrat : le Cervin et ses voisins, chacun avec son nom et son altitude",
        distingue="Ce qui la distingue",
        distingue_sous="Trois raisons de choisir Perspective plutôt qu'une autre app de sommets.",
        f1_titre="Un alignement automatique de pointe",
        f1="Perspective compare en continu les crêtes que filme la caméra au relief en 3D de toute la région, et place chaque nom exactement sur son sommet, même quand la boussole du téléphone se trompe. Rien à régler à la main.",
        f1_alt="Depuis le Niesen : Finsteraarhorn, Mönch, Jungfrau et Aletschhorn, chacun avec son nom au-dessus du sommet",
        f2_titre="Le survol, pour gagner en perspective",
        f2="D'un geste, vous quittez le sol et survolez les sommets alentour. Le paysage devient enfin lisible : quelle crête en cache une autre, où mène chaque vallée, d'où vous regardez.",
        f2_alt="Survol des Alpes : sommets et glaciers vus d'en haut, chacun avec son nom",
        f3_titre="Ce que vous voyez, en orange",
        f3="Depuis l'endroit où vous êtes, certaines pentes sont en vue, d'autres restent cachées derrière une crête. Perspective suit la ligne de vue sur tout le relief alentour et colore en orange chaque pente que vous voyez vraiment. D'en haut, vous comprenez d'un coup pourquoi tel sommet est visible et tel autre non.",
        f3_note="Une vue que nous n'avons trouvée dans aucune autre app de sommets.",
        f3_alt="Le Cervin vu d'en haut depuis le Gornergrat : les pentes visibles depuis ce point sont colorées en orange",
        coupe_aria="Coupe du relief : depuis l'endroit où vous êtes, les pentes en vue sont en orange ; la vallée derrière la crête est cachée",
        c_point="Vous êtes ici", c_face="Sommet en face", c_vue="en vue : orange", c_cache="caché derrière la crête", c_rasante="ligne de vue rasante",
        l_vue="visible d'où vous êtes", l_cache="caché par le relief",
        rien="Rien pour vous distraire : ni publicité, ni compte à créer. Rien ne quitte votre téléphone sans que vous l'ayez décidé.",
        gestes="Quatre gestes",
        gestes_sous="Sur le terrain, ou depuis le canapé pour préparer une course.",
        g1="1 · Lever le téléphone", g1_titre="Les noms, en direct sur l'image",
        g1_texte="Visez les montagnes avec la caméra : l'app reconnaît le relief et affiche chaque nom, avec son altitude, au-dessus du bon sommet.",
        g1_alt="Depuis le Gurten : les sommets des Alpes bernoises, chacun avec son nom au-dessus de l'horizon",
        g2="2 · Prendre une photo", g2_titre="Vos photos, avec le nom des sommets",
        g2_texte="Prenez une photo, ou choisissez-en une de vos sorties en montagne. L'app retrouve d'où elle a été prise et y ajoute le nom des sommets : elle est prête à garder ou à partager.",
        g2_alt="Depuis le Chasseral : la chaîne des Alpes au-delà du Plateau, avec le nom des sommets",
        g3="3 · Monter", g3_titre="Du sol au survol",
        g3_texte="Faites glisser le curseur au bord de l'écran : la vue quitte le sol et s'élève, jusqu'à survoler le paysage.",
        g3_essai="Essayez vous-même : faites glisser le curseur.",
        t_sol="Sol", t_haut="Survol", demo_aria="Hauteur de la vue",
        demo_alt="L'écran de Perspective au Gornergrat, de la vue depuis le sol jusqu'au survol",
        g4="4 · Explorer", g4_titre="Survoler le massif",
        g4_texte="Touchez un sommet, puis « Explorer » : l'app vous emmène en vol autour de son massif. Glaciers, cols et sommets voisins apparaissent avec leur nom à mesure que vous avancez.",
        partage="Deux vues à la fois",
        partage_sous="Dès que vous montez, l'écran se partage. En haut, ce que vous voyez ; en bas, la même scène vue d'en haut. Vous savez enfin quel sommet est lequel, et où il se trouve.",
        p1="Le panorama, tel que vous le voyez depuis le sol. Il reste en haut de l'écran.",
        p2="Le nom et l'altitude de chaque sommet, à sa place dans le panorama.",
        p3="Un trait relie chaque nom à son sommet dans la vue d'en haut.",
        p4="En bas, le même paysage vu d'en haut, en relief : lacs, vallées, glaciers.",
        p5="La ligne rouge part de vous et suit la direction de votre regard, avec les distances.",
        p6="Le curseur de hauteur : montez ou redescendez d'un geste.",
        partage_alt="Écran partagé au Gurten : en haut le panorama des Alpes bernoises, en bas la même vue d'en haut, avec le lac de Thoune",
        g4_alt="Vol vers la Jungfrau, au-dessus de l'Eiger et du Mönch",
        dispo="Disponibilité",
        dispo_texte="Pour iPhone, en français et en anglais. D'abord sur l'App Store suisse.",
        dispo_note="Un seul e-mail, le jour de la sortie. Désinscription en un clic.",
        f_label="Votre adresse e-mail",
        f_exemple="prenom@exemple.ch",
        f_bouton="Me prévenir",
        f_ok="Merci ! Un e-mail vient de partir : ouvrez-le et confirmez votre adresse avec le bouton qu'il contient.",
        confirme="Adresse confirmée, merci ! Vous recevrez un seul e-mail, le jour de la sortie.",
        f_erreur="L'envoi n'a pas abouti. Réessayez dans un instant, ou écrivez à contact@sommerlabs.ch.",
        f_apercu="Aperçu : ce formulaire n'est pas encore relié au service d'envoi.",
        q1="Où marche-t-elle ?", r1="Dans les Alpes et dans les grandes montagnes du monde.",
        q2="Faut-il du réseau ?", r2="Oui, pour charger le relief d'un nouveau lieu.",
        q3="Un sommet mal placé ?", r3="Touchez « Signaler un problème » dans l'app, ou écrivez à {mail}.",
        pied="© 2026 Sommer Labs · Nicolas Sommer, entreprise individuelle, Berne",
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
        alt_accueil="Perspective at the Gornergrat: the Matterhorn and its neighbours, each with its name and height",
        distingue="What sets it apart",
        distingue_sous="Three reasons to choose Perspective over another peak app.",
        f1_titre="State-of-the-art automatic alignment",
        f1="Perspective continuously matches the ridges the camera sees against a 3D model of the whole region's terrain, and places each name exactly on its summit, even when the phone's compass is off. Nothing to adjust by hand.",
        f1_alt="From the Niesen: Finsteraarhorn, Mönch, Jungfrau and Aletschhorn, each name above its summit",
        f2_titre="Fly over it, for a new perspective",
        f2="With one gesture you leave the ground and fly over the surrounding peaks. At last the landscape makes sense: which ridge hides which, where each valley leads, where you are looking from.",
        f2_alt="Flying over the Alps: peaks and glaciers seen from above, each with its name",
        f3_titre="What you can see, in orange",
        f3="From where you stand, some slopes are in view and others are hidden behind a ridge. Perspective traces the line of sight across all the surrounding terrain and colours orange every slope you can actually see. From above, you understand at a glance why one peak is visible and another is not.",
        f3_note="A view we haven't found in any other peak app.",
        f3_alt="The Matterhorn seen from above, from the Gornergrat: the slopes visible from that point are coloured orange",
        coupe_aria="Cross-section of the terrain: from where you stand, the slopes in view are orange; the valley behind the ridge is hidden",
        c_point="You are here", c_face="Peak opposite", c_vue="in view: orange", c_cache="hidden behind the ridge", c_rasante="grazing line of sight",
        l_vue="visible from where you are", l_cache="hidden by the terrain",
        rien="Nothing to distract you: no ads, no account to create. Nothing leaves your phone unless you choose to send it.",
        gestes="Four gestures",
        gestes_sous="Out in the mountains, or from the sofa to plan a trip.",
        g1="1 · Raise the phone", g1_titre="The names, live on the image",
        g1_texte="Point the camera at the mountains: the app recognises the terrain and shows each name, with its height, above the right summit.",
        g1_alt="From the Gurten: the peaks of the Bernese Alps, each with its name above the horizon",
        g2="2 · Take a photo", g2_titre="Your photos, with the names of the peaks",
        g2_texte="Take a photo, or pick one from a day in the mountains. The app works out where it was taken and adds the names of the peaks: it is ready to keep or share.",
        g2_alt="From the Chasseral: the chain of the Alps beyond the Swiss plateau, with the names of the peaks",
        g3="3 · Rise", g3_titre="From the ground to the sky",
        g3_texte="Slide the control at the edge of the screen: the view leaves the ground and rises until you are flying over the landscape.",
        g3_essai="Try it yourself: drag the slider.",
        t_sol="Ground", t_haut="Overhead", demo_aria="Height of the view",
        demo_alt="Perspective at the Gornergrat, from the view on the ground up to flying overhead",
        g4="4 · Explore", g4_titre="Fly over the massif",
        g4_texte="Tap a peak, then “Explore”: the app takes you on a flight around its massif. Glaciers, passes and neighbouring peaks appear with their names as you go.",
        partage="Two views at once",
        partage_sous="As soon as you rise, the screen splits. At the top, what you see; below, the same scene from above. At last you know which peak is which, and where it stands.",
        p1="The panorama, just as you see it from the ground. It stays at the top of the screen.",
        p2="The name and height of each peak, in its place in the panorama.",
        p3="A line links each name to its summit in the view from above.",
        p4="Below, the same landscape from above, in relief: lakes, valleys, glaciers.",
        p5="The red line starts from you and follows the direction you are looking in, with distances.",
        p6="The height slider: rise or come back down with one gesture.",
        partage_alt="Split screen at the Gurten: at the top the panorama of the Bernese Alps, below the same view from above, with Lake Thun",
        g4_alt="Flight towards the Jungfrau, over the Eiger and the Mönch",
        dispo="Availability",
        dispo_texte="For iPhone, in English and French. First on the Swiss App Store.",
        dispo_note="One email, on launch day. Unsubscribe in one click.",
        f_label="Your email address",
        f_exemple="name@example.com",
        f_bouton="Notify me",
        f_ok="Thank you! We've just sent you an email: open it and confirm your address with the button inside.",
        confirme="Address confirmed, thank you! You will get a single email, on launch day.",
        f_erreur="That didn't go through. Please try again in a moment, or write to contact@sommerlabs.ch.",
        f_apercu="Preview: this form is not connected to the mailing service yet.",
        q1="Where does it work?", r1="In the Alps and in the world's great mountain ranges.",
        q2="Does it need a network connection?", r2="Yes, to load the terrain of a new place.",
        q3="A peak in the wrong place?", r3="Tap “Report a problem” in the app, or write to {mail}.",
        pied="© 2026 Sommer Labs · Nicolas Sommer, sole proprietorship, Bern",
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
        alt_accueil="Perspective auf dem Gornergrat: das Matterhorn und seine Nachbarn, jeder mit Name und Höhe",
        distingue="Was sie auszeichnet",
        distingue_sous="Drei Gründe, Perspective einer anderen Gipfel-App vorzuziehen.",
        f1_titre="Modernste automatische Ausrichtung",
        f1="Perspective vergleicht laufend die Grate im Kamerabild mit dem 3D-Gelände der ganzen Region und setzt jeden Namen genau auf seinen Gipfel, selbst wenn der Kompass des Telefons danebenliegt. Nichts von Hand einzustellen.",
        f1_alt="Vom Niesen aus: Finsteraarhorn, Mönch, Jungfrau und Aletschhorn, jeder Name über seinem Gipfel",
        f2_titre="Der Überflug: für mehr Perspektive",
        f2="Mit einer Geste heben Sie ab und überfliegen die Gipfel ringsum. So verstehen Sie die Landschaft endlich: welcher Grat welchen verdeckt, wohin jedes Tal führt, von wo aus Sie schauen.",
        f2_alt="Überflug der Alpen: Gipfel und Gletscher von oben, jeder mit seinem Namen",
        f3_titre="Was Sie sehen, in Orange",
        f3="Von Ihrem Standort aus sind manche Hänge sichtbar, andere bleiben hinter einem Grat verborgen. Perspective verfolgt die Sichtlinie über das ganze umliegende Gelände und färbt jeden Hang orange, den Sie wirklich sehen. Von oben verstehen Sie auf einen Blick, warum ein Gipfel sichtbar ist und ein anderer nicht.",
        f3_note="Eine Ansicht, die wir in keiner anderen Gipfel-App gefunden haben.",
        f3_alt="Das Matterhorn von oben, vom Gornergrat aus: die von dort sichtbaren Hänge sind orange gefärbt",
        coupe_aria="Geländeschnitt: von Ihrem Standort aus sind die sichtbaren Hänge orange; das Tal hinter dem Grat ist verdeckt",
        c_point="Sie sind hier", c_face="Gipfel gegenüber", c_vue="sichtbar: orange", c_cache="verdeckt hinter dem Grat", c_rasante="streifende Sichtlinie",
        l_vue="sichtbar von Ihrem Standort", l_cache="vom Gelände verdeckt",
        rien="Und nichts, was ablenkt: keine Werbung, kein Konto. Nichts verlässt das Telefon ohne Ihr Zutun.",
        gestes="Vier Gesten",
        gestes_sous="Unterwegs in den Bergen oder vom Sofa aus, um eine Tour vorzubereiten.",
        g1="1 · Telefon heben", g1_titre="Die Namen, live im Kamerabild",
        g1_texte="Richten Sie die Kamera auf die Berge: Die App erkennt das Gelände und zeigt jeden Namen mit seiner Höhe über dem richtigen Gipfel.",
        g1_alt="Vom Gurten aus: die Gipfel der Berner Alpen, jeder mit seinem Namen über dem Horizont",
        g2="2 · Foto aufnehmen", g2_titre="Ihre Fotos, mit den Gipfelnamen",
        g2_texte="Nehmen Sie ein Foto auf oder wählen Sie eines von einer Bergtour. Die App findet heraus, wo es aufgenommen wurde, und fügt die Gipfelnamen hinzu: bereit zum Aufbewahren oder Teilen.",
        g2_alt="Vom Chasseral aus: die Alpenkette jenseits des Mittellands, mit den Gipfelnamen",
        g3="3 · Aufsteigen", g3_titre="Vom Boden in die Luft",
        g3_texte="Schieben Sie den Regler am Bildschirmrand: Die Ansicht hebt vom Boden ab und steigt, bis Sie über die Landschaft fliegen.",
        g3_essai="Probieren Sie es aus: Ziehen Sie den Regler.",
        t_sol="Boden", t_haut="Überflug", demo_aria="Höhe der Ansicht",
        demo_alt="Perspective auf dem Gornergrat, von der Ansicht am Boden bis zum Überflug",
        g4="4 · Erkunden", g4_titre="Das Massiv überfliegen",
        g4_texte="Tippen Sie auf einen Gipfel, dann auf «Explore»: Die App nimmt Sie mit auf einen Flug um sein Massiv. Gletscher, Pässe und benachbarte Gipfel erscheinen mit ihren Namen, während Sie fliegen.",
        partage="Zwei Ansichten zugleich",
        partage_sous="Sobald Sie aufsteigen, teilt sich der Bildschirm. Oben, was Sie sehen; unten dieselbe Szene von oben. So wissen Sie endlich, welcher Gipfel welcher ist und wo er steht.",
        p1="Das Panorama, so wie Sie es vom Boden aus sehen. Es bleibt oben auf dem Bildschirm.",
        p2="Name und Höhe jedes Gipfels, an seinem Platz im Panorama.",
        p3="Eine Linie verbindet jeden Namen mit seinem Gipfel in der Ansicht von oben.",
        p4="Unten dieselbe Landschaft von oben, im Relief: Seen, Täler, Gletscher.",
        p5="Die rote Linie geht von Ihnen aus und folgt Ihrer Blickrichtung, mit den Entfernungen.",
        p6="Der Höhenregler: mit einer Geste aufsteigen oder wieder hinunter.",
        partage_alt="Geteilter Bildschirm auf dem Gurten: oben das Panorama der Berner Alpen, unten dieselbe Ansicht von oben, mit dem Thunersee",
        g4_alt="Flug zur Jungfrau, über Eiger und Mönch",
        dispo="Verfügbarkeit",
        dispo_texte="Für iPhone, auf Englisch und Französisch. Zuerst im Schweizer App Store.",
        dispo_note="Eine einzige E-Mail, am Tag des Starts. Abmelden mit einem Klick.",
        f_label="Ihre E-Mail-Adresse",
        f_exemple="name@beispiel.ch",
        f_bouton="Benachrichtigen",
        f_ok="Danke! Wir haben Ihnen eben eine E-Mail geschickt: Öffnen Sie sie und bestätigen Sie Ihre Adresse mit der Schaltfläche darin.",
        confirme="Adresse bestätigt, danke! Sie erhalten eine einzige E-Mail, am Tag des Starts.",
        f_erreur="Das hat nicht geklappt. Versuchen Sie es gleich noch einmal oder schreiben Sie an contact@sommerlabs.ch.",
        f_apercu="Vorschau: Dieses Formular ist noch nicht mit dem Versanddienst verbunden.",
        q1="Wo funktioniert sie?", r1="In den Alpen und in den grossen Gebirgen der Welt.",
        q2="Braucht sie eine Internetverbindung?", r2="Ja, um das Gelände eines neuen Ortes zu laden.",
        q3="Ein Gipfel am falschen Ort?", r3="Tippen Sie in der App auf «Report a problem» oder schreiben Sie an {mail}.",
        pied="© 2026 Sommer Labs · Nicolas Sommer, Einzelunternehmen, Bern",
        confidentialite="Datenschutz", confidentialite_ancre="#de",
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
        <div class="vue"><img src="{b}images/{img_alignement}" width="900" height="675" loading="lazy" alt="{f1_alt}"></div>
        <h3>{f1_titre}</h3>
        <p>{f1}</p>
      </article>
      <article class="force">
        <div class="vue"><img src="{b}images/{img_survol}" width="900" height="675" loading="lazy" alt="{f2_alt}"></div>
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
          <p class="note">{f3_note}</p>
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

<section class="bande partage-fond" id="partage">
  <div class="large">
    <h2>{partage}</h2>
    <p class="sous">{partage_sous}</p>
    <div class="partage">
      <div class="tel partage-tel">
        <img src="{b}images/{img_partage}" width="600" height="1219" loading="lazy" alt="{partage_alt}">
{reperes}
      </div>
      <ol class="reperes">
        <li><b>1</b><span>{p1}</span></li>
        <li><b>2</b><span>{p2}</span></li>
        <li><b>3</b><span>{p3}</span></li>
        <li><b>4</b><span>{p4}</span></li>
        <li><b>5</b><span>{p5}</span></li>
        <li><b>6</b><span>{p6}</span></li>
      </ol>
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
    "img_survol": "perspective-survol-massif.jpg",
    "img_zone": "perspective-zone.jpg",
    "img_camera": "perspective-camera.jpg",
    "img_photo": "perspective-photo.jpg",
    "img_partage": "perspective-partage.jpg",
    "film_explorer": "perspective-explorer.mp4",
    "img_explorer_affiche": "perspective-explorer-affiche.jpg",
}

# Démo « Du sol au survol » : captures de l'app de la plus basse à la plus haute (même cadre, même lieu).
DEMO = [f"perspective-demo-{i}.jpg" for i in range(9)]
# Repères numérotés sur l'écran partagé, en % de la largeur et de la hauteur de la capture (même ordre que p1…p6).
REPERES = [(88, 30), (30, 21), (63, 42), (55, 83), (80, 69), (89, 80)]


def variante(nom, lang):
    """En anglais et en allemand, la capture « -en » quand elle existe."""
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
    reperes = "\n".join(f'        <span class="repere" style="left:{x}%;top:{y}%" aria-hidden="true">{i}</span>'
                        for i, (x, y) in enumerate(REPERES, 1))
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}">' for l in LANGUES)
    langues = " · ".join(
        f'<a class="langue" href="{b}{chemin(l)}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANGUES.items() if l != lang
    )
    mailto = "mailto:contact@sommerlabs.ch?subject=" + quote(T[lang]["sujet"])
    action = f' action="{escape(FORMULAIRES[lang], quote=True)}"' if FORMULAIRES[lang] else ""
    return MODELE.format(lang=lang, b=b, site=SITE, url=SITE + chemin(lang), alternates=alternates, langues=langues,
                         mailto=escape(mailto, quote=True), action=action, demo_images=" ".join(demo),
                         demo_premiere=demo[0], reperes=reperes, **images, **t)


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
