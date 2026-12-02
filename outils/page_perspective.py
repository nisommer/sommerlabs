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
        description="Levez l'iPhone vers les montagnes : Perspective reconnaît le relief et inscrit le nom de chaque sommet sur l'image de la caméra. Puis survolez les sommets alentour.",
        og_titre="Perspective · le nom de chaque sommet, là où il est",
        og_description="L'app iPhone qui reconnaît le relief et inscrit le nom des sommets sur l'image de la caméra. Bientôt sur l'App Store suisse.",
        pour="pour iPhone",
        h1="Le nom de chaque sommet, là où il est.",
        chapeau="Levez l'iPhone vers les montagnes : Perspective reconnaît le relief et inscrit le nom de chaque sommet sur l'image de la caméra. Puis survolez les sommets alentour pour comprendre le paysage.",
        etat="Bientôt sur l'App Store, d'abord en Suisse",
        prevenir="Être prévenu de la sortie",
        sujet="Perspective : prévenez-moi de la sortie",
        voir="Voir les quatre gestes",
        alt_accueil="Écran de Perspective au Gornergrat : le Cervin et ses voisins, chacun avec son nom et son altitude",
        distingue="Ce qui la distingue",
        distingue_sous="Trois raisons de choisir Perspective plutôt qu'une autre app de sommets.",
        f1_titre="Un alignement automatique de pointe",
        f1="Perspective compare en continu les crêtes que filme la caméra au relief en 3D de toute la région, et cale chaque nom sur son sommet, même quand la boussole du téléphone se trompe. Rien à régler à la main.",
        f1_alt="Depuis le Niesen : Finsteraarhorn, Mönch, Jungfrau et Aletschhorn nommés au-dessus de leurs sommets",
        f2_titre="Le survol, pour gagner en perspective",
        f2="D'un geste, on quitte le sol et on survole les sommets alentour. On comprend enfin le paysage : quelle crête cache quelle autre, où mène chaque vallée, d'où l'on regarde.",
        f2_alt="Survol du massif de la Jungfrau : glaciers et sommets nommés vus d'en haut",
        f3_titre="Ce que vous voyez, en orange",
        f3="Depuis votre point, certaines pentes sont en vue, d'autres restent cachées derrière une crête. Perspective trace la ligne de vue sur tout le relief alentour et colore en orange chaque pente que vous voyez vraiment. Vue d'en haut, on comprend d'un coup pourquoi tel sommet se voit et tel autre non.",
        f3_note="Une vue que nous n'avons trouvée dans aucune autre app de sommets.",
        f3_alt="Le Cervin vu d'en haut depuis le Gornergrat : les pentes visibles depuis ce point sont colorées en orange",
        coupe_aria="Coupe du relief : depuis votre point, les pentes en vue sont en orange ; la vallée derrière la crête est cachée",
        c_point="Votre point", c_face="Sommet en face", c_vue="en vue : orange", c_cache="caché derrière la crête", c_rasante="ligne de vue rasante",
        l_vue="en vue depuis votre point", l_cache="caché par un relief",
        rien="Et rien qui distrait : pas de publicité, pas de compte à créer. Rien ne quitte le téléphone sans votre geste.",
        gestes="Quatre gestes",
        gestes_sous="Sur le terrain, ou depuis le canapé pour préparer une course.",
        g1="1 · Lever le téléphone", g1_titre="Chaque sommet nommé sur l'image",
        g1_texte="Visez les montagnes avec la caméra : l'app reconnaît le relief et inscrit chaque nom, avec son altitude, sur le bon sommet.",
        g1_note="Par temps gris, l'alignement automatique est encore en bêta.",
        g1_alt="Depuis le Gurten : les sommets des Alpes bernoises nommés au-dessus de l'horizon",
        g2="2 · Prendre une photo", g2_titre="Vos photos, légendées",
        g2_texte="Prenez une photo, ou choisissez-en une faite en montagne. L'app retrouve d'où elle a été prise et y inscrit le nom des sommets, prête à garder ou à partager.",
        g2_alt="Depuis le Chasseral : la chaîne des Alpes nommée au-delà du Plateau",
        g3="3 · Monter", g3_titre="Du sol au survol",
        g3_texte="Faites glisser le curseur au bord de l'écran : la vue s'élève au-dessus du paysage. Le panorama reste en haut, tel que vous le voyez, et un trait relie chaque nom à son sommet sur la vue d'en haut.",
        t_sol="Sol", t_mi="À mi-hauteur", t_haut="Survol",
        g3_alt="Écran partagé : en haut le panorama vu du Gurten, en bas la vue d'en haut sur le lac de Thoune et les Alpes bernoises",
        g4="4 · Explorer", g4_titre="Survoler le massif",
        g4_texte="Touchez un sommet, puis « Explorer » : l'app vous emmène en vol autour de son massif et nomme tout ce que l'on découvre de là-haut.",
        g4_alt="Vol vers la Jungfrau, au-dessus de l'Eiger et du Mönch",
        dispo="Disponibilité",
        dispo_texte="Pour iPhone, en français et en anglais. D'abord sur l'App Store suisse.",
        dispo_note="Un seul e-mail, le jour de la sortie. Désinscription en un clic.",
        f_label="Votre adresse e-mail",
        f_exemple="prenom@exemple.ch",
        f_bouton="Me prévenir",
        f_ok="Merci ! Un e-mail vient de partir : touchez le lien qu'il contient pour confirmer votre adresse.",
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
        description="Raise your iPhone towards the mountains: Perspective recognises the terrain and writes the name of each peak on the camera image. Then fly over the surrounding peaks.",
        og_titre="Perspective · every peak's name, right where it stands",
        og_description="The iPhone app that recognises the terrain and writes the names of the peaks on the camera image. Coming soon to the Swiss App Store.",
        pour="for iPhone",
        h1="Every peak's name, right where it stands.",
        chapeau="Raise your iPhone towards the mountains: Perspective recognises the terrain and writes the name of each peak on the camera image. Then fly over the surrounding peaks to make sense of the landscape.",
        etat="Coming soon to the App Store, first in Switzerland",
        prevenir="Notify me at launch",
        sujet="Perspective: please let me know when it launches",
        voir="See the four gestures",
        alt_accueil="Perspective at the Gornergrat: the Matterhorn and its neighbours, each with its name and height",
        distingue="What sets it apart",
        distingue_sous="Three reasons to choose Perspective over another peak app.",
        f1_titre="State-of-the-art automatic alignment",
        f1="Perspective continuously matches the ridges the camera sees against a 3D model of the whole region's terrain, and pins each name to its summit, even when the phone's compass is off. Nothing to adjust by hand.",
        f1_alt="From the Niesen: Finsteraarhorn, Mönch, Jungfrau and Aletschhorn named above their summits",
        f2_titre="Fly over it, for a new perspective",
        f2="With one gesture you leave the ground and fly over the surrounding peaks. At last the landscape makes sense: which ridge hides which, where each valley leads, where you are looking from.",
        f2_alt="Flying over the Jungfrau massif: glaciers and named summits seen from above",
        f3_titre="What you can see, in orange",
        f3="From where you stand, some slopes are in view and others are hidden behind a ridge. Perspective traces the line of sight across all the surrounding terrain and colours orange every slope you can actually see. Seen from above, you understand at a glance why one peak is visible and another is not.",
        f3_note="A view we haven't found in any other peak app.",
        f3_alt="The Matterhorn seen from above, from the Gornergrat: the slopes visible from that point are coloured orange",
        coupe_aria="Cross-section of the terrain: from your point, the slopes in view are orange; the valley behind the ridge is hidden",
        c_point="Your point", c_face="Peak opposite", c_vue="in view: orange", c_cache="hidden behind the ridge", c_rasante="grazing line of sight",
        l_vue="in view from your point", l_cache="hidden by terrain",
        rien="And nothing to distract you: no ads, no account to create. Nothing leaves your phone unless you choose to send it.",
        gestes="Four gestures",
        gestes_sous="Out in the mountains, or from the sofa to plan a trip.",
        g1="1 · Raise the phone", g1_titre="Every peak named on the image",
        g1_texte="Point the camera at the mountains: the app recognises the terrain and writes each name, with its height, on the right summit.",
        g1_note="In grey weather, automatic alignment is still in beta.",
        g1_alt="From the Gurten: the peaks of the Bernese Alps named above the horizon",
        g2="2 · Take a photo", g2_titre="Your photos, labelled",
        g2_texte="Take a photo, or pick one you took in the mountains. The app works out where it was taken and writes the names of the peaks on it, ready to keep or share.",
        g2_alt="From the Chasseral: the chain of the Alps named beyond the Swiss plateau",
        g3="3 · Rise", g3_titre="From the ground to the sky",
        g3_texte="Slide the control at the edge of the screen: the view rises above the landscape. The panorama stays at the top, just as you see it, and a line links each name to its summit in the view from above.",
        t_sol="Ground", t_mi="Halfway", t_haut="Overhead",
        g3_alt="Split screen: at the top the panorama from the Gurten, below the view from above over Lake Thun and the Bernese Alps",
        g4="4 · Explore", g4_titre="Fly over the massif",
        g4_texte="Tap a peak, then “Explore”: the app takes you on a flight around its massif and names everything you discover from up there.",
        g4_alt="Flight towards the Jungfrau, over the Eiger and the Mönch",
        dispo="Availability",
        dispo_texte="For iPhone, in English and French. First on the Swiss App Store.",
        dispo_note="One email, on launch day. Unsubscribe in one click.",
        f_label="Your email address",
        f_exemple="name@example.com",
        f_bouton="Notify me",
        f_ok="Thank you! We've just sent you an email: tap the link inside to confirm your address.",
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
        description="Halten Sie das iPhone in Richtung Berge: Perspective erkennt das Gelände und schreibt den Namen jedes Gipfels ins Kamerabild. Dann überfliegen Sie die Gipfel ringsum.",
        og_titre="Perspective · der Name jedes Gipfels, genau dort, wo er steht",
        og_description="Die iPhone-App, die das Gelände erkennt und die Namen der Gipfel ins Kamerabild schreibt. Bald im Schweizer App Store.",
        pour="für iPhone",
        h1="Der Name jedes Gipfels, genau dort, wo er steht.",
        chapeau="Halten Sie das iPhone in Richtung Berge: Perspective erkennt das Gelände und schreibt den Namen jedes Gipfels ins Kamerabild. Dann überfliegen Sie die Gipfel ringsum und verstehen die Landschaft.",
        etat="Bald im App Store, zuerst in der Schweiz",
        prevenir="Zum Start benachrichtigen",
        sujet="Perspective: Bitte beim Start benachrichtigen",
        voir="Die vier Gesten ansehen",
        alt_accueil="Perspective auf dem Gornergrat: das Matterhorn und seine Nachbarn, jeder mit Name und Höhe",
        distingue="Was sie auszeichnet",
        distingue_sous="Drei Gründe, Perspective einer anderen Gipfel-App vorzuziehen.",
        f1_titre="Modernste automatische Ausrichtung",
        f1="Perspective vergleicht laufend die Grate im Kamerabild mit dem 3D-Gelände der ganzen Region und setzt jeden Namen genau auf seinen Gipfel, selbst wenn der Kompass des Telefons danebenliegt. Nichts von Hand einzustellen.",
        f1_alt="Vom Niesen aus: Finsteraarhorn, Mönch, Jungfrau und Aletschhorn über ihren Gipfeln benannt",
        f2_titre="Der Überflug: für mehr Perspektive",
        f2="Mit einer Geste heben Sie ab und überfliegen die Gipfel ringsum. So verstehen Sie die Landschaft endlich: welcher Grat welchen verdeckt, wohin jedes Tal führt, von wo aus Sie schauen.",
        f2_alt="Überflug des Jungfraumassivs: Gletscher und benannte Gipfel von oben",
        f3_titre="Was Sie sehen, in Orange",
        f3="Von Ihrem Standort aus sind manche Hänge sichtbar, andere bleiben hinter einem Grat verborgen. Perspective verfolgt die Sichtlinie über das ganze umliegende Gelände und färbt jeden Hang orange, den Sie wirklich sehen. Von oben versteht man auf einen Blick, warum ein Gipfel sichtbar ist und ein anderer nicht.",
        f3_note="Eine Ansicht, die wir in keiner anderen Gipfel-App gefunden haben.",
        f3_alt="Das Matterhorn von oben, vom Gornergrat aus: die von dort sichtbaren Hänge sind orange gefärbt",
        coupe_aria="Geländeschnitt: von Ihrem Standort aus sind die sichtbaren Hänge orange; das Tal hinter dem Grat ist verdeckt",
        c_point="Ihr Standort", c_face="Gipfel gegenüber", c_vue="sichtbar: orange", c_cache="verdeckt hinter dem Grat", c_rasante="streifende Sichtlinie",
        l_vue="sichtbar von Ihrem Standort", l_cache="von Gelände verdeckt",
        rien="Und nichts, was ablenkt: keine Werbung, kein Konto. Nichts verlässt das Telefon ohne Ihr Zutun.",
        gestes="Vier Gesten",
        gestes_sous="Unterwegs in den Bergen oder vom Sofa aus, um eine Tour vorzubereiten.",
        g1="1 · Telefon heben", g1_titre="Jeder Gipfel im Bild benannt",
        g1_texte="Richten Sie die Kamera auf die Berge: Die App erkennt das Gelände und schreibt jeden Namen mit seiner Höhe auf den richtigen Gipfel.",
        g1_note="Bei grauem Wetter ist die automatische Ausrichtung noch in der Beta-Phase.",
        g1_alt="Vom Gurten aus: die Gipfel der Berner Alpen über dem Horizont benannt",
        g2="2 · Foto aufnehmen", g2_titre="Ihre Fotos, beschriftet",
        g2_texte="Nehmen Sie ein Foto auf oder wählen Sie eines aus den Bergen. Die App findet heraus, wo es aufgenommen wurde, und schreibt die Gipfelnamen hinein, bereit zum Aufbewahren oder Teilen.",
        g2_alt="Vom Chasseral aus: die Alpenkette jenseits des Mittellands benannt",
        g3="3 · Aufsteigen", g3_titre="Vom Boden in die Luft",
        g3_texte="Schieben Sie den Regler am Bildschirmrand: Die Ansicht steigt über die Landschaft. Das Panorama bleibt oben, so wie Sie es sehen, und eine Linie verbindet jeden Namen mit seinem Gipfel in der Ansicht von oben.",
        t_sol="Boden", t_mi="Halbe Höhe", t_haut="Überflug",
        g3_alt="Geteilter Bildschirm: oben das Panorama vom Gurten, unten die Ansicht von oben auf den Thunersee und die Berner Alpen",
        g4="4 · Erkunden", g4_titre="Das Massiv überfliegen",
        g4_texte="Tippen Sie auf einen Gipfel, dann auf «Explore»: Die App nimmt Sie mit auf einen Flug um sein Massiv und benennt alles, was Sie von oben entdecken.",
        g4_alt="Flug zur Jungfrau, über Eiger und Mönch",
        dispo="Verfügbarkeit",
        dispo_texte="Für iPhone, auf Englisch und Französisch. Zuerst im Schweizer App Store.",
        dispo_note="Eine einzige E-Mail, am Tag des Starts. Abmelden mit einem Klick.",
        f_label="Ihre E-Mail-Adresse",
        f_exemple="name@beispiel.ch",
        f_bouton="Benachrichtigen",
        f_ok="Danke! Wir haben Ihnen eben eine E-Mail geschickt: Tippen Sie auf den Link darin, um Ihre Adresse zu bestätigen.",
        f_erreur="Das hat nicht geklappt. Versuchen Sie es gleich noch einmal oder schreiben Sie an contact@sommerlabs.ch.",
        f_apercu="Vorschau: Dieses Formular ist noch nicht mit dem Versanddienst verbunden.",
        q1="Wo funktioniert sie?", r1="In den Alpen und in den grossen Gebirgen der Welt.",
        q2="Braucht sie eine Internetverbindung?", r2="Ja, um das Gelände eines neuen Ortes zu laden.",
        q3="Ein Gipfel am falschen Ort?", r3="Tippen Sie in der App auf «Report a problem» oder schreiben Sie an {mail}.",
        pied="© 2026 Sommer Labs · Nicolas Sommer, Einzelunternehmen, Bern",
        confidentialite="Datenschutz", confidentialite_ancre="#en",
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
        <p class="note">{g1_note}</p>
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
        <div class="trio">
          <figure><img src="{b}images/{img_monter_sol}" width="300" height="610" loading="lazy" alt=""><figcaption>{t_sol}</figcaption></figure>
          <figure><img src="{b}images/{img_monter_mi}" width="300" height="610" loading="lazy" alt=""><figcaption>{t_mi}</figcaption></figure>
          <figure><img src="{b}images/{img_monter_haut}" width="300" height="610" loading="lazy" alt=""><figcaption>{t_haut}</figcaption></figure>
        </div>
      </div>
      <div class="tel-col petit"><div class="tel"><img src="{b}images/{img_monter}" width="600" height="1219" loading="lazy" alt="{g3_alt}"></div></div>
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
  // Pas de film en boucle pour qui a demandé moins d'animations
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('video[autoplay]').forEach(v => {{ v.removeAttribute('autoplay'); v.pause(); v.controls = true; }});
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
    "img_monter": "perspective-monter.jpg",
    "img_monter_sol": "perspective-monter-sol.jpg",
    "img_monter_mi": "perspective-monter-mi.jpg",
    "img_monter_haut": "perspective-monter-haut.jpg",
    "film_explorer": "perspective-explorer.mp4",
    "img_explorer_affiche": "perspective-explorer-affiche.jpg",
}


def chemin(lang):
    return "" if lang == "fr" else f"{lang}/"


def page(lang):
    t = {k: escape(v, quote=True) for k, v in T[lang].items()}
    b = "" if lang == "fr" else "../"
    mail = '<a href="mailto:contact@sommerlabs.ch">contact@sommerlabs.ch</a>'
    t["r3"] = t["r3"].replace("{mail}", mail)
    images = {}
    for cle, nom in IMAGES.items():
        if lang != "fr":
            variante = nom.replace(".", "-en.", 1)
            if (RACINE / "perspective" / "images" / variante).exists():
                nom = variante
        images[cle] = nom
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}">' for l in LANGUES)
    langues = " · ".join(
        f'<a class="langue" href="{b}{chemin(l)}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANGUES.items() if l != lang
    )
    mailto = "mailto:contact@sommerlabs.ch?subject=" + quote(T[lang]["sujet"])
    action = f' action="{escape(FORMULAIRES[lang], quote=True)}"' if FORMULAIRES[lang] else ""
    return MODELE.format(lang=lang, b=b, site=SITE, url=SITE + chemin(lang), alternates=alternates, langues=langues,
                         mailto=escape(mailto, quote=True), action=action, **images, **t)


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
