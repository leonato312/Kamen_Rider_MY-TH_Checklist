# -*- coding: utf-8 -*-
"""Kamen Rider Myth — datos propios de la serie.

ES EL UNICO ARCHIVO PROPIO DEL REPOSITORIO. Todo lo de `tools/` es motor clonado
de DG y no se edita en su sitio; audit_maestro.py lo comprueba por hash.

Este repositorio es el build de VALIDACION de los maestros post-concilio:
arquitectura de dos superficies (catalogo central + barra lateral), construido
leyendo unicamente MAESTRO-1/2/3 y las tools canonicas de DG. No sustituye al
Kamen_Rider_MY-TH_Checklist publicado.

Pivote de enciclopedia (2026-09-02): el catalogo central abandona el
calendario de waves -no escala a franquicias con decadas de trasfondo, como
otros riders o sentai- por navegacion categoria > procedencia > divisor. La
caja de nuevos lanzamientos (Maestro 1 §7) sustituye al calendario para lo que
llegue tras el cierre.

Con el pivote se probo tambien ampliar el marcado a las 7 categorias (un
unico motor, PIEZAS_CATALOG + piezaEstado, sin reglas especiales por
categoria) y se revirtio el mismo dia: en produccion, con visitantes reales,
anadia una pestaña y un contador por cada Rider/Driver/Arma sin que nadie
fuera a "completarlos" como coleccion -solo volvia mas engorrosos el panel y
el catalogo. Solo Gimmicks vuelve a ser interactivo (Maestro 1 §1, §3).

Reapertura parcial (2026-09-30): a peticion expresa, el catalogo central
vuelve a mostrar Pendiente/Reservado/Obtenido en TODAS las categorias -cada
tarjeta es marcable-, pero SIN reabrir lo que se revirtio arriba: no hay
pestaña ni contador propio por Rider/Driver/Arma en la barra lateral, que
sigue siendo la de Eggs & Buckles unicamente (Maestro 1 §1, §3 sin tocar).
El estado de una tarjeta solo alimenta esa barra lateral si su `contains`
trae una pieza de gimmick -piezaEstado() no distingue por categoria, nunca
lo hizo-, asi que marcar una TAF sin gimmick de propina no mueve ningun
contador de Eggs.

Ropa y Extras (2026-10-07): dos categorias nuevas al final del catalogo
(gimmick > ropa > extra), a peticion expresa. Ropa es ampliacion propia de
Myth: la arquitectura solo trae `extra`, asi que audit_maestro.py de este
repositorio acepta `ropa` y esa es la unica herramienta tocada. Un producto
por diseno, color o talla que se compra por separado. Las camisetas Hero y los
trainers de Shimamura salieron de GIMMICK/PROMOCIONALES a ROPA; sus ids
(`promo-hero-tshirt`, `promo-shimamura-trainer`) se conservan en el primer
diseno para no borrar el estado guardado de los visitantes.
"""

# ---------------------------------------------------------------- IDENTIDAD
FRANQUICIA = 'Kamen Rider'
SERIE = 'Myth'

REPO = 'Kamen-Rider_Myth_Checklist'
CLAVE_ESTADO = 'myth-catalog-v1'

# Serie en emision; sigue recibiendo waves.
ESTADO = 'abierto'


# --------------------------------------------------------------- CATEGORIAS
# 'mecha' se omite: Myth no tiene mechas. Solo Gimmicks es interactiva
# (Maestro 1 §3) — el resto es catalogo de consulta.
ROTULOS = {
    'protagonista': 'Riders',
    'dispositivo':  'Drivers',
    'arma':         'Armas',
    'gimmick':      'Eggs',
    'aparicion':    'Apariciones',
    'ropa':         'Ropa',        # ampliacion propia de Myth; va antes de Extras
    'extra':        'Extras',
}

# Los dos huecos de la jerarquia masivo/menor (Maestro 1 §5.2). El maestro y
# esta plantilla nunca los nombran con el sustantivo de una serie: 'gimmick1'
# y 'gimmick2' son los huecos genericos, y aqui se traducen a los nombres
# reales de Myth. Una serie sin gimmick menor solo declara 'gimmick1'.
GIMMICKS = {
    'gimmick1': 'Eggs',      # masivo — Ride/Seed Eggs, lineas DX y SG
    'gimmick2': 'Buckles',   # menor  — Bone Buckles
}


# ------------------------------------------------------------------ IMAGENES
# id de producto -> carpeta relativa, desde la raiz del repositorio.
# Estructura: <CATEGORIA>/<PROCEDENCIA>/<NOMBRE DEL PRODUCTO>/ — igual que la
# pagina (Maestro 1 §4). La categoria es la que calcula categoriasDe(): la del
# producto tras retirar 'gimmick' si hay mezcla (Maestro 1 §3.2). Un producto
# con alsoIn (Ridewatter) vive en UNA sola carpeta -la de su categoria real-;
# la seccion extra donde tambien aparece solo apunta a esa misma ruta.
CARPETA = {
    # ---- TAF
    'taf-myth':   'PROTAGONISTA/TAF/TAF KAMEN RIDER MY-TH',
    'taf-maou':   'PROTAGONISTA/TAF/TAF KAMEN RIDER MAOU',
    'taf-datt':   'PROTAGONISTA/TAF/TAF KAMEN RIDER DATT',
    'taf-rid':    'PROTAGONISTA/TAF/TAF KAMEN RIDER RID',
    'taf-jao':    'PROTAGONISTA/TAF/TAF KAMEN RIDER JAO',
    'taf-vanken': 'PROTAGONISTA/TAF/TAF KAMEN RIDER VANKEN',
    'taf-muton':  'PROTAGONISTA/TAF/TAF KAMEN RIDER MUTON',
    'taf-kei':    'PROTAGONISTA/TAF/TAF KAMEN RIDER KEI',
    'taf-tigul':  'PROTAGONISTA/TAF/TAF KAMEN RIDER TIGUL',

    # ---- S.H.FIGUARTS
    'shf-myth': 'PROTAGONISTA/SH FIGUARTS/SH FIGUARTS KAMEN RIDER MY-TH',
    'shf-maou': 'PROTAGONISTA/SH FIGUARTS/SH FIGUARTS KAMEN RIDER MAOU',

    # ---- SOFT VINYL
    'sv-myth':  'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER MY-TH',
    'sv-maou':  'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER MAOU',
    'sv-datt':  'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER DATT',
    'sv-rid':   'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER RID',
    'sv-jao':   'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER JAO',
    'sv-tigul': 'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER TIGUL',

    # ---- SO-DO
    'sg-sodo-myth': 'PROTAGONISTA/SO-DO/SO-DO MY-TH',
    'sg-sodo-maou': 'PROTAGONISTA/SO-DO/SO-DO MAOU',
    'sg-sodo-datt': 'PROTAGONISTA/SO-DO/SO-DO DATT',
    'sg-sodo-rid':  'PROTAGONISTA/SO-DO/SO-DO RID',

    # ---- SG MODEL KITS
    'sg-kit-01':
        'DISPOSITIVO/SG MODEL KITS/MY-TH FIRST KIT 01-MYTH DRIVER, RIDE EGGS 1 (NEZUMI)',

    # ---- SG RANDOM BOX
    'sg-random-box-01': 'GIMMICK/SG RANDOM BOX/SG RIDER EGGS RANDOM BOX 01',

    # ---- GP (gashapon oficial, tirada individual -- ver PROCEDENCIAS_USADAS)
    'gp-rider-eggs-01': 'GIMMICK/GP/GP RIDER EGGS 01',

    # ---- ROPA Y EXTRAS (un producto por diseno; ver docstring)
    'sg-sodo2-muton': 'PROTAGONISTA/SO-DO/SO-DO MUTON',
    'sg-sodo2-tigul': 'PROTAGONISTA/SO-DO/SO-DO TIGUL',
    'dx-legend-set-03': 'GIMMICK/DX/DX LEGEND RIDER EGGS SET 03',
    'dx-legend-set-04': 'GIMMICK/DX/DX LEGEND RIDER EGGS SET 04',
    'dx-legend-set-05': 'GIMMICK/DX/DX LEGEND RIDER EGGS SET 05',
    'dx-zodiac-weapons-02': 'ARMA/DX/DX TWELVE ZODIAC ALLIANCE RIDER WEAPONS SET 02',
    'dx-expack-blue': 'DISPOSITIVO/DX/DX EXPACK (BLUE VER.)',
    'dx-expack-red': 'DISPOSITIVO/DX/DX EXPACK (RED VER.)',
    'dx-expack-purple': 'DISPOSITIVO/DX/DX EXPACK (PURPLE VER.)',
    'dx-expack-yellow': 'DISPOSITIVO/DX/DX EXPACK (YELLOW VER.)',
    'promo-asobo-book': 'GIMMICK/KODANSHA/KAMEN RIDER MY-TH TO ASOBO',
    'promo-oneshot-cd-toy': 'GIMMICK/AVEX/THEME SONG CD ONE SHOT CD+TOY',
    'promo-hero-tshirt': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER MY-TH (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-maou': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER MAOU (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-rid': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER RID (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-tigul': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER TIGUL (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-datt': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER DATT (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-jao': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER JAO (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-muton': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER MUTON (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-kei': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER KEI (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-vanken': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER VANKEN (HIBIKI RIDE EGGS VER.)',
    'ropa-tee-hibiki': 'ROPA/PREMIUM BANDAI/HERO T-SHIRT KAMEN RIDER HIBIKI (HIBIKI RIDE EGGS VER.)',
    'promo-shimamura-trainer': 'ROPA/SHIMAMURA/SHIMAMURA KIDS TRAINER KAMEN RIDER MY-TH (BLACK)',
    'ropa-shimamura-trainer-allover': 'ROPA/SHIMAMURA/SHIMAMURA KIDS TRAINER KAMEN RIDER MY-TH (ALLOVER RIDERS)',
    'ropa-shimamura-trainer-group': 'ROPA/SHIMAMURA/SHIMAMURA KIDS TRAINER KAMEN RIDER MY-TH (GROUP RIDERS)',
    'ropa-shimamura-mens-reiwa': 'ROPA/SHIMAMURA/SHIMAMURA MEN'S TRAINER KAMEN RIDER REIWA RIDERS (ZERO-ONE TO MY-TH)',
    'ropa-shimamura-parka-blue': 'ROPA/SHIMAMURA/SHIMAMURA KIDS PULL PARKA KAMEN RIDER MY-TH (BLUE)',
    'ropa-shimamura-parka-orange': 'ROPA/SHIMAMURA/SHIMAMURA KIDS PULL PARKA KAMEN RIDER MY-TH (ORANGE)',
    'ropa-shimamura-parka-purple': 'ROPA/SHIMAMURA/SHIMAMURA KIDS PULL PARKA KAMEN RIDER MY-TH (PURPLE)',
    'ropa-shimamura-parka-red': 'ROPA/SHIMAMURA/SHIMAMURA KIDS PULL PARKA KAMEN RIDER MY-TH (RED)',
    'ropa-shimamura-parka-grey': 'ROPA/SHIMAMURA/SHIMAMURA KIDS PULL PARKA KAMEN RIDER MY-TH (GREY)',
    'ropa-tee-nezumi': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH NEZUMI-SAN NI NAARE T-SHIRT (VINTAGE)',
    'ropa-tee-silk': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH SILK-PRINT T-SHIRT',
    'ropa-tee-datt-meroi': 'ROPA/PREMIUM BANDAI/KAMEN RIDER DATT CHO MEROI T-SHIRT',
    'ropa-shirt-sora-blue': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI SHIRT (LIGHT BLUE)',
    'ropa-shirt-sora-yellow': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI SHIRT (YELLOW)',
    'ropa-shirt-sora-oversize': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH SORA OTOZUMI IMAGE OVERSIZE SHIRT (ADULT)',
    'ropa-shirt-sora-kids': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH SORA OTOZUMI IMAGE SHIRT WITH MINI TIE (KIDS)',
    'ropa-apron-collar': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI COLLARED APRON',
    'ropa-apron-waist': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI WAIST APRON',
    'ropa-tie-black': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI TIE (BLACK)',
    'ropa-tie-yellow': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH X H.NAOTO SORA OTOZUMI TIE (YELLOW)',
    'ropa-ring-maou-eye': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MAOU CAT EYE RING',
    'ropa-ring-maou-pinky': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MAOU CAT PINKY RING',
    'ropa-ring-datt': 'ROPA/PREMIUM BANDAI/KAMEN RIDER DATT RABBIT RING',
    'ropa-ring-jao': 'ROPA/PREMIUM BANDAI/KAMEN RIDER JAO SNAKE RING',
    'ropa-bag-backpack': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH SORA OTOZUMI BACKPACK',
    'ropa-bag-tote': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH NEZUMI-SAN NI NAARE TOTE BAG',
    'ropa-muffler-towel': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH NEZUMI-SAN NI NAARE MUFFLER TOWEL',
    'ropa-cape-cat': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (CAT)',
    'ropa-cape-tiger': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (TIGER)',
    'ropa-cape-rabbit': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (RABBIT)',
    'ropa-cape-dragon': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (DRAGON)',
    'ropa-cape-snake': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (SNAKE)',
    'ropa-cape-sheep': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (SHEEP)',
    'ropa-cape-monkey': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (MONKEY)',
    'ropa-cape-rooster': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (ROOSTER)',
    'ropa-cape-dog': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC ALLIANCE CAPE-STYLE JACKET (DOG)',
    'ropa-patch-cat': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (CAT)',
    'ropa-patch-ox': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (OX)',
    'ropa-patch-tiger': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (TIGER)',
    'ropa-patch-rabbit': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (RABBIT)',
    'ropa-patch-dragon': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (DRAGON)',
    'ropa-patch-snake': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (SNAKE)',
    'ropa-patch-horse': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (HORSE)',
    'ropa-patch-sheep': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (SHEEP)',
    'ropa-patch-monkey': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (MONKEY)',
    'ropa-patch-rooster': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (ROOSTER)',
    'ropa-patch-dog': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (DOG)',
    'ropa-patch-boar': 'ROPA/PREMIUM BANDAI/KAMEN RIDER MY-TH ZODIAC EMBLEM PATCH SET OF 3 (BOAR)',
    'extra-zodiac-clock': 'EXTRA/PREMIUM BANDAI/KAMEN RIDER MY-TH X HGDG ZODIAC WALL CLOCK',
    'extra-belt-daiza': 'EXTRA/TOKULLECTIBLES/KAMEN RIDER BELT DISPLAY DAIZA MY-TH EDITION',
    'extra-kodansha-drill': 'EXTRA/KODANSHA/KAMEN RIDER MY-TH MOJI KAZU CHIE DRILL (KODANSHA)',
    'extra-mejirushi': 'EXTRA/GP/GP KAMEN RIDER MY-TH MEJIRUSHI ACCESSORY',
    'extra-mejirushi-5': 'EXTRA/GP/GP KAMEN RIDER SERIES MEJIRUSHI ACCESSORY 5 (MY-TH PIECES)',
    'extra-visual-art': 'EXTRA/GP/GP KAMEN RIDER SERIES VISUAL ART COLLECTION (MY-TH PIECES)',
    'extra-pkg-charm-2': 'EXTRA/SOFT VINYL/SOFT VINYL PACKAGE CHARM 2',
    'gp-rider-eggs-02': 'GIMMICK/GP/GP RIDER EGGS 02',
    'sg-random-box-02': 'GIMMICK/SG RANDOM BOX/SG RIDER EGGS RANDOM BOX 02',
    'sg-sodo2-jao': 'PROTAGONISTA/SO-DO/SO-DO JAO',
    'sg-sodo2-vanken': 'PROTAGONISTA/SO-DO/SO-DO VANKEN',
    'gp-ride-gear-collection': 'PROTAGONISTA/GP/GP KAMEN RIDER MY-TH RIDE GEAR COLLECTION',
    'gp-hg-legend-06': 'PROTAGONISTA/GP/GP HG LEGEND RIDERS VOL 6',
    'sv-myth-origin': 'PROTAGONISTA/SOFT VINYL/RIDER HERO SERIES KAMEN RIDER MY-TH (ORIGIN)',
    'converge-31': 'PROTAGONISTA/CONVERGE/CONVERGE KAMEN RIDER 31',

    # ---- DX
    'dx-myth-driver':          'DISPOSITIVO/DX/DX MY-TH DRIVER',
    'dx-myth-driver-rid-set':  'DISPOSITIVO/DX/DX MY-TH DRIVER KAMEN RIDER MY-TH & RID SET',
    'dx-myth-driver-narikiri': 'DISPOSITIVO/DX/DX MY-TH DRIVER SPECIAL NARIKIRI SET',
    'dx-myth-edge':            'ARMA/DX/DX MY-TH EDGE',
    'dx-zodiac-weapons-01':    'ARMA/DX/DX TWELVE ZODIAC ALLIANCE RIDER WEAPONS SET 01',
    'dx-rid-magnum':           'ARMA/DX/DX RID MAGNUM',
    'dx-maou-blade':           'ARMA/DX/DX MAOU BLADE',
    'dx-maou-driver':          'DISPOSITIVO/DX/DX MAOU DRIVER',
    'dx-maou-driver-blade-set':'DISPOSITIVO/DX/DX MAOU DRIVER & MAOU BLADE SET',
    'dx-rider-eggs-set-01':    'GIMMICK/DX/DX RIDER EGGS SET 01',
    'dx-rider-eggs-set-02':    'GIMMICK/DX/DX RIDER EGGS SET 02',
    'dx-legend-set-00':        'GIMMICK/DX/DX LEGEND RIDER EGGS SET 00',
    'dx-legend-set-01':        'GIMMICK/DX/DX LEGEND RIDER EGGS SET 01',
    'dx-legend-set-02':        'GIMMICK/DX/DX LEGEND RIDER EGGS SET 02',
    'dx-expack':               'DISPOSITIVO/DX/DX EXPACK',
    'dx-ridewatter-eggs':      'GIMMICK/DX/DX RIDEWATTER EGGS',
    'dx-hokokuro':             'DISPOSITIVO/DX/DX HOKOKURO',
    'dx-myth-phone':           'DISPOSITIVO/DX/DX MY-TH PHONE',

    # ---- DX RANDOM BOX
    'dx-random-box-01': 'GIMMICK/DX RANDOM BOX/DX RIDER EGGS RANDOM BOX 01',
    'dx-random-box-02': 'GIMMICK/DX RANDOM BOX/DX RIDER EGGS RANDOM BOX 02',

    # ---- BONE BUCKLES
    'dx-hammer-bone-buckle':
        'GIMMICK/BONE BUCKLES/DX HAMMER BONE BUCKLE',
    'dx-slashbone-buckle':
        'GIMMICK/BONE BUCKLES/DX SLASHBONE BUCKLE & RIDE EGGS 4 SET',
    'dx-bite-bone-buckle':
        'GIMMICK/BONE BUCKLES/DX BITE BONE BUCKLE & RIDE EGGS 6 SET',
    'dx-shot-bone-buckle':
        'GIMMICK/BONE BUCKLES/DX SHOT BONE BUCKLE & RIDE EGGS 10 SET',
}

# id -> archivo suelto, para productos de UNA sola imagen sin subcarpeta.
SUELTO = {
    'sg-kit-02':
        'DISPOSITIVO/SG MODEL KITS/MY-TH FIRST KIT 02-MYTH DRIVER HAMMER ON, RIDE EGGS 1 (NEKO).jpg',
    'sg-kit-03':
        'PROTAGONISTA/SG MODEL KITS/MY-TH FIRST KIT 03-KAMEN RIDER MYTH, RIDEWATTER.jpg',
    'sg-kit-04':
        'PROTAGONISTA/SG MODEL KITS/MY-TH FIRST KIT 04-KAMEN RIDER RID, RIDE EGGS 1 (NEZUMI Y NEKO).jpg',

    'promo-charadeco-cake':
        'GIMMICK/PROMOCIONALES/CHARADECO CAKE KAMEN RIDER MY-TH-Myth Seed Eggs (Charadeco ver.).jpg',
    'promo-heart-boots':
        'GIMMICK/PROMOCIONALES/HEART KAMEN RIDER MY-TH BOOTS SNACK SET-Myth Seed Eggs (Christmas ver.).jpg',
    'promo-telemaga-gaim':
        'GIMMICK/PROMOCIONALES/TELEVI MAGAZINE WINTER-Gaim Ride Eggs.jpg',
    'promo-hedgehog-campaign':
        'GIMMICK/PROMOCIONALES/HEDGEHOG SEED EGGS GET CAMPAIGN-Hedgehog Seed Eggs.jpg',
    'promo-kabuto20th-set':
        'GIMMICK/PROMOCIONALES/DX LEGEND RIDER EGGS KABUTO 20TH SET-Kabuto 20th Seed Eggs, Hercules Beetle Seed Eggs.jpg',
    'promo-super-terebikun':
        'GIMMICK/PROMOCIONALES/SUPER TEREBI-KUN-Ride Eggs 6 (Special ver.).jpg',
    'promo-telemaga-geats':
        'GIMMICK/PROMOCIONALES/TELEVI-KUN FEB-MAR-Geats Ride Eggs.jpg',

    'promo-store-tokyo':
        'GIMMICK/PROMOCIONALES/DX RIDER EGGS KAMEN RIDER STORE TOKYO SET-Myth Seed Eggs (Kamen Rider Store Tokyo ver.), Hato Seed Eggs.jpeg',
    'promo-store-nagoya':
        'GIMMICK/PROMOCIONALES/DX RIDER EGGS KAMEN RIDER STORE NAGOYA SET-Myth Seed Eggs (Kamen Rider Store Nagoya ver.), Koala Seed Eggs.jpeg',
    'promo-scratch':
        'GIMMICK/PROMOCIONALES/SCRATCH CARDDASS-Ride Eggs 1 (Gold ver.).jpeg',
    'promo-televi-kun':
        'GIMMICK/PROMOCIONALES/TELEVI-KUN-Ride Eggs 1 (Special ver.).jpeg',
}

# Productos cuya portada salta el 00 (la caja) y usa el 01.
PORTADA_01 = [
    'sg-sodo-myth', 'sg-sodo-maou', 'sg-sodo-datt', 'sg-sodo-rid',
    'dx-random-box-01', 'dx-random-box-02', 'sg-random-box-01',
]


# ------------------------------------------------------------------- PALETA
# Myth tiene DOS gimmicks: el masivo -Ride Eggs- llega por DX y SG, cada una
# con su contador (los dos tonos fuertes); el menor -Bone Buckles- va en rosa.
PALETA = {
    'gimmick':      '#f0b429',   # DX  — fuerte
    'gimmick_alt':  '#35d0d8',   # SG  — fuerte
    'gimmick_menor':'#ff8fab',   # Bone Buckles
    'protagonista': '#7ee0c2',
    'dispositivo':  '#e8c26a',
    'arma':         '#d98cf0',
    'aparicion':    '#9b8fb0',
    'ropa':         '#e8a07a',
    'extra':        '#8a8a8a',
}


# ------------------------------------------------------------- PROCEDENCIAS
# Catalogo central. El registro de Gimmicks (barra lateral) es OTRO, mas
# grueso -DX/SG-, definido dentro del propio index.html (Maestro 1 §5.1).
PROCEDENCIAS_USADAS = [
    'taf', 'sofv', 'shf',
    'sodo', 'sg-kit', 'sg-random',
    'dx', 'dx-random', 'buckles',
    'promo', 'gp',
    'pbandai', 'shimamura', 'crane', 'kodansha', 'tokullectibles', 'converge', 'avex',   # Ropa, Extras y nuevos
]
