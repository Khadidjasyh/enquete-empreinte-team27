# Enquête : L'interro a fuité (Team 27)

## Résultat
Coupable : Team 10, clé LAVANDE (score 0,709). Code : ZLABIA

## Lancer le programme
    python3 -m pip install opencv-python
    python3 enquete.py

## Scores (seuil : 0,60)
| Empreinte | Score | Angle |
|---|---|---|
| team10_LAVANDE.png | 0.709 | -21 |
| team22_PECHER.png | 0.409 | -27 |
| team4_OLIVIER.png | 0.336 | 33 |
| team27_COTON.png | 0.309 | 42 |
| team47_HETRE.png | 0.276 | -57 |
| team46_FUSAIN.png | 0.263 | -33 |

## Piège
La trace a un propriétaire dans la promo : ce n'est donc pas un faux doigt.
Le risque restant est le faux jumeau : une empreinte qui ressemble à la trace
à l'oeil mais obtient un score plus bas. On se fie donc au score et au seuil,
pas à la ressemblance visuelle. Seule team10_LAVANDE dépasse 0,60 parmi les
empreintes testées ; la suivante (team22_PECHER) n'atteint que 0,409.

## Bonus : empreinte du coupable annotée
![Empreinte du coupable](coupable_annote.png)

## Déchiffrement (Vigenère, clé LAVANDE)
MESSAGE SECRET : IL FAUT TOUJOURS CONSERVER SA CLE PRIVEE ET JAMAIS LE SUJET DES AUTRES. LE CODE EST ZLABIA.
