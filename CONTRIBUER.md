# Participer

Le projet est libre : vous pouvez corriger, relire ou même le reprendre à votre compte.

## Signaler une erreur

Ouvrez une *issue* (onglet **Issues**, bouton **New issue**) en indiquant :

- une capture d'écran ;
- l'endroit où cela se produit (menu, option, moment de la partie) ;
- si possible, ce que vous proposez à la place.

Évitez de mettre des révélations sur l'histoire dans le titre.

## Corriger un texte

Les textes se trouvent dans [`traductions/`](traductions) :

| Fichier | Contenu |
|---|---|
| `dialogues/*.tsv` | dialogues et narration, une ligne par texte : numéro, tabulation, texte français |
| `ui_map.py` | menus, options, infobulles, tutoriels, crédits |
| `newkw.py` | mots du cerveau |
| `glossary.json` | termes récurrents |

Pour proposer une correction sans rien installer : ouvrez le fichier sur GitHub, cliquez sur le crayon (*Edit*), modifiez, puis validez. GitHub propose alors de créer une *pull request*, que je pourrai relire.

Quelques règles :

- tutoiement, comme dans le jeu en anglais ;
- le personnage joué est une fille ;
- « Stranger » devient « Inconnue » partout ;
- laissez les balises (`<b>`, `<i>`, `<color=...>`) telles quelles.

## Reconstruire le patch

La chaîne de fabrication est dans [`outils/`](outils) (Python 3, UnityPy, lz4, bsdiff4) : `patch_all.py`, `patch_ui.py`, `patch_node.py`, `patch_scenes.py`, `patch_search.py`, `buildB.py`, `build_bundle.py`, puis `mkpatch.py` produit `vf.patch`.

Ces scripts lisent vos propres fichiers de jeu, aucune donnée du jeu n'est stockée dans le dépôt. Ils sont publiés tels quels, avec des chemins propres à ma machine à adapter.
