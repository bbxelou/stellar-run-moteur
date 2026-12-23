# PROFIL DE COMPILATION « CARGO RUN » — moteur Godot 4.6 allégé pour l'export Web.
#
# Le modèle d'export officiel embarque TOUT Godot (3D, VR, réseau, vidéo, éditeur de texte…) :
# ~9 Mo compressés rien que pour le moteur, avant la moindre image du jeu. Poki vise moins de 8 Mo
# au premier chargement. Ici on ne garde que ce que Cargo Run utilise vraiment.
#
# Utilisation : scons platform=web profile=custom.py

target = "template_release"
production = "yes"
optimize = "size_extra"
lto = "full"
debug_symbols = "no"
# Même variante que le preset d'export (variant/thread_support=false) : pas de SharedArrayBuffer,
# donc pas d'en-têtes spéciaux à demander à Poki ou itch.io.
threads = "no"
# Minifie le JavaScript du moteur, comme les modèles officiels.
use_closure_compiler = "yes"

# VUE 3D (EndlessConfig.VIEW_3D) : la 3D est GARDÉE (caméra, maillages, lumières, Sprite3D, Label3D…).
# Toujours pas de VR ni de navigation. Les widgets « avancés » sont GARDÉS : les missions
# (menu pause, écran de mort) s'affichent avec un RichTextLabel (couleurs dans le texte).
# Pour revenir au moteur 2D seul, plus léger (si VIEW_3D = false pour de bon) : disable_3d = "yes"
#
disable_3d = "no"
disable_navigation_2d = "yes"
# 3D gardée pour l'AFFICHAGE seulement : collisions et visée du jeu se font en 2D. Pas de physique 3D, de navigation 3D ni de VR.
disable_physics_3d = "yes"
disable_navigation_3d = "yes"
disable_xr = "yes"
disable_advanced_gui = "no"
minizip = "no"
graphite = "no"
accesskit = "no"

# Modules : tout est coupé sauf la liste ci-dessous.
modules_enabled_by_default = "no"
module_gdscript_enabled = "yes"          # les scripts du jeu
module_godot_physics_2d_enabled = "yes"  # collisions, Area2D, CharacterBody2D
module_freetype_enabled = "yes"          # polices .ttf (Orbitron, Nunito)
module_text_server_fb_enabled = "yes"    # rendu de texte simple (suffit pour EN/FR/ES/PT/TR, alphabet latin)
module_svg_enabled = "yes"               # icônes du thème par défaut, générées depuis du SVG
module_webp_enabled = "yes"              # format des textures importées
module_noise_enabled = "yes"             # FastNoiseLite (NebulaBackdrop.gd)
module_ogg_enabled = "yes"               # musiques et sons .ogg
module_vorbis_enabled = "yes"
module_mp3_enabled = "yes"               # sons .mp3 (accueil, pause)
