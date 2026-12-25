"""mCLEAN, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("La mémoire du Mac, lisible d'un coup d'œil dans la barre de menus et libérée en un clic.",
         "Your Mac's memory, readable at a glance in the menu bar and freed in one click."))
d.toc()

d.opener("1", ("Pourquoi mCLEAN", "Why mCLEAN"),
         ("Quand le Mac ralentit, on veut savoir ce qui occupe la mémoire. mCLEAN l'affiche dans la barre de menus, avec les applis les plus lourdes.",
          "When the Mac slows down, you want to know what is using its memory. mCLEAN shows it in the menu bar, along with the heaviest apps."),
         "why.jpg", ("Présentation", "Overview"))

def panneau(fr, en, name="panel", width="60mm"):
    return shot_side(name, fr, en, width=width)

d.add("<style>.shot img{display:block}</style>" + title(("Présentation", "Overview"), ("Un panneau, tout l'essentiel", "One panel with the essentials")) +
      panneau("<p>Cliquez sur l'icône de la barre de menus.</p><p>Vous voyez la mémoire disponible, sa répartition, la pression mémoire et le swap.</p><p>En dessous viennent les quatre applis les plus gourmandes et les applis inactives, chacune avec un bouton <b>Quitter</b>.</p>",
              "<p>Click the icon in the menu bar.</p><p>You see the available memory, its breakdown, memory pressure and swap.</p><p>Below are the four biggest apps and the inactive apps, each of the latter with a <b>Quit</b> button.</p>"),
      ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mCLEAN", "What mCLEAN does")) +
      cards([("Nettoyer", "Pousse le cache de fichiers hors de la mémoire vive, sans mot de passe.",
              "Clean", "Pushes the file cache out of RAM, with no password."),
             ("Nettoyage profond", "Ajoute la commande <code>purge</code> de macOS (mot de passe administrateur) et vise aussi une partie de la mémoire des applis.",
              "Deep clean", "Adds the macOS <code>purge</code> command (administrator password) and also targets part of the app memory."),
             ("Garde-fou", "Vous prévient quand la mémoire devient critique et peut mettre en pause un calcul lourd.",
              "Safeguard", "Warns you when memory gets critical and can pause a heavy compute job."),
             ("Applis inactives", "Repère les applis que vous n'utilisez plus depuis un moment.",
              "Inactive apps", "Spots the apps you have not used for a while.")]),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Le nettoyage avance par petits paliers et s'arrête dès que le système commence à en souffrir.",
          "Cleaning moves in small steps and stops as soon as the system starts to suffer."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("Un nettoyage, étape par étape", "A clean, step by step")) +
      steps([("<b>Réserver.</b> mCLEAN demande de la mémoire au système par paliers de 0,5 Go, ce qui l'oblige à évincer le cache de fichiers.",
              "<b>Allocate.</b> mCLEAN asks the system for memory in 0.5 GB steps, which forces it to evict the file cache."),
             ("<b>Vérifier.</b> Avant chaque palier, l'appli relit la pression, le swap, la compression, la réserve de 2 Go et le temps écoulé.",
              "<b>Check.</b> Before each step, the app rereads pressure, swap, compression, the 2 GB reserve and the elapsed time."),
             ("<b>Rendre.</b> Toute la mémoire réservée est libérée. Le panneau indique le gain en mémoire libre.",
              "<b>Release.</b> All the allocated memory is given back. The panel reports the gain in free memory.")]) +
      note(("Le cache de fichiers est déjà récupérable par macOS à la demande. Le nettoyage le rend libre tout de suite ; il n'ajoute pas de mémoire au Mac.",
            "macOS can already reclaim the file cache on demand. Cleaning makes it free right away; it does not add memory to your Mac.")),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de mCLEAN.", "Technical facts and the limits of mCLEAN."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.4.4, licence MIT"], ["Version", "1.4.4, MIT license"]),
             (["Système", "macOS 14 ou plus récent"], ["System", "macOS 14 or later"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "English, French, Spanish, Italian"]),
             (["Distribution", "signée Developer ID et notarisée par Apple"], ["Distribution", "Developer ID signed and notarized by Apple"]),
             (["Réseau", "GitHub, pour les mises à jour"], ["Network", "GitHub, for updates"])]) +
      h3(("À savoir", "Good to know")) +
      bullets([("Sous pression élevée, aucun nettoyage automatique ne se lance.", "No automatic clean starts under high pressure."),
               ("Le bouton Quitter envoie une demande normale : l'appli peut proposer d'enregistrer.", "The Quit button sends a normal quit request, so the app can offer to save."),
               ("mCLEAN est inspiré de <i>Memory Cleaner</i> d'AppYogi, sans lien avec ses auteurs.", "mCLEAN is inspired by AppYogi's <i>Memory Cleaner</i>, not affiliated with its authors.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mCLEAN fait partie du DESKTOP MAC TOOLKIT.", "mCLEAN is part of the DESKTOP MAC TOOLKIT.") +
      text(["Publié sous <b>licence MIT</b>, en l'état et sans garantie. Code source : <b>github.com/starbudweiser/mCLEAN</b>."],
           ["Released under the <b>MIT license</b>, as is and without warranty. Source code: <b>github.com/starbudweiser/mCLEAN</b>."], tags=True) +
      note(("<b>Soutenir le projet</b> (facultatif, sans contrepartie) : github.com/sponsors/starbudweiser.",
            "<b>Support the project</b> (optional, no reward expected): github.com/sponsors/starbudweiser.")) +
      stats([("1", ("clic pour nettoyer", "click to clean")), ("4", ("langues", "languages")), ("14<small>+</small>", ("version de macOS", "macOS version"))]),
      ("Licence", "License"))
