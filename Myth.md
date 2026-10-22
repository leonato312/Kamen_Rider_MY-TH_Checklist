# Kamen Rider Myth — checklist de merchandising

Punto de entrada de este repositorio. La arquitectura —qué se cataloga, cómo
se ordena, cómo funcionan el catálogo central y la barra lateral— vive en los
documentos maestros de `D:\DG\` (`MAESTRO-1-CHECKLIST.md`,
`MAESTRO-2-INVESTIGACION.md`, `MAESTRO-3-CODIFICACION.md`) y **son la
autoridad**. Este archivo recoge únicamente lo que queda fuera de su alcance:
el cuestionario del maestro respondido para Myth, las excepciones reales que
Myth se ganó, y las lecciones de esta serie en concreto.

> **Aviso (2026-10-07):** los tres `MAESTRO-*.md` y la copia canónica de
> `tools/` **no están en el equipo donde se mantiene hoy este repositorio**
> (`D:\DG` solo contiene las cuatro series). Las citas "Maestro 1 §3" del
> código no se han podido contrastar; mandan las reglas ya implementadas.

Myth fue el primer repositorio migrado a la arquitectura de los maestros, y
también el primero en probar el pivote de enciclopedia (§10.2). Lo que se
aprendió ya está incorporado a los maestros; aquí solo queda el resto.

---

## 1. Identidad y excepciones declaradas

- **Franquicia · Serie:** Kamen Rider · Myth
- **Repositorio:** `leonato312/Kamen_Rider_MY-TH_Checklist` (rama `main`)
- **Sitio:** https://leonato312.github.io/Kamen_Rider_MY-TH_Checklist/
- **Clave de estado:** **`myth-catalog-v1`** (verificada contra el sitio
  publicado el 2026-10-07)
- **Estado:** `abierto` — sigue recibiendo waves

> **Corrección:** una versión anterior de este documento decía que la clave
> real era `krmyth-catalog-v1`. Era falso: el sitio publicado y este código
> usan `myth-catalog-v1`. **La clave no se toca nunca**: cambiarla no da
> error, deja la página en blanco al visitante con lo que llevaba marcado
> inaccesible bajo la clave vieja. Tampoco se renombra el repositorio (la
> dirección vieja daría 404).

**La carpeta de trabajo no tiene `.git`** (es una descarga del repo). Para
publicar hay que clonar el remoto, traer los cambios y revisar `git diff`
(§9). El push publica el sitio: **solo con confirmación explícita**.

---

## 2. Cuestionario del maestro, respondido

**Coleccionable principal:** los **Eggs**, en dos familias — **Ride Eggs**
(numerados, más las versiones Legend Rider) y **Seed Eggs** (temática animal,
más las Legend). Es el gimmick masivo. El menor son los **Bone Buckles**.
La barra lateral cuenta **93 piezas** (DX 65 · SG 12 · GP 12 · Buckles 4).

**Tamaño del catálogo (2026-10-23):** 147 productos, 151 tarjetas (los
productos cruzados salen en más de una sección), 219 piezas.

| Categoría | Rótulo | Tarjetas |
|---|---|---|
| protagonista | Riders | 32 |
| dispositivo | Drivers | 15 |
| arma | Armas | 7 |
| gimmick | Eggs & Buckles | 32 |
| **ropa** | **Ropa** | **58** |
| **extra** | **Extras** | **7** |

`mecha` se omite: Myth no tiene mechas. `aparicion` no tiene productos todavía.

**Orden de las secciones:** Riders → Drivers → Armas → Eggs & Buckles
(con Promocionales dentro) → **Ropa → Extras al final del todo**, para que
no estorben visualmente (decisión del usuario).

**Por qué "Eggs" y no otra transcripción:** Bandai escribe エグズ, en alfabeto
latino EGZ. Se descartó EGZ por opaco y "Ex" por ser una transcripción
inicial; se eligió **Eggs** porque son huevos y así se lee solo.
"Myceed" se occidentalizó a **"Myth Seed Eggs"**.

**Todas las tarjetas son marcables** (Pendiente / Reservado / Obtenido) desde
el 2026-09-30, pero **solo los Eggs alimentan la barra lateral**:
`piezaEstado()` deriva de `contains`, no de la categoría. Marcar una prenda no
mueve ningún contador salvo que traiga un Egg de regalo (Hibiki, Majade…).

**Riders:** MY-TH, MAOU, DATT, RID, JAO, TIGUL, MUTON, VANKEN, KEI —
romanización de la caja. Cada línea (TAF, Soft Vinyl, SO-DO, SG Model Kits,
S.H.Figuarts, GP, CONVERGE) es su propia fila.

**Dispositivo:** MY-TH Driver (DX, SG Model Kits y Hammer On), Maou Driver, y
accesorios (MY-TH Phone, Expack, Hokokuro — este último es dispositivo de
brazo, decisión del usuario: manda sobre lo que sugiera la foto).

**Armas:** MY-TH Edge, Rabbit Sword, Snake Size, Dog Gun (Weapons Set 01),
Rid Magnum y Maou Blade.

**Procedencias usadas (catálogo central):** `taf`, `sofv`, `shf`, `sodo`,
`sg-kit`, `sg-random`, `dx`, `dx-random`, `buckles`, `promo`, `gp`, y las
nuevas de Ropa/Extras: `pbandai` (Premium Bandai), `shimamura`, `crane`,
`kodansha`, `tokullectibles`, `converge`. La barra lateral usa un registro
más grueso (`dx`, `sg`, `gp`).

**Paleta:** ámbar (DX) y cian (SG) reservados al coleccionable principal;
rosa para los Buckles; un tono suave por categoría (Ropa: `#e8a07a`).

**Sets que absorben otros productos:** DX Narikiri Set → DX RID SET →
(DX Driver + Hammer Bone Buckle); Slashbone Buckle set independiente; Maou
Driver & Blade set. La cobertura es transitiva y cada absorbente declara en
`contains` **todo** lo que entrega, incluida la pieza del dispositivo.

---

## 3. Decisiones propias de Myth, con su porqué

**Una pieza por línea, aunque el Egg sea "el mismo".** El Faiz Ride Eggs del
DX My-th Phone (`faiz-ride-eggs`, línea DX) y el de la SG Rider Eggs Random
Box 02 (`sg-faiz-ride-eggs`, línea SG) cuentan **por separado**, aunque Candy
diga que comparten voz y diseño. Mismo criterio que `ride-eggs-4` /
`sg-ride-eggs-4` y `ride-eggs-8` / `sg-ride-eggs-8`: quien busca la línea SG
no da por hecha la DX.

**Entrega de las cajas de azar.** Random Box DX, GP y gashapon van
`entrega:"incierta"`: marcar la caja cuenta una de sus piezas posibles y
quedan fuera de la deducción de cobertura.

**"Rider Hero Series" es el nombre comercial de los Soft Vinyl.** La
procedencia sigue siendo `sofv` ("Soft Vinyl"); los títulos conservan el
nombre oficial de caja. El **MY-TH Origin** (先代, exclusivo Kamen Rider Store,
¥1,980, 10 oct) es una ficha `sofv` nueva, distinta del `sv-myth` de ¥880.

**`gp-stagbeetle-seed-eggs` se queda como "Stag Beetle".** Las fuentes dicen
カブトムシ; la americanización oficial es esa. No se cambia.

**SCRATCH CARDDASS se queda, retitulado como campaña**: cataloga el premio
(un Ride Eggs 1 Gold ver.), no cartas. `HOKOKURO` no es arma.

**Sin galería desplegable en la tarjeta**; las fotos se abren pulsando la
portada. Nunca una segunda página por producto: es una checklist.

### 3.1 Ropa y Extras (2026-10-07)

- **Ropa es categoría nueva, ampliación propia de Myth** (la arquitectura solo
  trae `extra`). `tools/audit_maestro.py` de este repositorio acepta `ropa`
  (en `CATEGORIAS` y `CATEGORIA_FOLDER`): **es la única herramienta tocada**
  y esa es su excepción declarada. Va antes de `extra`.
- **Qué entra en Ropa:** ropa y **accesorios de vestir**: camisetas, camisas,
  trainers, parkas, capas, delantales, corbatas, anillos, mochila, tote,
  toalla, parches. **Extras:** todo lo demás (reloj, llaveros, charms,
  libros, daiza…).
- **Un producto por diseño, color o talla que se compra por separado.** La
  camiseta Hero (10 diseños: MY-TH, MAOU, RID, TIGUL, DATT, JAO, MUTON, KEI,
  VANKEN, HIBIKI) son 10 fichas, cada una con su subcarpeta. Todas comparten
  la misma pieza de regalo (`hibiki-ride-eggs`, exclusiva de ropa). Antes era
  una sola ficha "para las diez": **se revirtió a propósito**.
- **Ids conservados:** `promo-hero-tshirt` quedó en el diseño MY-TH y
  `promo-shimamura-trainer` en el diseño negro, para no borrar el estado
  guardado de quien ya los marcó.
- **Una pieza de ropa que trae Egg** (camiseta, trainer): `categoriasDe()`
  retira `gimmick` por la regla de mezcla, así que el producto vive solo en
  Ropa; el Egg se ve en el desplegable "Incluye" y sigue contando en la barra
  lateral.
- **Shimamura:** solo ropa con licencia de la serie. Entran los 3 trainers
  kids con Egg, el trainer adulto "Reiwa" (Zero-One a MY-TH) y los 5
  pull-parka (nombrados por color: no se pudo identificar el Rider con
  certeza). **El trainer de Den-O queda fuera** (no es de Myth). No se
  añadieron pijamas, calcetines ni ropa interior de Shimamura.
- **Carpetas:** `ROPA/<PROCEDENCIA>/<PRODUCTO>/` y
  `EXTRA/<PROCEDENCIA>/<PRODUCTO>/`; la procedencia se mantiene (la exige la
  auditoría) y `00` = portada. Las rutas viejas de la camiseta y el trainer
  (`GIMMICK/PROMOCIONALES/…`) ya no existen.
- **Sin foto = no entra.** Un producto que ni con búsqueda exhaustiva tiene
  imagen no se publica; se guarda en `D:\DG\PENDIENTES_IMAGENES_MYTH.md` y
  su definición en `D:\DG\myth_build_2026-10-07\myth_pendientes_data.py`.

### 3.2 Fechas

- **`date` es la fecha de entrega, no de reserva.** Excepción expresa del
  usuario: **la camiseta Hero va al 14-sep-2026** (apertura de pedido en
  Premium Bandai; el envío es "octubre"), y solo esa línea.
- **Premium Bandai** publica mes de envío, no día: se usa el día 15 con
  `dateExact:false`, que se dibuja "N/D mes aa".
- **Fecha totalmente desconocida:** centinela `2099-12-31`; `fmtDate()` la
  dibuja "N/D" (así el Daiza). El precio desconocido se dibuja con
  `priceLabel:"N/D"`.
- **Correcciones aplicadas el 2026-10-07** (contra Bandai Toys, 39/39):
  DX Ridewatter Eggs, TAF MY-TH, TAF Maou y TAF Datt → **19-sep**;
  SG Random Box 01 → **5-oct**; los 4 SO-DO → **21-sep** (fuente secundaria:
  Crane Joe; 1999 dice "septiembre, parte final").

### 3.3 Imágenes

- Se usa la ficha oficial siempre que existe (Premium Bandai/Bandai Toys,
  gashapon.jp, Candy blog); para ropa de Shimamura, el póster oficial
  recortado por diseño. Nunca una imagen genérica repetida: si no hay foto
  propia, el producto espera (§3.1).
- **SO-DO MY-TH:** la caja (`00`) se quitó de la página; la portada es la
  figura (`01`). Maou, Datt y Rid se dejan como están.

---

## 4. Puntos abiertos

- **SO-DO EGZ1 está completo (10 tipos):** MY-TH A/B, Maou A/B, Datt A/B,
  Rid A/B y Zeztz A/B (Feat. Zeztz). **EGZ2 (dic) solo tiene 4 tipos
  revelados** y aquí solo entran Jao y Vanken (los únicos con foto); Rid
  (con Rid Magnum, nº 11) y Maou (con Maou Blade, nº 12) esperan foto.
- **Productos sin imagen que siguen fuera** (no hay foto ni siquiera en
  Bandai, LadyEve, Candy blog, X, Threads o TikTok; Bandai Toys y gashapon.jp
  estaban en mantenimiento el 2026-10-23): GP Rider Eggs 03 (nov: Dragonfly,
  Wizard, Ghost, G3, Birth, Mach), revista *Uchusen* vol.195, charms de crane
  game, face pouch, SO-DO EGZ2 Rid y Maou, DX Rider Eggs Set 03 (contenido
  sin revelar) y todo lo no oficial (Power Up, nuevo Rival Rider, TAF Rival G,
  Zodiac Weapons Set 03 y lo de 2027). Revisar tras la revelación oficial
  del 1-nov.
- **Oficial nuevo agregado el 2026-10-23:** DX Legend Rider Eggs Set 03, 04 y
  05; DX Zodiac Weapons Set 02; los 4 DX Expack de colores (Ika, Kingyo, Ebi,
  Sazae Seed Eggs; las carpetas llevan la versión entre paréntesis porque un
  nombre que termina en punto da 404); SO-DO EGZ2 Muton y Tigul; el libro
  *MY-TH to Asobo!* (Ride Eggs 8 Special ver.); el CD "One Shot" + juguete
  (THE RAMPAGE Seed Eggs, procedencia `avex`). SG Random Box 02 pasa al
  9-nov y SO-DO EGZ2 al 14-dic (fechas oficiales).
- **Daiza My-th Edition** está con fecha y precio N/D (solo hay listado de
  Tokullectibles).
- **Peluches y acrílicos:** no se ha encontrado ninguno todavía.
- **Capas del zodiaco:** hay foto plana de las 9; solo el Gato tiene fotos con
  modelo. Falta confirmar qué emblema lleva cada foto con modelo del resto.
- **Hero T-shirt:** su fecha (14-sep) es una excepción declarada (§3.2).
- **`SHF`** tiene dos productos (MY-TH feb 2027, Maou mar 2027).
- **Los originales en alta resolución y los `FICHA/` no están respaldados en
  ningún repositorio Git** (`.gitignore` los excluye a propósito). Verificar
  el respaldo de Google Drive antes de necesitarlos.

---

## 5. Errores que costaron tiempo

**Un ternario compacto disparó un falso ALTO en `audit_maestro.py`.** El check
que cuenta productos busca `title:`; un `fuente?fuente.title:""` coincidía con
ese patrón sin ser un producto. Se corrigió con `(?<!\.)`, no retorciendo el
código.

**Un nombre de función cambiado rompió un check del maestro** que buscaba
literalmente `entregaGimmick`. Ahora inspecciona el cuerpo real.

**Un producto sin subcarpeta numerada rompió su portada silenciosamente**
(`MY-TH FIRST KIT 02`): `check_urls.py` no lo vio, `audit.py` sí.

**Deducir a ojo qué set absorbe a cuál falló dos veces seguidas.** Por eso
`componentes` existe y la auditoría **deduce** la cobertura.

**`Myth.md` decía una clave de estado que no era la real** (§1) y se quedó
atrás respecto al código durante semanas (47 filas cuando había 64). La
fuente de verdad es el código y el sitio publicado; este documento se
contrasta contra ellos.

**Una lista cerrada de categorías en la auditoría** hizo saltar un ALTO y un
MEDIO al añadir `ropa`: se ampliaron `CATEGORIAS` y `CATEGORIA_FOLDER`.

**Dejar la coma al insertar productos al final de `PRODUCTS`.** El último
producto antiguo no llevaba coma; sin ella la página quedó en blanco (0
tarjetas, sin error visible en la consola).

**Un precio "sin impuestos" mezclado con precios con impuestos** (¥540 contra
¥594, SG Random Box 01): corregido a ¥594 el 2026-10-07. La checklist usa
siempre el precio con impuestos.

---

## 6. Lo que se probó y no funcionó

- **Ampliar el marcado a las 7 categorías con una barra lateral propia por
  categoría.** Se revirtió el mismo día: nadie "completa" sus Drivers. Solo
  Gimmicks alimenta la barra; desde el 30-sep todas las tarjetas son marcables
  pero sin contador propio.
- **Calendario de waves como vista principal.** No escala a una franquicia
  con décadas de trasfondo; sustituido por categoría → procedencia.
- **Desplegable de galería en la tarjeta** y **una página por producto.**
- **Exigir que cada ficha de referencia se llamara igual que un producto.**
- **Fiarse del `.xlsx` para los nombres de producto.** Transcribe mal la
  mitad; mandan los nombres de las cajas.
- **Reddit.** La extensión de Chrome bloquea el dominio ("safety
  restrictions"); no se intentó saltar el bloqueo.
- **Búsqueda por hashtag en Instagram:** muestra solo un mosaico de imágenes,
  sin texto; sirve solo como habilitador cuando una búsqueda web de imágenes
  coincide con una publicación.
- **Buscar productos sin anunciar en X/Threads:** no hay resultados; Bandai
  Toys solo lista lo ya oficial (39 productos).

---

## 7. Fuentes de esta serie

| Para qué | Fuente |
|---|---|
| Lista oficial de juguetes | toy.bandai.co.jp/ja/series/rider/item/?brand=my-th&p=1..4 |
| Shokugan | Candy Staff Blog (bandaicandy.hateblo.jp) |
| Gashapon | gashapon.jp/rider (las fichas comparten imágenes con Premium Bandai) |
| Calendario completo y retailers | cranejoe.blog.jp (juguetes, shokugan, gashapon, otros) |
| Ropa y accesorios | Premium Bandai (vía LadyEve), Shimamura Park |
| Preventas | tokullectibles.com (`/collections/kamen-rider-my-th/products.json`) |
| Fotos | Premium Bandai/Bandai CDN, 1999.co.jp (Hobby Search), Candy blog |
| Productos nuevos (redes) | X, Threads, Instagram, TikTok; cuentas: `gua.voxy`, `rangerboard`, 🇹🇭 KantaphatMM TokuAnime TH |
| Tienda | @KamenRiderStore (Soft Vinyl exclusivo) |

**CDN de Bandai:** `https://bandai-a.akamaihd.net/bc/img/model/xl/<id>_<n>.jpg`
(`xl` = 1200 px; `b` = 560 px). Se numera `<n>` desde 1 hasta que el servidor
devuelve 404. El id de producto (`1000258358`) sale del enlace de Premium
Bandai o de la ficha de gashapon.jp. Se descarga con `User-Agent` y `Referer`.
Los `.webp` se generan con Pillow (1600 px la galería, 700 px la portada;
nunca se amplía).

---

## 8. Cómo se construyó la ampliación de 2026-10-07

Los guiones están guardados en `D:\DG\myth_build_2026-10-07\` (fuera del
repositorio): `ropa2.py` (motor + datos de Ropa/Extras, idempotente desde
`index.pre-ropa.html` y `serie.pre-ropa.py`), `extras_extra.py` (productos
nuevos), `dlpb.py` (descarga del CDN) y `myth_pendientes_data.py` (productos
retirados por falta de imagen). Dependen de una carpeta temporal con las
imágenes descargadas, que **no** se conserva: para repetir hay que volver a
bajar las fotos.

Cambios de motor en `index.html`: `ropa` en `CATEGORIA_ORDEN`, `ROTULOS` y
`CAT_COLOR`; token `--ropa`; procedencias nuevas; la tarjeta dibuja solo el
marcador si el producto no tiene `img`; `fmtDate()` devuelve "N/D" para el
centinela `2099`.

---

## 9. Publicación

```
se sube          index.html + los .webp + tools/ + este .md + serie.py
se queda local   originales + FICHA/ + hojas de cálculo de apoyo
```

1. Clonar `leonato312/Kamen_Rider_MY-TH_Checklist` en una carpeta de trabajo y
   traer encima `index.html`, `serie.py`, `Myth.md`, `tools/` y las carpetas con
   `.webp`.
2. Revisar `git diff`.
3. Auditorías en verde: `audit.py`, `audit_maestro.py`, `check_urls.py`.
4. Commit en español, con título descriptivo y cuerpo que explique el porqué.
5. **Push solo con confirmación del usuario.** Pages tarda 1–2 minutos; un 404
   justo después no es un fallo.

Los productos sin imagen ya no están en `index.html`, así que no inflan el
contador de la barra lateral.
