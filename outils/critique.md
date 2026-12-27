# Critique DA : 31 images lues, zoomées ×2 à ×4, comparées aux planches photos/ (arbres, lacs, roches, cumulus)

Coordonnées en pixels sur 1280×720, à ±10 px. Je n'ai pas lu le code : les causes notées « probable » sont des hypothèses à vérifier. Mes recadrages sont dans `/tmp/claude-0/s/766091449422/scratchpad/critique/zoom/`.

**Ce qui marche (2 lignes)**
- L'herbe haute de prairie en lumière rasante et la perspective aérienne verte de `C_pre_matin` et `C_aube`.
- Les palettes par saison sont identifiables immédiatement.

**3 plus faibles** : `C_foret`, `C_montagne`, `C_lac_soir`
- `C_foret` : aucune forêt, une paroi floue et une mare laiteuse.
- `C_montagne` : aucune montagne, un aplat orange sur 85 % du cadre.
- `C_lac_soir` : aucun lac, la caméra est dans un feuillage.

**3 plus fortes** : `jeu_marche`, `C_aube`, `C_verger` (les défauts listés plus bas s'y appliquent quand même)

---

## GRAVITÉ 5 : vu dans les 2 premières secondes

**1. Caméra noyée dans un feuillage tramé** : `C_lac_soir` (1150,400), bande x 940-1280 sur presque toute la hauteur ; aussi (70,60)
- Faux : le quart droit est une bouillie noir-vert en damier de pixels, avec des feuilles étirées horizontalement à (1000,345) et (1040,480).
- Pourquoi : le fondu par trame est lisible à l'œil nu et l'ombre du feuillage reste opaque. On croit à un bug d'affichage.
- Correction :
  - Collision caméra (sphère) contre les couronnes, et rapprochement de la caméra.
  - Masquer toute la touffe sous environ 2,5 m au lieu de la tramer à moitié.
  - Si la trame reste : bruit bleu animé avec TAA, fondu court (0,15 s).

**2. Structures sans ombre portée** : `L_epave` (600,440), (740,445), (805,448), (945,390) ; `L_puits` (585,610)
- Faux : mât, membrures et planche dressée ne projettent rien sur le sable, alors que le palmier voisin projette une ombre nette (1060,380). Le puits n'a aucune ombre, alors que le cactus et le coffre à 2 m en ont une (830,540).
- Pourquoi : sans ombre, tout l'ensemble paraît collé sur l'image.
- Correction :
  - `castShadow` et `receiveShadow` sur tous les meshes de structure, y compris fusionnés ou instanciés ; vérifier leur présence dans la passe d'ombre et la cascade.
  - Ajouter une tache d'AO au sol sous chaque structure.
- À vérifier aussi : `L_moulin` et `L_statue`, où je ne distingue aucune ombre franche.

**3. Rochers et objets qui flottent sur les pentes**
- Où :
  - `C_mer` (545,135) : galet posé dans le vide au bord de la falaise, dessous visible, ombre détachée (520,190).
  - `C_neige` (435,345) : dessous arrondi décollé, l'ombre part derrière.
  - `C_neige` (245,65) : soucoupe de cristaux en porte-à-faux.
  - `C_montagne` (265,20) et (30,220).
  - `C_rivB` (190,575) : dessous arrondi visible, aucun bourrelet de sable.
- Pourquoi : un bloc de plusieurs tonnes s'enfonce, ou s'appuie côté aval.
- Correction :
  - Échantillonner le terrain sur 5 à 8 points de l'empreinte, caler sur le plus bas, enfoncer de 20 à 35 % de la hauteur.
  - Aligner partiellement (50 %) sur la normale ; refuser le placement au-delà de 30-35° de pente.
  - Mélanger la couleur du sol sur les 20-30 cm du bas, ajouter éboulis ou neige accumulée.

**4. Falaises en papier froissé : textures étirées, relief peint**
- Où : `C_foret` (900,300), `C_montagne` (700,350), `C_neige` (850,250), `C_mer` (600,280), `C_bouleaux` (1150,480) et (930,400), `C_verger` (100,360).
- Faux : une nappe lisse drapée d'une normale de fissures. Stries étirées dans la pente (`C_neige` (250,170), `C_montagne` (200,150)). Aucune arête, corniche ou strate en silhouette.
- Pourquoi : sur les photos `rocher_*`, la roche se lit par blocs, plans cassés et éboulis au pied. Ici, seulement par la texture.
- Correction :
  - Vraie projection triplanaire en espace monde (échelle 3-4 m) avec un second niveau de détail (0,5 m).
  - Déplacer les sommets en terrasses (bruit quantifié en hauteur).
  - Instancier 4 à 6 modules de falaise sur les pentes > 45°, et des éboulis en pied.
  - Réduire l'intensité de la normale d'environ 40 %.

**5. Bord de l'eau en pâte blanche** : `C_foret` (620,560) et (770,680), `L_pont` (400,480) et (150,620), `C_lacB` (560,440)
- Faux : l'écume est une nappe gris-beige opaque à bords déchiquetés, comme du lait ou du plâtre. Dans `L_pont`, le début de l'eau est une ligne droite nette sur l'herbe (300-560, 420-500), et les galets du sol se lisent par-dessus.
- Pourquoi : un lac calme n'a presque pas d'écume, seulement une frange de sol mouillé sombre.
- Correction :
  - En eau douce : supprimer l'écume, ou un liseré < 5 cm à 20 % d'opacité.
  - Transparence et teinte par profondeur (absorption exponentielle).
  - Bande de sol mouillé de 30-60 cm (albédo ×0,6, rugosité basse).
  - Garder l'écume pour la mer et les cascades.

**6. Un seul arbre dans tout le jeu : la sucette en Y**
- Où : `C_pre_matin` (290,150), (455,160), (590,170), (1060,180) ; `C_aube`, `C_pluie`, `jeu_corail` (330,190), `noel_jour` (920,240). Même gabarit recoloré en automne et en cerisier.
- Faux : tronc court, fourche en Y, boule compacte à dessous plat ; tailles proches, espacement régulier.
- Pourquoi : le chêne `chene_2` montre une charpente horizontale tortueuse, 4 à 5 ordres de ramification, des trouées de ciel, une asymétrie. Une vraie lisière a jeunes sujets, buissons et arbres morts.
- Correction :
  - 4 à 6 silhouettes par biome (haut, étalé, penché, jumelé, jeune, mort), échelle 0,5 à 1,6.
  - Placement par grappes (Poisson plus bruit de densité).
  - 3 à 5 masses de feuillage décalées avec trous, branches basses, étage de buissons en lisière.

---

## GRAVITÉ 4 : gênant dès la première minute

**7. Palétuvier au tronc scié dans le vide** : `C_lacB` (1230,600)
- Faux : le tronc finit en coupe plate au-dessus de l'eau. Les racines sont des tubes à deux segments, avec une texture en chevrons cassée au coude (1130,510).
- Correction : terminer le tronc en cône vers y≈540 au point de convergence des racines, ou le prolonger sous l'eau. Racines en courbes à 5-6 segments, plus fines au bout, UV le long de la courbe. Les prolonger de 0,5 m sous le sol.

**8. Poteaux lumineux plantés dans le ciel**
- Où : `C_canyon` (205,120) et (92,140), `C_bouleaux` (998,90), `C_lacB` (451,60), `C_nuit` (168,198) et (1194,165), `C_verger` (55,180), `noel_nuit` (258,250), plus une dizaine d'autres vues.
- Faux : bâtons opaques à bord dur, coupés net au sommet dans `C_canyon` (198,40). Aucun halo, aucune lumière au pied. Jusqu'à 3 ou 4 dans le même cadre.
- Correction : dégradé d'alpha vertical (0 au sommet), profil doux en largeur, mélange additif, bruit défilant. Fondu avec la distance ; limiter aux objectifs suivis.

**9. Flaques accrochées à une colline** : `C_pluie` (480,232), (600,265), (965,310), (40,265)
- Faux : plaques grises mates sur une pente de 15-20°, sans reflet du ciel ni des arbres.
- Pourquoi : l'eau ruisselle, elle ne stagne pas en pente.
- Correction : masque limité à une pente < 3-4° et aux creux (sentier, pied de talus). Rugosité 0,05 avec cubemap du ciel. Sur les pentes, simple assombrissement mouillé.

**10. Biomes collés les uns aux autres sans transition**
- Où :
  - `C_lacB` : marais vert, colline mauve et dune jaune sur 400 px, coutures à (330,220) et (770,270).
  - `C_montagne` (220,60) : sapins enneigés derrière un désert rouge.
  - `C_mer` (680,250) : falaise grise puis orange ; érable et cactus sur la même crête (640,120) / (823,115).
  - `L_statue` : désert rouge, cristaux mauves et champignons.
  - `C_rivB` : cactus, corail, palétuvier et neige.
- Correction :
  - Zone tampon de 40-80 m avec sols et végétation des deux biomes, frontière déformée par bruit.
  - Séparer les biomes opposés par une crête, un bras d'eau ou une forêt.
  - Brume lointaine qui ramène les teintes vers une dominante commune.

**11. Sol nu à motif de cellules et de filaments** : `C_lacB` (200,560) et (520,650), `L_pont` (150,350), `C_verger` (800,640)
- Faux : fouillis de fils façon laine, puis bulles moulées. Tout le premier plan est une bâche verte sans un brin d'herbe.
- Correction : gazon ras instancié (5-10 cm) près du joueur jusqu'à 1 m de l'eau, joncs en bordure (voir `lac_4`). Texture de sol moins contrastée et variation macro 15-30 m. Supprimer la couche de cellules.

**12. Nuit incohérente** : `C_nuit`
- Un seul arbre vert vif (790,200) parmi des silhouettes noires (330,140), (1060,170).
- Herbe encore verte et saturée (300,400) ; visage et liserés du personnage orange sans source visible.
- Tache d'ombre brune sous le personnage (550,580) ; aucune lune ni direction de lumière.
- Correction :
  - Lune directionnelle bleutée avec ombres, ambiante bleu-gris commune à tous les arbres.
  - Désaturer de 50-60 % et tirer vers le bleu en basse lumière.
  - Remonter les noirs du feuillage à 3-5 %, ombre neutre.
  - Si le personnage porte une lumière : la montrer et la faire décroître sur environ 5 m.

**13. Herbe plantée comme des bâtonnets**
- Où : `C_merB` (900,620), `C_canyon` (60,600) et (800,650), `C_plage` (1050,600), `C_bouleaux` (740,570).
- Faux : brins isolés, épais, coupés net au contact, certains au-dessus du sable ; ni touffe, ni ombre, ni base cachée.
- Correction : regrouper en touffes de 8 à 15 brins divergents, enfoncer la base de 5 cm, colorer les 20 % du bas avec la teinte du sol. Tache sombre sous chaque touffe. Au désert : touffes espacées, pas un semis uniforme.

**14. Eau opaque, brune ou moirée**
- `jeu_corail` (250,520) : eau kaki trouble dans un biome de corail, hachures serrées, alors que la minimap la montre bleue.
- `C_mer` (900,580) : moitié droite brûlée en blanc crème, aucun reflet de la falaise.
- `C_foret` (250,600) : vert uniforme avec filaments blancs.
- Correction :
  - Couleur par biome (corail : turquoise 0-2 m, bleu profond ensuite).
  - Réfraction du fond, reflet planaire ou cubemap avec Fresnel.
  - Caustiques seulement sur le fond, à moins de 1,5 m de profondeur ; deux normales à échelles non multiples et atténuées avec la distance.

**15. Corail en tuyaux de plastique et coquillage en boule de laine** : `jeu_corail` (590,330), (780,445), (1085,305)
- Faux : cylindres roses lisses à bouts ronds, plantés dans du sable sec. Le coquillage est un empilement de sphères poudreuses sans spirale ni ouverture. Le corail avale le joueur (565,440).
- Correction :
  - Corail : branches effilées, bosses et pores en normale, pointes plus claires, base élargie et ensablée, à placer dans l'eau ou en bord de lagon.
  - Coquillage : vraie spirale conique, côtes, ouverture, rugosité 0,35.
  - Collision et fondu caméra.

**16. Moulin non crédible** : `L_moulin` (660,390)
- Faux :
  - Tour en pâte à modeler, brûlée en blanc au centre (660,400), arête d'éclairage verticale à (635,500).
  - Aucune fenêtre, porte réduite à une planche (560,480).
  - Ailes en deux barres avec quelques panneaux flottants (505,165), (590,195), (535,360) ; moyeu en simple bâton (580,285).
  - Toit en cône lisse au bois enroulé.
- Correction : albédo max 0,75, assises de pierre ou crépi avec pierres apparentes, 2 fenêtres, porte encadrée et seuil. Quatre ailes à lattis identiques avec toile, moyeu épais. Toit en rangs de bardeaux débordants.

**17. Personnage** : toutes les vues, gros plan `C_mer` (360,560), entier `C_aube` (567,450), face `titre` (665,300)
- Mains en pointes noires sans doigts (535,457), (603,455) ; pieds minuscules sans semelle (558,545).
- Cape en planche rigide au même contour partout, liserés rectilignes, aucun pli.
- Épaulette d'un seul côté qui ressemble à un trou de texture (465,540).
- Mèche claire peinte, fixe quelle que soit la lumière ; visage blanc brûlé sur l'écran-titre.
- Correction :
  - Gants à 4 doigts fléchis, bottes +25 % avec semelle, pose de repos déhanchée.
  - Cape à 3-4 os ou plis sinusoïdaux dans le vertex shader.
  - Reflet de cheveux calculé (anisotrope simple) ; épaulettes symétriques ou motif lisible.

**18. Fleurs en confettis géants**
- Où : `C_automne` (150,558) et (115,505), `C_merB` (675,535) et (190,542), `C_plage` (715,495), `C_jungle` (590,660), `ruines` (388,567) et (597,563), `L_lant` (1150,572).
- Faux : étoile blanche plate et horizontale, large comme la tête du héros, sans tige, qui flotte et brille à l'ombre. Identique en plage, jungle et automne.
- Correction : diviser la taille par 3 ou 4, tige et 2 feuilles, 5 pétales bombés, inclinaison aléatoire. Même éclairage que l'herbe, 3 espèces par biome, groupées par 5 à 12.

---

## GRAVITÉ 3 : dégrade la crédibilité

**19. Grand nuage écrasant et flou** : `C_canyon` (560,100), `C_merB` (850,90), `C_aube` (650,90), `C_mer` (600,60)
- Faux : dalle gris-bleu ou brun sale couvrant un tiers du ciel, dessous plat, bord gauche coupé net (`C_merB` (640,90)), liseré blanc uniforme. S'y ajoutent de petits lambeaux verticaux peu naturels : `L_lant` (877,100), `L_epave` (697,110), `L_statue` (560,265).
- Correction : limiter l'étendue d'un nuage à environ 25° de ciel, ajouter une octave de détail sur les bords, dégrader la densité. À l'aube, dessous rose-gris plutôt que brun. Supprimer les fragments sous un seuil de taille.

**20. Trame visible dans le reflet du lac** : `C_lacB` (480,335), de (400,330) à (760,340)
- Faux : damier de points sur une large bande sombre.
- Cause probable : réflexion écran tramée ou sous-échantillonnée.
- Correction : bruit bleu et flou bilatéral, ou accumulation temporelle ; sinon reflet planaire demi-résolution. Fondu vers la cubemap quand le rayon échoue.

**21. Troncs bleus sous couronnes rouges** : `C_bouleaux` (60,300), (190,295), (340,290), `C_plage` (80,265)
- Faux : au loin, les troncs virent au bleu marine alors que feuillage et sol restent chauds et saturés.
- Correction : même brume pour tronc, feuillage et sol. Réduire le bleu de l'ambiante sur les matériaux sombres. Vérifier le matériau de LOD des troncs.

**22. Rochers savonneux ou métalliques**
- `C_canyon` (1000,370) : lueur orange dans la zone d'ombre, aspect cuivre chauffé.
- `C_canyon` (150,260) : traînées verticales floues.
- `C_aube` (693,347), `C_verger` (310,410), `C_lac_soir` (440,235) : sommet plat, mousse en peinture vert fluo à bord net.
- `C_automne` (620,355) : petit rocher imbriqué formant une arche.
- Correction :
  - Rugosité 0,85-0,95, métal 0, lumière rebondie du sol plafonnée à 25 % et désaturée.
  - Biseaux cassés, sommet irrégulier.
  - Mousse selon normale, bruit et cavités, vert -40 % de saturation. 6 à 8 formes de base.

**23. Buissons à billes de plastique**
- Où : `C_aube` (960,385) et (1050,380), `C_jungle` (1200,540), `C_bouleaux` (223,455), `noel_jour` (622,540) et (682,528), `jeu_marche` (435,585).
- Faux : sphères parfaites fluo, grosses comme un poing ou une tête, parfois sans tige dans le vide. Feuilles blanches brûlées dans `C_aube` (1050,380).
- Correction : fruits ×0,5, forme propre (pédoncule, calice), couleur variable, insérés dans le feuillage. Plafonner la translucidité à contre-jour. Fondu caméra appliqué au buisson et à ses fruits ensemble.

**24. Feuillage en lames étirées de près** : `C_automne` (568,100) et (40,65), `L_moulin` (1080,90) et (240,95), `C_bouleaux` (300,95), `C_lacB` (1000,250)
- Faux : cartes vues par la tranche ou étirées, feuilles d'érable de 50 cm, empilées à plat.
- Correction : réduire l'alpha des cartes rasantes (produit normale·vue), cartes croisées, feuilles ×0,4 et plus nombreuses, normales sphériques par masse.

**25. Cabane : toit incohérent** : `L_cabane` (545,220), (715,250), (690,208)
- Faux : deux panneaux avant relevés sans appui, une planche suspendue à la faîtière, faîtière sans poteau à droite. Dalle grise décollée du sol à (800,485).
- Correction : ruine lisible, avec chevrons, planches cassées qui touchent une poutre ou le sol, une ferme de chaque côté. Fondation prolongée de 50 cm sous le terrain, herbe plaquée contre la base.

**26. Épave sans logique de bateau** : `L_epave` (600,380)
- Faux : membrures en piquets indépendants (740,400), (810,390), bordé en rectangles neufs, voile rigide (640,260), bois propre couleur pin.
- Correction : quille continue, couples courbes décroissants, planches gauchies. Bois gris délavé, algues au ras de l'eau, sable accumulé d'un côté, inclinaison de 15-20°, cordages.

**27. Barque et ponton posés sur l'eau** : `L_pont` (1010,540), (435,330), (530,310)
- Faux : aucune ombre ni ligne de flottaison sous la coque. Rames qui se croisent, l'une traverse le bordé (1190,590). Coffre dédoublé, encastré dans la première planche. Tonneau et caisse fusionnés.
- Correction : enfoncer la coque de 15 cm, ombre douce sous l'eau, anneau d'ondulation, masque d'eau à l'intérieur. Rames posées dans la barque. Exclure le coffre d'un rayon de 1 m autour des structures.

**28. Guirlande et boules flottantes** : `noel_jour` et `noel_nuit`, boules (640,393), (627,365), (420,350), (548,128) ; guirlande (530,322)
- Faux : boules à distance des branches, guirlande en tube tendu qui s'interrompt. La nuit, les ampoules n'éclairent ni sapin, ni cadeaux, ni herbe, et le sapin est uniformément bleu.
- Correction : accrocher par lancer de rayon vers l'axe et enfoncer de 3-5 cm, plus un crochet. Guirlande en festons collée à la surface. La nuit : 2 ou 3 lumières ponctuelles chaudes sans ombre, bloom léger, dégradé émissif sur les aiguilles.

**29. Ombres nettes sous ciel d'orage** : `C_pluie` (520,540) et (680,345)
- Faux : ombres directionnelles franches sous couvert total. Pluie réduite à quelques traits, ni impact ni aspect mouillé sur cape et menhirs.
- Correction : soleil à 10-15 % et ambiante en hausse, garder l'AO. Pluie en 2 ou 3 couches, éclaboussures près du joueur, assombrissement et brillance des matériaux.

**30. Tache rougeâtre dans l'ombre** : `C_aube` (870,305), de (760,290) à (1010,330)
- Faux : nappe brun-rouge floue sur l'herbe, comme une salissure d'écran.
- Cause probable : rayons ou brume chaude ajoutés sur une zone d'ombre.
- Correction : atténuer l'effet par la carte d'ombre et la profondeur, le rendre additif jaune pâle, plafonner à 15 %.

**31. Champignons en jouet** : `L_cabane` (838,320), (1015,300), (150,60) ; `L_lant` (230,160)
- Faux : chapeau verni avec reflet en film plastique, taches hexagonales plates, pied cylindrique nu, lamelles à peine suggérées. Au loin, taches qui scintillent en pointillés (320,310). Clones serrés à l'horizon.
- Correction : rugosité 0,6, lueur sous-cutanée sur le bord, taches en relief à contour irrégulier, lamelles radiales en géométrie ou normale, pied courbé à base bulbeuse. Mipmaps sur les taches, 3 formes, échelles 0,3 à 2.

**32. Cerisier fait avec des feuilles d'érable** : `C_verger` (1000,140), et (1060,60) / (1145,230)
- Faux : grosses feuilles lobées roses au lieu de fleurs, taches lie-de-vin. Un arbre vert pousse à l'intérieur du cerisier, avec un second tronc derrière. Berges en rampe de béton (100,360), (230,320).
- Correction : atlas de bouquets à 5 pétales, dégradé blanc-rose, pétales au sol et en l'air. Distance minimale entre troncs (rayon de couronne ×0,7). Berges adoucies, herbe retombante, pierres.

**33. Arbres et rochers de cristal** : `L_statue` (300,110), (230,400), (1100,490)
- Faux : tronc violet lisse en cylindre emboîté (visible à (230,280)), cristaux opaques posés à cheval sur les branches. Tache de bruit noir et blanc à (283,141).
- Correction : intérieur émissif faible, Fresnel, rugosité 0,1, base du cristal enchâssée, écorce à facettes. Corriger la texture ou la normale invalide à (283,141).

**34. Statue sans visage ni mains** : `L_statue` (690,310)
- Faux : visage réduit à une boule décentrée (700,190), manche gauche terminée en moignon (770,335). Lanterne jaune non lumineuse (648,125). Dessus du socle recouvert de sol mauve (680,545).
- Correction : capuche creuse avec ombre profonde ou masque, main sculptée ou cassure franche, plis principaux en géométrie. Lanterne émissive avec petite lumière. Socle en pierre avec marches.

**35. Lanternes posées dans la pente** : `L_lant` (752,384), (835,405), (560,555)
- Faux : socles suspendus au bord du ravin. Lanterne absente sur (447,375). Lanternes collées au bout de la potence sans anneau. Une bûche, une corne et un chapeau rouge mangent le bas du cadre (560,680), (755,640), (915,700).
- Correction : mêmes règles de pose que le point 3, chaînette de 10-15 cm, alignement le long d'un chemin. Dégager 2 m devant la vue du lieu.

**36. Horizon marin effacé, écume en bruit** : `C_merB` (640,290) et (850,370), `L_epave` (400,265)
- Faux : mer et ciel fondent en blanc, plus aucune ligne d'horizon par temps clair. Écume en mouchetures uniformes sans vague.
- Correction : réduire la brume sur l'eau de 50-60 %, teinte légèrement plus sombre que le ciel à l'horizon. Écume uniquement sur les crêtes, 2 ou 3 trains de vagues parallèles au rivage, frange qui avance et recule.

**37. Ruines : parchemin fluorescent et raccords** : `ruines` (655,318) et (630,400)
- Faux : panneau blanc sans ombre collé devant le mur, plus lumineux que le ciel. Bloc coupé verticalement en moitié sombre et moitié claire (raccord de projection probable).
- Correction : papier jauni (albédo 0,6), ombre de contact, clou, coins roulés, scintillement discret pour signaler l'interaction. Projection triplanaire à fondu plus doux ou UV par bloc.

**38. Écran-titre mal composé** : `titre` (290,560), (860,345), (665,300)
- Faux : créature du premier plan tranchée par le bord et noyée sous le menu, œil derrière le bouton « Plein écran ». Seconde créature cachée par le panneau. Héros minuscule au centre, visage brûlé.
- Correction : caméra dédiée, héros aux 55-60 % de la largeur et 45 % de la hauteur d'image. Une créature entière à côté, une trouée claire derrière, rien d'important sous le tiers gauche ni sous le panneau.

---

## GRAVITÉ 2 : finition

**39. Heure affichée contre lumière** : `noel_nuit` (1190,180)
- Faux : « 18 h, été » sous une nuit noire étoilée, et neige qui tombe sur une prairie verte.
- Correction : lever et coucher selon la saison (été : 5 h 30 à 21 h 30), ou forcer « hiver » pendant l'événement avec givre au sol.

**40. Bruit visuel et flou**
- `jeu_marche` (100,620), (900,500) : flou de mouvement sur l'herbe et la créature même en marche. Le réduire à 25 %, l'exclure sous 5 m, le proposer en option.
- Points blancs isolés dans le ciel, façon pixels morts : `C_aube` (490,135), (927,70), `C_canyon` (618,10), `noel_jour` (1050,140). Couper les particules de jour ou les limiter à 10 m.
- Massettes de roseaux détachées de leur tige : `C_lacB` (593,333), `C_rivB` (1010,452). Largeur minimale de tige d'1 px écran.
- Galets en disques gris plats : `C_pre_matin` (140,587), `L_puits` (737,620). Leur donner volume et enfoncement.

---

## Ordre de correction conseillé (gain visible / effort)
1. Ombres des structures (2), pose des objets sur pente (3), caméra dans les feuillages (1).
2. Écume et bord d'eau (5, 14), flaques (9), poteaux lumineux (8), taille des fleurs et des fruits (18, 23).
3. Falaises (4), variété et regroupement des arbres (6), herbe en touffes et sol (11, 13).
4. Nuit (12), transitions de biomes (10), personnage (17).
5. Refaire les vues `C_foret`, `C_montagne` et `C_lac_soir` : elles ne montrent pas leur sujet et ne permettent pas de juger ces biomes.

**Vérifié, à ne pas « corriger »** : dans `C_canyon`, les ombres du héros, du cactus et du rocher divergent, mais elles sont cohérentes avec un soleil en face, vers x≈780.