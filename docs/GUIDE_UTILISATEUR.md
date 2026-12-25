# mCLEAN : guide d'utilisation

Version 1.4.4. mCLEAN affiche la mémoire du Mac dans la barre de menus et la libère en un clic. Il faut macOS 14 ou plus récent.

## Installation

1. Téléchargez le zip de la [dernière version](https://github.com/starbudweiser/mCLEAN/releases/latest).
2. Décompressez-le et placez `mCLEAN.app` dans le dossier Applications.
3. Ouvrez l'appli. Un anneau apparaît dans la barre de menus, sans icône dans le Dock.

L'anneau montre la part de mémoire utilisée et passe à l'orange ou au rouge quand la pression monte. Un clic ouvre le panneau. Un clic droit ouvre le menu : Réglages, Rechercher les mises à jour, À propos, Quitter.

## Le panneau

<img src="img/panel-fr.png" width="320" alt="Panneau de mCLEAN">

- La mémoire disponible, puis sa répartition : processus, résidente, compressée, cache de fichiers, libre.
- La pression mémoire, le swap et l'historique de la mémoire utilisée.
- Les quatre applis les plus gourmandes et le reste des processus (valeur approchée).
- Les applis inactives, avec un bouton Quitter. Quitter envoie une demande normale : l'appli peut proposer d'enregistrer.
- La roue, en haut à droite, ouvre les réglages.

## Nettoyer

**Nettoyer** ne demande aucun mot de passe. mCLEAN réserve de la mémoire par paliers de 0,5 Go, ce qui pousse le cache de fichiers hors de la mémoire vive, puis la rend. La passe dure 20 secondes au plus. Elle s'arrête plus tôt si la pression, le swap ou la compression montent, ou s'il ne reste que la réserve de 2 Go. Le bouton Annuler l'interrompt. Le gain en mémoire libre s'affiche ensuite.

**Profond** demande le mot de passe administrateur, lance `purge`, puis une passe plus poussée (40 secondes au plus) qui vise aussi un quart de la mémoire des applis. Si vous refusez le mot de passe, rien n'est lancé.

macOS peut déjà récupérer le cache de fichiers à la demande : le nettoyage le rend libre tout de suite, sans ajouter de mémoire au Mac.

## Nettoyage automatique

Il est désactivé au départ. Il lance un nettoyage simple quand la mémoire disponible passe sous le seuil (8 Go par défaut), avec un délai minimal entre deux passes (30 minutes par défaut). Il ne se lance pas sous pression élevée, ni dans les 10 minutes qui suivent une alerte du garde-fou, ni quand le Mac est inutilisé depuis plus de 20 minutes.

## Garde-fou

Activé au départ, il surveille la mémoire et le processeur.

- Mémoire critique : alerte avec un bouton Quitter.
- Appli qui grossit de 3 Go en 30 secondes quand la mémoire est déjà tendue : alerte.
- Processus d'arrière-plan qui occupe le processeur pendant 30 secondes sur un Mac saturé : priorité baissée jusqu'à la fin de ce processus.
- Calcul IA ou rendu quand la marge de mémoire fond (un huitième de la mémoire, 6 Go au minimum) : mise en pause. Sont concernés les outils connus (Python, MLX, Ollama, Blender, ffmpeg et d'autres) à partir de 1,5 Go, et tout processus sans interface à partir de 4 Go. La reprise a lieu quand la mémoire revient à 125 % de la marge, au plus tard après 90 secondes, ou à la fermeture de mCLEAN.
- En urgence, fermeture des applis inactives : option désactivée au départ.

L'appli au premier plan n'est ni ralentie ni mise en pause. Les décisions sont notées dans `~/Library/Logs/mCLEAN/journal.log`.

## Réglages

| Onglet | Contenu |
| --- | --- |
| Général | Ouverture à la connexion, barre de menus (icône, texte ou les deux), pourcentage, bouton Profond, thème, fréquence du relevé (1 à 30 s) |
| Automatique | Nettoyage automatique, seuil, délai, notification de fin, garde-fou |
| Applis inactives | Affichage, notifications (applis de 200 Mo ou plus), délai (3 h par défaut), applis ignorées |
| Mises à jour | Installation automatique, version installée, recherche |

<img src="img/settings-auto-fr.png" width="440" alt="Onglet Automatique">

## Mises à jour

Avec « Installer automatiquement » (activé au départ), mCLEAN vérifie une fois par jour la dernière version publiée sur GitHub, contrôle le paquet et sa signature, remplace l'appli et la relance, jamais pendant un nettoyage. Si vous désactivez ce réglage, la vérification automatique s'arrête aussi : utilisez « Rechercher maintenant ».

## Aide

L'appli suit la langue du Mac : français, anglais, espagnol ou italien, et l'anglais dans les autres cas. Si les notifications n'arrivent pas, autorisez mCLEAN dans Réglages Système, Notifications. Pour signaler un problème : [Issues GitHub](https://github.com/starbudweiser/mCLEAN/issues).

mCLEAN est sous licence MIT, fourni en l'état et sans garantie. Il est inspiré de Memory Cleaner d'AppYogi, sans lien avec ses auteurs.
