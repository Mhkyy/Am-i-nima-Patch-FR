# Contribuer

## Signaler une erreur de traduction ou un bug

Ouvre une *issue* avec :
- une capture d'écran,
- l'endroit où ça se produit (menu, option, moment de la partie), sans spoiler dans le titre,
- ce que tu proposes à la place, si tu as une idée.

## Corriger un texte

Les dialogues sont dans `traductions/dialogues/*.tsv`, au format `numéro<TAB>texte français`.
Les textes du menu et des infobulles sont dans `traductions/ui_map.py`, les mots dans `traductions/newkw.py`.
Ouvre une *pull request* avec ta correction, ou une issue si tu ne veux pas toucher aux fichiers.

Règles de ton :
- tutoiement, comme à l'écran en anglais ;
- le personnage joué est une fille ;
- « Stranger » devient « Inconnue » partout ;
- garder les balises (`<b>`, `<i>`, `<color=...>`) telles quelles.

## Reconstruire le patch

La chaîne de fabrication est dans `outils/` (Python 3, UnityPy, lz4, bsdiff4) :
`patch_all.py`, `patch_ui.py`, `patch_node.py`, `patch_scenes.py`, `patch_search.py`, `buildB.py`, `build_bundle.py`, puis `mkpatch.py` produit `vf.patch`.
Elle lit tes fichiers de jeu d'origine : aucune donnée du jeu n'est stockée dans le dépôt.
