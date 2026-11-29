# Am I Nima : traduction française

Traduction française (VF) non officielle du jeu **Am I Nima** sur Steam.

Version 0.9 bêta · testée sur le jeu 1.0.6 · Windows · code sous licence MIT

## Installation

Il faut posséder le jeu. Ce dépôt ne contient **aucun fichier du jeu**.

1. Téléchargez `Am_I_Nima_VF_v0.9.zip` dans l'onglet [Releases](../../releases/latest).
2. Fermez le jeu et dézippez l'archive où vous voulez.
3. Double-cliquez sur `INSTALLER.bat`. Le dossier du jeu est cherché automatiquement.
4. Attendez « Installation terminée », puis lancez le jeu.

Vos sauvegardes ne sont pas touchées.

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

### Compiler soi-même

Si vous préférez ne pas télécharger un `.exe` fourni par quelqu'un d'autre, vous pouvez le compiler vous-même à partir du code source :

```bash
# Linux / macOS
gcc -O2 -o vfpatch src/vfpatch.c

# Windows (MinGW-w64)
x86_64-w64-mingw32-gcc -O2 -static -o vfpatch.exe src/vfpatch.c

# utilisation (vf.patch se trouve dans le dossier outils du zip de la release)
vfpatch install   "<dossier du jeu>/Am I Nima_Data" vf.patch
vfpatch uninstall "<dossier du jeu>/Am I Nima_Data" vf.patch
```

Les textes français sont dans [`traductions/`](traductions). Les scripts de [`outils/`](outils) (Python, UnityPy, lz4, bsdiff4) lisent vos propres fichiers de jeu, y remplacent les textes et produisent `vf.patch`. Ils sont publiés tels quels, pas encore nettoyés, avec des chemins propres à ma machine.

## Limites connues

Ces éléments restent en anglais parce qu'ils dépendent du code du jeu et pas de ses textes :

- l'ordre alphabétique de la liste de mots (le tri se fait sur les noms anglais) ;
- la liste déroulante du filtre de mots ;
- dans l'historique des dialogues, les noms (YOU, MOM) et « mins ago ».

Il reste aussi des textes à traduire ou à relire, le travail continue.

## Notes de version

| Version | Contenu |
|---|---|
| **0.9** | Menu principal entièrement en français. Polices ajustées sur l'écran « Charger » et dans la fenêtre de retour au menu principal. Installeur sans fichier du jeu, avec sauvegarde et désinstallation. |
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
# Am I Nima : traduction française

Traduction française non officielle du jeu **Am I Nima** sur Steam.

Version 0.9 bêta · testée sur le jeu 1.0.6 · Windows ·

## Installation

Il faut posséder le jeu. Ce dépôt ne contient **aucun fichier du jeu**.

1. Télécharge `Am_I_Nima_VF_v0.9.zip` dans l'onglet [Releases](../../releases/latest).
2. Ferme le jeu et dézippe l'archive où tu veux.
3. Lance `INSTALLER.bat`. Le dossier du jeu est cherché tout seul, sinon colle son chemin quand on te le demande.
4. Attends « Installation terminée », puis lance le jeu.

Tes sauvegardes ne sont pas touchées.

- **Désinstaller** : `DESINSTALLER.bat` remet les fichiers d'origine. « Vérifier l'intégrité des fichiers » dans Steam fonctionne aussi.
- **Après une mise à jour du jeu** : Steam peut effacer la traduction, relance simplement `INSTALLER.bat`.

## Comment ça marche

Le jeu n'a pas de menu de langue pour le français : le mod remplace donc l'anglais.

- L'installeur **ne copie aucun fichier du jeu**. Il sauvegarde tes fichiers (`*.backup_vf`), puis applique dessus un fichier de différences, `vf.patch`.
- Avant de toucher à quoi que ce soit, il vérifie les empreintes CRC32 de tes fichiers. Si la version du jeu ne correspond pas, il s'arrête.
- Il modifie quatre fichiers : `data.unity3d`, `catalog.json` et deux fichiers de localisation de `Am I Nima_Data`.
- Le programme qui fait ce travail, [`src/vfpatch.c`](src/vfpatch.c), est un seul fichier C sans dépendance, lisible en quelques minutes.

### Tout vérifier ou le faire soi-même

Tu n'as pas à faire confiance à l'exécutable de la release, tu peux le compiler toi-même :

```bash
# Linux / macOS
gcc -O2 -o vfpatch src/vfpatch.c

# Windows (MinGW-w64)
x86_64-w64-mingw32-gcc -O2 -static -o vfpatch.exe src/vfpatch.c

# utilisation (vf.patch se trouve dans le dossier outils du zip de la release)
vfpatch install   "<dossier du jeu>/Am I Nima_Data" vf.patch
vfpatch uninstall "<dossier du jeu>/Am I Nima_Data" vf.patch
```

Les textes français sont dans [`traductions/`](traductions). Les scripts de [`outils/`](outils) (Python, UnityPy, lz4, bsdiff4) lisent tes propres fichiers de jeu, y remplacent les textes et produisent `vf.patch`. Ils sont publiés tels quels, pas encore nettoyés, avec des chemins propres à ma machine. Détails dans [CONTRIBUER.md](CONTRIBUER.md).

## Limites connues

Ces éléments restent en anglais parce qu'ils dépendent du code du jeu et pas de ses textes :

- l'ordre alphabétique de la liste de mots (le tri se fait sur les noms anglais) ;
- la liste déroulante du filtre de mots ;
- dans l'historique des dialogues, les noms (YOU, MOM) et « mins ago ».

Il reste aussi des textes à traduire ou à relire, le travail continue.

## Notes de version

| Version | Contenu |
|---|---|
| **0.9** | Menu principal entièrement en français. Polices ajustées sur l'écran « Charger » et dans la fenêtre de retour au menu principal. Installeur sans fichier du jeu, avec sauvegarde et désinstallation. |
| 0.8 | Environ 90 mots manquants ajoutés, recherche en français, « Écraser ? », choix Oui / Non, accents en italique, corrections de plusieurs phrases. |
| 0.5 à 0.7 | Menus, options, infobulles, tutoriels, crédits, fenêtres de confirmation. |
| 0.1 à 0.4 | Premiers essais : dialogues, mots du cerveau, installation avec sauvegarde. |

Choix de traduction : tutoiement, personnage jouable au féminin, « Stranger » traduit par « Inconnue » partout. Une dizaine de versions de test ont précédé cette publication.

## Comment la traduction a été faite

J'ai utilisé **Claude** (l'IA d'Anthropic) pour accéder aux textes du jeu, rangés dans des fichiers de données, et pour les traduire. Il a aussi servi à écrire l'installeur et les scripts de ce dépôt.

Je relis et j'améliore la traduction au fil de mes parties, elle n'est donc pas parfaite. **Si quelqu'un veut reprendre, relire ou corriger, c'est ouvert et bienvenu** : voir [CONTRIBUER.md](CONTRIBUER.md).

## Licence

- Le code (`src/`, `outils/`) est sous licence MIT.
- Les textes français sont publiés pour un usage personnel avec une copie légale du jeu.
- *Am I Nima* appartient à ses auteurs (HO! Games). Ce projet n'est ni affilié ni approuvé par eux. S'ils souhaitent que le dépôt soit retiré, il le sera.
<h1 align="center">Am I Nima : traduction française</h1>

<p align="center">
Traduction française (VF) non officielle du jeu <b>Am I Nima</b> sur Steam.<br>
Tutoiement, personnage jouable au féminin, même ton que la version anglaise.
</p>

<p align="center">
<b>Version 0.9 bêta</b> · testée sur le jeu 1.0.6 · Windows · code sous licence MIT
</p>

---

## Installation

> Il faut posséder le jeu. Ce dépôt ne contient **aucun fichier du jeu**.

1. Télécharge **`Am_I_Nima_VF_v0.9.zip`** dans l'onglet [Releases](../../releases/latest).
2. Ferme le jeu et dézippe l'archive où tu veux.
3. Double-clique sur **`INSTALLER.bat`**. Le dossier du jeu est cherché tout seul ; sinon colle son chemin quand on te le demande.
4. Attends « Installation terminée » et lance le jeu.

Tes sauvegardes ne sont pas touchées.

**Désinstaller** : `DESINSTALLER.bat` remet les fichiers d'origine. « Vérifier l'intégrité des fichiers » dans Steam fonctionne aussi.
**Après une mise à jour du jeu** : Steam peut effacer la traduction, relance simplement `INSTALLER.bat`.

## Comment ça marche, et pourquoi tu peux t'y fier

Le jeu n'a pas de menu de langue pour le français : le mod remplace donc l'anglais.

- L'installeur **ne copie aucun fichier du jeu**. Il garde une sauvegarde de tes fichiers (`*.backup_vf`), puis applique dessus un fichier de différences, `vf.patch`.
- Avant de toucher à quoi que ce soit, il compare les empreintes CRC32 de tes fichiers à celles de la version attendue. Si elles ne correspondent pas, il s'arrête.
- Il modifie quatre fichiers : `Am I Nima_Data/data.unity3d`, `StreamingAssets/aa/catalog.json` et deux fichiers de localisation du même dossier.
- Le programme qui fait ce travail, [`src/vfpatch.c`](src/vfpatch.c), est **un seul fichier C, sans dépendance**. Tu peux le lire en quelques minutes.

### Le compiler toi-même

Tu n'as pas à faire confiance à l'exécutable de la release : compile-le.

```bash
# Linux / macOS
gcc -O2 -o vfpatch src/vfpatch.c

# Windows, avec MinGW-w64
x86_64-w64-mingw32-gcc -O2 -static -o vfpatch.exe src/vfpatch.c

# utilisation
vfpatch install   "<dossier du jeu>/Am I Nima_Data" outils/vf.patch
vfpatch uninstall "<dossier du jeu>/Am I Nima_Data" outils/vf.patch
```

Sous Linux ou sur Steam Deck, le même programme s'utilise sur le dossier `Am I Nima_Data` du jeu.

### Refaire le patch depuis les sources

Les textes français sont dans [`traductions/`](traductions). Les scripts de [`outils/`](outils) (Python, UnityPy, lz4, bsdiff4) lisent **tes propres fichiers de jeu**, y remplacent les textes et produisent `vf.patch`. Rien du jeu n'est stocké ici. Détails dans [CONTRIBUER.md](CONTRIBUER.md).

> Les scripts sont ceux utilisés pendant le travail, tels quels. Ils ne sont pas encore nettoyés et contiennent des chemins propres à ma machine. Ils sont publiés pour la transparence et pour permettre une reprise.

## Ce qui est traduit

| Élément | État |
|---|---|
| Dialogues et narration | traduits |
| Menus, options, infobulles, tutoriels, crédits | traduits |
| Mots du cerveau et leur recherche | traduits, la recherche fonctionne en français |
| Choix Oui / Non, fenêtres de confirmation | traduits |
| Polices et débordements de texte | ajustés au fur et à mesure |

## Limites connues

- La liste déroulante du filtre de mots reste en anglais (c'est du code du jeu).
- Le tri alphabétique se fait sur les mots anglais, comme dans le jeu de base.
- Dans l'historique des dialogues, les noms (YOU, MOM) et « mins ago » restent en anglais.
- Quelques lettres rares peuvent manquer dans certaines polices manuscrites.

Je ne fais volontairement aucun commentaire sur l'histoire : j'ai testé en rejouant le jeu depuis le début, pour ne pas me gâcher la surprise.

## Notes de version

| Version | Contenu |
|---|---|
| **0.9** | Menu principal entièrement en français. Polices réduites sur l'écran « Charger » et dans la fenêtre de retour au menu principal. Installeur sans fichier du jeu (patch de différences), sauvegarde et désinstallation. |
| 0.8 | Mots manquants ajoutés (environ 90), recherche en français, « Écraser ? », choix Oui / Non, accents en italique dans les polices manuscrites, corrections de plusieurs phrases. |
| 0.5 à 0.7 | Menus, options, infobulles, tutoriels, crédits et fenêtres de confirmation. « Stranger » devient « Inconnue » partout. |
| 0.1 à 0.4 | Premiers essais : dialogues, puis mots du cerveau, puis installation avec sauvegarde. |

Il y a eu une dizaine de versions de test avant cette première publication, chacune relancée sur une nouvelle partie.

## Reste à faire

- [ ] Traduire les noms d'interlocuteurs et « mins ago » de l'historique des dialogues
- [ ] Trier le dictionnaire sur les mots français
- [ ] Traduire la liste déroulante du filtre de mots
- [ ] Vérifier les lettres manquantes (œ, majuscules accentuées, guillemets) dans toutes les polices
- [ ] Relecture complète par d'autres joueurs
- [ ] Nettoyer et documenter les scripts de fabrication
- [ ] Une version pour chaque mise à jour du jeu

## Comment la traduction a été faite

J'ai utilisé **Claude** (l'IA d'Anthropic) pour deux choses : accéder aux textes du jeu, qui sont rangés dans des fichiers de données, et les traduire. Il a aussi servi à écrire l'installeur et les scripts de ce dépôt.

Je relis et j'améliore la traduction au fil de mes parties, elle n'est donc pas parfaite et va évoluer. **Si quelqu'un veut reprendre, relire ou corriger, c'est ouvert et bienvenu** : voir [CONTRIBUER.md](CONTRIBUER.md).

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `src/vfpatch.c` | le programme d'installation |
| `traductions/` | textes français : dialogues (`dialogues/*.tsv`), table Ink (`ink_fr.json`), interface (`ui_map.py`), mots (`newkw.py`), glossaire |
| `outils/` | scripts de fabrication du patch |
| `CONTRIBUER.md` | comment signaler une erreur ou proposer une correction |

## Licence et mentions

- Le code (`src/`, `outils/`) est sous licence MIT.
- Les textes français sont publiés pour un usage personnel avec une copie légale du jeu.
- *Am I Nima* appartient à ses auteurs (HO! Games). Ce projet n'est ni affilié ni approuvé par eux. S'ils souhaitent que le dépôt soit retiré, il le sera.
