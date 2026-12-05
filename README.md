# Am I Nima : traduction française

Traduction française (VF) non officielle du jeu **Am I Nima** sur Steam.

Version 0.12 bêta · Pour le jeu 1.0.8 · Windows · code sous licence MIT

## Installation

Il faut posséder le jeu. Ce dépôt ne contient **aucun fichier du jeu**.

1. Téléchargez `Am_I_Nima_VF_v0.12.zip` dans l'onglet [Releases](../../releases/latest).
2. Fermez le jeu et dézippez l'archive où vous voulez.
3. Double-cliquez sur `INSTALLER.bat`. Le dossier du jeu est cherché automatiquement.
4. Attendez « Installation terminée », puis lancez le jeu.

Vos sauvegardes ne sont pas touchées.

**Cette version est pour le jeu en version 1.0.8.** Si votre jeu est resté en 1.0.6, utilisez la [version 0.10](../../releases/tag/v0.10).

**Si le dossier du jeu n'est pas trouvé**, le programme demande son emplacement. Dans Steam, faites un clic droit sur *Am I Nima*, puis *Gérer*, puis *Parcourir les fichiers locaux*. Ensuite, au choix :

- glissez ce dossier **dans la fenêtre noire** de l'installeur, le chemin s'écrit tout seul, puis appuyez sur Entrée ;
- ou glissez ce dossier **directement sur `INSTALLER.bat`**.

**Désinstaller** : `DESINSTALLER.bat` remet les fichiers d'origine (même principe pour indiquer le dossier). « Vérifier l'intégrité des fichiers » dans Steam fonctionne aussi.

**Après une mise à jour du jeu** : Steam peut effacer la traduction, relancez simplement `INSTALLER.bat`.

## Comment ça marche

Le jeu n'a pas de menu de langue pour le français : le mod remplace donc l'anglais.

- L'installeur **ne copie aucun fichier du jeu**. Il sauvegarde vos fichiers (`*.backup_vf`), puis applique dessus un fichier de différences, `vf.patch`.
- Avant de toucher à quoi que ce soit, il vérifie les empreintes CRC32 de vos fichiers. Si la version du jeu ne correspond pas, il s'arrête.
- Il modifie quatre fichiers : `data.unity3d`, `catalog.json` et deux fichiers de localisation de `Am I Nima_Data`.
- Le programme qui fait ce travail, [`src/vfpatch.c`](src/vfpatch.c), est un seul fichier C sans dépendance, lisible en quelques minutes.

### Sans télécharger le zip ni l'exe

Si vous préférez ne rien télécharger de précompilé, tout peut se faire à partir de ce dépôt :

1. Téléchargez le dépôt : bouton vert **Code**, puis **Download ZIP** (ou `git clone`).
2. Lisez, puis compilez vous-même le programme à partir de [`src/vfpatch.c`](src/vfpatch.c). Sous Windows, il faut un compilateur comme MinGW-w64 (par exemple via MSYS2) :

```bash
# Windows (MinGW-w64)
x86_64-w64-mingw32-gcc -O2 -static -o vfpatch.exe src/vfpatch.c

# Linux / macOS
gcc -O2 -o vfpatch src/vfpatch.c
```

3. Placez le `vfpatch.exe` obtenu dans le dossier [`installeur/outils/`](installeur/outils), à côté de `vf.patch`.
4. Lancez `installeur/INSTALLER.bat` : il fonctionne exactement comme celui du zip de la release.

Sous Linux ou sur Steam Deck, pas besoin des `.bat` :

```bash
./vfpatch install   "<dossier du jeu>/Am I Nima_Data" installeur/outils/vf.patch
./vfpatch uninstall "<dossier du jeu>/Am I Nima_Data" installeur/outils/vf.patch
```

`vf.patch` est un fichier de différences : il ne contient aucun fichier du jeu, seulement les changements à appliquer sur votre propre copie. Plus de détails dans [`installeur/COMPILER.txt`](installeur/COMPILER.txt).

Les textes français sont dans [`traductions/`](traductions). Les scripts de [`outils/`](outils) (Python, UnityPy, lz4, bsdiff4) lisent vos propres fichiers de jeu, y remplacent les textes et produisent `vf.patch`. Ils sont publiés tels quels, pas encore nettoyés, avec des chemins propres à ma machine.

## Limites connues

Ces éléments restent en anglais parce qu'ils dépendent du code du jeu et pas de ses textes :

- l'ordre alphabétique de la liste de mots (le tri se fait sur les noms anglais) ;
- la liste déroulante du filtre de mots ;
- dans l'historique des dialogues, les noms (YOU, MOM) et « mins ago » ;
- les valeurs de certaines listes déroulantes (par exemple « Medium » pour la vitesse du texte, « Fullscreen Borderless » pour le mode d'écran) et « hours ago » dans la fenêtre de retour au menu principal.

Il reste aussi des textes à traduire ou à relire, le travail continue.

### Bug connu du jeu (pas de la traduction)

<details>
<summary><b>⚠️⚠️⚠️ SPOILER ALERT ⚠️⚠️⚠️ — cliquez ici seulement si vous avez déjà joué : un bug d'affichage lié à l'histoire</b></summary>

<br>

Lorsqu'on **réinitialise une boucle** pendant l'histoire, l'écran peut rester noir : on voit les mots à gauche, les dialogues en bas et les icônes en haut, mais ni l'image au centre ni le cerveau à droite. La scène d'introduction (avec la mère au fond de la pièce) ne s'affiche alors pas.

**Ce n'est pas causé par la traduction** : le même problème a été constaté avec le fichier principal du jeu d'origine, sans le patch.

**Contournement** : sauvegarder, puis recharger la sauvegarde. La scène s'affiche alors normalement.

</details>

## Notes de version

| Version | Contenu |
|---|---|
| **0.12** | Six choix de dialogue restés en anglais sont traduits (par exemple « Look at the spike » devient « Regarder le pic. »). Les choix « Yes / No » de certains dialogues sont traduits en « Oui / Non ». Le bouton « Passer » des dialogues ne passe plus à la ligne. Testée sur une première partie jouée en entier, pas encore sur toutes les fins. |
| 0.11 | Mise à jour pour le jeu 1.0.8 : les textes corrigés par les développeurs sont de nouveau traduits. Quelques mots du cerveau qui restaient en anglais sont traduits (Loyauté, Vide, Serrure…). Testée seulement au lancement et sur quelques écrans. |
| 0.10 | Menu de pause (Échap) : ornements recalés autour des mots français. Fenêtre « Retourner au menu principal ? » et texte « Chargement… » mieux ajustés. Paramètres traduits (tutoriels, passer, volumes audio, anticrénelage). |
| 0.9 | Menu principal entièrement en français. Polices ajustées sur l'écran « Charger » et dans la fenêtre de retour au menu principal. Installeur sans fichier du jeu, avec sauvegarde et désinstallation. |
| 0.8 | Environ 90 mots manquants ajoutés, recherche en français, « Écraser ? », choix Oui / Non, accents en italique, corrections de plusieurs phrases. |
| 0.5 à 0.7 | Menus, options, infobulles, tutoriels, crédits, fenêtres de confirmation. |
| 0.1 à 0.4 | Premiers essais : dialogues, mots du cerveau, installation avec sauvegarde. |

Choix de traduction : tutoiement, personnage jouable au féminin, « Stranger » traduit par « Inconnue » partout. Une dizaine de versions de test ont précédé cette publication.

## Comment la traduction a été faite

J'ai utilisé **Claude** (l'IA d'Anthropic) pour accéder aux textes du jeu, rangés dans des fichiers de données, et pour les traduire. Il a aussi servi à écrire l'installeur et les scripts de ce dépôt.

Je relis et j'améliore la traduction au fil de mes parties, elle n'est donc pas parfaite.

## Participer

Toute aide est la bienvenue, même sans savoir programmer :

- **signaler une erreur de traduction ou un texte resté en anglais**, avec une capture d'écran, dans l'onglet *Issues* ;
- **proposer une correction** en modifiant directement un fichier de `traductions/` depuis GitHub ;
- **relire** une partie de la traduction ;
- **reprendre le projet** si je ne peux plus le suivre : tout est libre, les textes comme le code.

Le détail est dans [CONTRIBUER.md](CONTRIBUER.md).

## Licence

- Le code (`src/`, `outils/`) est sous licence MIT.
- Les textes français sont publiés pour un usage personnel avec une copie légale du jeu.
- *Am I Nima* appartient à ses auteurs (HO! Games). Ce projet n'est ni affilié ni approuvé par eux. S'ils souhaitent que le dépôt soit retiré, il le sera.
