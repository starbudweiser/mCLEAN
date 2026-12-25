"""mCLEAN, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Lire la mémoire du Mac, la nettoyer, régler le garde-fou et les mises à jour.",
         "Read your Mac's memory, clean it, and set up the safeguard and updates."))
d.toc()
STYLE = "<style>.shot img{display:block}</style>"   # évite le filet noir sous les captures

# 1
d.opener("1", ("Prise en main", "Getting started"),
         ("Installer mCLEAN et lire son panneau.", "Install mCLEAN and read its panel."),
         "start.jpg", ("Démarrer", "Start"))

d.add(STYLE + title(("Démarrer", "Start"), ("Installation", "Installation")) +
      steps([("Téléchargez le zip de la dernière version sur <b>github.com/starbudweiser/mCLEAN/releases</b>.",
              "Download the latest release zip from <b>github.com/starbudweiser/mCLEAN/releases</b>."),
             ("Décompressez-le et placez <b>mCLEAN.app</b> dans le dossier Applications (macOS 14 ou plus récent).",
              "Unzip it and move <b>mCLEAN.app</b> to your Applications folder (macOS 14 or later)."),
             ("Ouvrez l'appli. Un anneau apparaît dans la barre de menus ; il n'y a pas d'icône dans le Dock.",
              "Open the app. A ring appears in the menu bar; there is no Dock icon.")]) +
      h3(("La barre de menus", "The menu bar")) +
      bullets([("L'anneau montre la part de mémoire utilisée. Il passe à l'orange ou au rouge quand la pression monte.",
                "The ring shows the share of memory used. It turns orange or red when memory pressure rises."),
               ("<b>Clic</b> : ouvre le panneau.", "<b>Click</b>: opens the panel."),
               ("<b>Clic droit</b> : Réglages, Rechercher les mises à jour, À propos, Quitter.",
                "<b>Right-click</b>: Settings, Check for Updates, About, Quit.")]),
      ("Démarrer", "Start"))

marks = [(91, 3.7), (22, 19), (0, 41), (0, 52.6), (0, 58), (0, 78), (50, 90.5)]
keys = [("La roue ouvre les réglages.", "The gear opens the settings."),
        ("Mémoire disponible.", "Available memory."),
        ("Mémoire des processus, résidente, compressée, cache, libre ; puis pression et swap.", "Process, wired, compressed, cache and free memory, then pressure and swap."),
        ("Historique de la mémoire utilisée.", "History of memory used."),
        ("Quatre applis les plus gourmandes et le reste des processus (valeur approchée).", "The four biggest apps and the other processes (approximate)."),
        ("Applis inactives, avec leur bouton Quitter.", "Inactive apps, each with a Quit button."),
        ("Nettoyer et Profond.", "Clean and Deep.")]
kf, ke = legend(keys)
def side(l, leg):
    return f'<div class="side"><div style="width:66mm;flex:none">{marked(lang_file("panel", l), marks)}</div><div style="flex:1">{leg}</div></div>'
d.add(title(("Démarrer", "Start"), ("Le panneau", "The panel")) + bi2(side("fr", kf), side("en", ke)), ("Démarrer", "Start"))

# 2
d.opener("2", ("Libérer la mémoire", "Freeing memory"),
         ("Nettoyage simple, nettoyage profond et nettoyage automatique.", "Simple clean, deep clean and automatic clean."),
         "clean.jpg", ("Nettoyage", "Cleaning"), right=True)

d.add(title(("Nettoyage", "Cleaning"), ("Nettoyer", "Clean")) +
      shot_side("cleaning",
                "<p>Cliquez sur <b>Nettoyer</b>. Aucun mot de passe n'est demandé.</p><p>L'anneau affiche la progression, et <b>Annuler</b> arrête la passe.</p><p>Elle dure 20 secondes au plus et s'arrête plus tôt si la pression, le swap ou la compression montent, ou s'il ne reste que la réserve de 2 Go.</p>",
                "<p>Click <b>Clean</b>. No password is asked.</p><p>The ring shows the progress, and <b>Cancel</b> stops the run.</p><p>It lasts 20 seconds at most and stops earlier if pressure, swap or compression rise, or if only the 2 GB reserve is left.</p>", width="58mm"),
      ("Nettoyage", "Cleaning"))

d.add(title(("Nettoyage", "Cleaning"), ("Résultat et nettoyage profond", "Result and deep clean")) +
      shot_side("result",
                "<p>Le gain en mémoire libre s'affiche au-dessus des boutons. Une notification le rappelle, si vous l'avez autorisée.</p><h4>Profond</h4><p>Le bouton <b>Profond</b> demande le mot de passe administrateur, lance <code>purge</code> puis une passe plus poussée : 40 secondes au plus, avec en plus un quart de la mémoire des applis dans la cible.</p><p>Si vous refusez le mot de passe, rien n'est lancé. Vous pouvez masquer ce bouton dans les réglages.</p>",
                "<p>The gain in free memory appears above the buttons. A notification repeats it, if you allowed notifications.</p><h4>Deep</h4><p>The <b>Deep</b> button asks for your administrator password, runs <code>purge</code>, then a stronger pass: 40 seconds at most, with a quarter of the app memory added to the target.</p><p>If you decline the password, nothing runs. You can hide this button in the settings.</p>", width="58mm"),
      ("Nettoyage", "Cleaning"))

d.add(title(("Nettoyage", "Cleaning"), ("Nettoyage automatique", "Automatic clean")) +
      text("Désactivé au départ. Activez-le dans <b>Réglages, Automatique</b>. Il lance un nettoyage simple quand la mémoire disponible passe sous le seuil (8 Go par défaut), avec un délai minimal entre deux passes (30 minutes par défaut).",
           "Off by default. Turn it on in <b>Settings, Automatic</b>. It runs a simple clean when available memory falls below the threshold (8 GB by default), with a minimum time between two runs (30 minutes by default).", tags=True) +
      h3(("Il ne se lance pas", "It does not run")) +
      bullets([("sous pression mémoire élevée ;", "under high memory pressure;"),
               ("dans les 10 minutes qui suivent une alerte du garde-fou ;", "within 10 minutes of a safeguard alert;"),
               ("si vous n'avez pas touché au Mac depuis plus de 20 minutes.", "if you have not touched the Mac for more than 20 minutes.")]),
      ("Nettoyage", "Cleaning"))

# 3
d.opener("3", ("Le garde-fou", "The safeguard"),
         ("Une surveillance pour éviter que le Mac se fige.", "A watch that helps keep the Mac from freezing."),
         "guard.jpg", ("Garde-fou", "Safeguard"))

d.add(title(("Garde-fou", "Safeguard"), ("Ce qu'il fait", "What it does")) +
      table((["Situation", "Réaction"], ["Situation", "Response"]),
            [(["Mémoire critique", "Alerte avec un bouton Quitter."], ["Critical memory", "Alert with a Quit button."]),
             (["Appli qui grossit de 3 Go en 30 s, mémoire déjà tendue", "Alerte avec le nom de l'appli."], ["App growing by 3 GB in 30 s while memory is tight", "Alert naming the app."]),
             (["Processus d'arrière-plan qui occupe le processeur pendant 30 s, Mac saturé", "Priorité baissée jusqu'à la fin de ce processus."], ["Background process holding the CPU for 30 s on a saturated Mac", "Priority lowered until that process ends."]),
             (["Calcul IA ou rendu quand la marge de mémoire fond", "Mise en pause, puis reprise."], ["AI or render job when the memory margin runs out", "Paused, then resumed."]),
             (["Urgence, si vous avez activé l'option", "Fermeture normale d'applis inactives."], ["Emergency, if you turned the option on", "Normal quit of inactive apps."])]) +
      note(("L'appli au premier plan n'est ni ralentie ni mise en pause. La fermeture automatique des applis inactives est désactivée au départ.",
            "The frontmost app is never slowed down or paused. Automatic quitting of inactive apps is off by default.")),
      ("Garde-fou", "Safeguard"))

d.add(title(("Garde-fou", "Safeguard"), ("Calculs lourds en pause", "Paused compute jobs")) +
      text(["Sont concernés les outils connus (Python, MLX, Ollama, Blender, ffmpeg, aerender, Whisper et d'autres) à partir de 1,5 Go, et tout processus sans interface à partir de 4 Go.",
            "La marge vaut un huitième de la mémoire du Mac, avec un minimum de 6 Go. Le calcul reprend quand la mémoire revient à 125 % de cette marge, et au plus tard après 90 secondes. Il reprend aussi si mCLEAN quitte."],
           ["This covers known tools (Python, MLX, Ollama, Blender, ffmpeg, aerender, Whisper and others) from 1.5 GB, and any process without a window from 4 GB.",
            "The margin is one eighth of the Mac's memory, 6 GB at least. The job resumes when memory is back at 125% of that margin, and after 90 seconds at the latest. It also resumes if mCLEAN quits."], tags=True) +
      h3(("Journal", "Log")) +
      text("Les décisions du garde-fou et les nettoyages sont notés dans <code>~/Library/Logs/mCLEAN/journal.log</code>.",
           "Safeguard decisions and cleans are written to <code>~/Library/Logs/mCLEAN/journal.log</code>."),
      ("Garde-fou", "Safeguard"))

# 4
d.opener("4", ("Réglages", "Settings"),
         ("Quatre onglets, ouverts par la roue du panneau ou le clic droit sur l'icône.", "Four tabs, opened from the gear in the panel or by right-clicking the icon."),
         "settings.jpg", ("Réglages", "Settings"), right=True)

def reglage(t, name, cap):
    d.add(title(("Réglages", "Settings"), t) + shot(name, cap, width="100mm"), ("Réglages", "Settings"))

reglage(("Général", "General"), "settings-general",
        ("Ouverture à la connexion, affichage dans la barre de menus (icône, texte ou les deux), bouton Profond, thème sombre, clair ou système, fréquence du relevé (1 à 30 s). Sans le pourcentage, le texte indique la mémoire disponible.",
         "Open at login, menu bar display (icon, text or both), Deep button, dark, light or system theme, refresh interval (1 to 30 s). With the percentage off, the text shows the available memory."))
reglage(("Automatique", "Automatic"), "settings-auto",
        ("Nettoyage automatique (seuil et délai), notification de fin, garde-fou et ses trois options.",
         "Automatic clean (threshold and delay), end notification, safeguard and its three options."))
reglage(("Applis inactives", "Inactive apps"), "settings-apps",
        ("Une appli est inactive quand elle n'a pas été au premier plan depuis le délai choisi (3 h par défaut, 1 à 24 h). Les notifications sont facultatives et concernent les applis de 200 Mo ou plus. Le Finder et les applis ignorées sont exclus.",
         "An app is inactive when it has not been frontmost for the chosen time (3 h by default, 1 to 24 h). Notifications are optional and concern apps of 200 MB or more. Finder and ignored apps are excluded."))
reglage(("Mises à jour", "Updates"), "settings-updates",
        ("« Installer automatiquement » (activé au départ) : une vérification par jour, contrôle de la signature, remplacement et relance, jamais pendant un nettoyage. Désactivé, mCLEAN ne vérifie plus seul : utilisez « Rechercher maintenant ».",
         "“Install automatically” (on by default): one check a day, signature verification, replacement and relaunch, never during a clean. When off, mCLEAN no longer checks on its own: use “Check now”."))

# 5
d.chapter("5", ("Questions et licence", "Questions and license"))
d.add(title(("Aide", "Help"), ("Questions fréquentes", "Common questions")) +
      table((["Question", "Réponse"], ["Question", "Answer"]),
            [(["Le gain est faible.", "Le cache était petit, ou la passe s'est arrêtée pour ne pas ralentir le Mac."], ["The gain is small.", "The file cache was small, or the run stopped to avoid slowing the Mac down."]),
             (["Aucune notification.", "Autorisez mCLEAN dans Réglages Système, Notifications."], ["No notifications.", "Allow mCLEAN in System Settings, Notifications."]),
             (["Quelle langue ?", "Celle du Mac : français, anglais, espagnol ou italien ; anglais sinon."], ["Which language?", "The Mac's: English, French, Spanish or Italian, with English as fallback."]),
             (["Un problème ?", "github.com/starbudweiser/mCLEAN/issues"], ["A problem?", "github.com/starbudweiser/mCLEAN/issues"])]) +
      identity("mCLEAN fait partie du DESKTOP MAC TOOLKIT. Licence MIT, sans garantie.", "mCLEAN is part of the DESKTOP MAC TOOLKIT. MIT license, no warranty."),
      ("Aide", "Help"))
