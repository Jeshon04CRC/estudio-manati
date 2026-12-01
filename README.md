# Estudio de percepción del movimiento animal: manatí

**Sitio del estudio:** https://jeshon04crc.github.io/estudio-manati/

Este repositorio contiene un estudio de percepción en línea. Evalúa si las personas perciben como natural el movimiento de un manatí animado cuyo nado lo genera un agente entrenado con aprendizaje por refuerzo (RL). Para eso compara sus respuestas ante ese movimiento con sus respuestas ante videos de manatíes reales.

El estudio forma parte de una investigación sobre comportamiento generado por IA para agentes virtuales no humanos en entornos de realidad virtual orientados a la conservación.

---

## Índice

1. [El estudio](#el-estudio)
2. [Diseño experimental](#diseño-experimental)
3. [Estímulos](#estímulos)
4. [Datos que se recogen](#datos-que-se-recogen)
5. [Arquitectura y herramientas](#arquitectura-y-herramientas)
6. [Estructura del repositorio](#estructura-del-repositorio)
7. [Configuración](#configuración)
8. [Limitaciones conocidas](#limitaciones-conocidas)

---

## El estudio

### Pregunta de investigación

> ¿Se percibe el movimiento de un manatí generado por un agente de RL tan natural como el de un manatí real? ¿Cambia esa percepción cuando la persona tiene videos reales como referencia?

Muchas personas nunca han visto un manatí. Por eso el estudio no pregunta directamente "¿esto es real o falso?". Pide calificar el movimiento antes de mostrar videos reales y vuelve a pedirlo después. Los videos reales funcionan como punto de referencia, pero nunca se identifican como reales.

### Principios del diseño

- **Solo movimiento.** Todas las preguntas tratan sobre cómo se mueve el manatí, no sobre cómo se ve.
- **Sin etiquetas.** El participante solo ve "Parte 1 de 3 · Video 2 de 5". Nunca se le dice qué videos son generados y cuáles son reales.
- **Apariencia igualada.** Todos los videos pasan por el mismo filtro visual (ver [Estímulos](#estímulos)), para reducir las diferencias de imagen entre lo real y lo generado.
- **Participación anónima.** La página no pide nombre ni correo. Cada participante recibe un código aleatorio. Se exige tener 18 años o más y dar consentimiento antes de empezar.

---

## Diseño experimental

Diseño intra-sujeto en tres partes, con un orden fijo:

```mermaid
flowchart LR
    A[Consentimiento] --> P1[Parte 1<br/>5 videos generados]
    P1 --> Q1[Preguntas de movimiento]
    Q1 --> P2[Parte 2<br/>5 videos reales]
    P2 --> Q2[Preguntas de movimiento]
    Q2 --> P3[Parte 3<br/>5 videos generados]
    P3 --> Q3[Preguntas de movimiento]
    Q3 --> C[Comparación<br/>Parte 2 vs Parte 3]
    C --> F[Edad, experiencia previa<br/>con manatíes, comentario]
```

| Parte | Videos | Qué mide |
|---|---|---|
| 1 | 5 generados, al azar del banco | Percepción del movimiento generado **sin referencia** |
| 2 | 5 reales, al azar del banco | Percepción del movimiento real (línea base) |
| 3 | 5 generados distintos a los de la Parte 1 | Percepción del movimiento generado **con referencia** (después de ver los reales) |

- Los videos de cada parte salen al azar de un banco. El orden dentro de cada parte también es aleatorio.
- Los videos se ven seguidos, sin preguntas entre uno y otro. Las preguntas llegan al final de cada parte y se refieren a los 5 videos de esa parte.
- Cada video dura como máximo 15 s. Si un archivo es más largo, la página lo corta en 15 s.

### Instrumento

**Después de cada parte** se hacen 4 preguntas, en escala de 1 a 10:

| Columna | Pregunta |
|---|---|
| `natural` | En general, ¿qué tan natural le pareció la forma en que se movía el manatí? |
| `fluid` | ¿Qué tan fluidos (suaves y continuos) fueron sus movimientos? |
| `coord` | ¿Qué tan coordinados le parecieron los movimientos del cuerpo, la cola y las aletas? |
| `like` | ¿Cuánto le gustó cómo se movía el manatí? |

**Después de la Parte 3** se hace una comparación con la Parte 2:

- ¿Notó alguna diferencia en la forma de moverse del manatí entre la Parte 2 y la Parte 3? (no / no estoy seguro / sí)
- Si responde "sí" o "no estoy seguro", aparecen dos preguntas más:
  - ¿Qué tan diferentes fueron los movimientos? (1 a 10)
  - ¿En qué notó la diferencia? Ritmo del nado, suavidad, giros, cola, aletas, postura, cómo subía/bajaba/se detenía, u otra cosa.

**Al final:**
- Edad, como número.
- ¿Había visto manatíes antes? (no / solo en videos / solo en persona / en videos y en persona)
- Comentario opcional.

La interfaz está disponible en español y en inglés.

---

## Estímulos

| Tipo | Origen | Uso |
|---|---|---|
| Generados | Simulación de un manatí animado (Unity) cuyo nado lo produce un agente de aprendizaje por refuerzo | Partes 1 y 3 |
| Reales | Videos de manatíes reales nadando | Parte 2 |

### Filtro visual común

Para que la comparación sea de movimiento y no de apariencia, todos los videos, reales y generados, pasan por el mismo filtro (`manati_filtro.py`, que no forma parte de este repositorio):

1. **Recorte del animal:** se separa el manatí del fondo con [`rembg`](https://github.com/danielgatis/rembg), modelo `isnet-general-use`. Solo se conserva el objeto más grande.
2. **Fondo común:** el fondo original se reemplaza por el mismo fondo azul en todos los videos (semilla fija).
3. **Estilo caricatura:** posterizado y tramado que dan a todos los videos el mismo aspecto plano.
4. **Formato común:** 1280×720 y sin audio.

Bibliotecas del filtro: Python, NumPy, OpenCV y Pillow.

Después del filtro, se eligen los mejores tramos de 15 s y se cortan con **ffmpeg** a H.264 (`libx264`), 30 fps y `+faststart`, para que se reproduzcan en cualquier navegador.

---

## Datos que se recogen

Al terminar, cada participante genera **un archivo CSV con una fila**. El archivo se envía por DataPipe a Google Drive.

| Columnas | Contenido |
|---|---|
| `participant` | Código aleatorio, o el valor de `?id=` / `?PROLIFIC_PID=` en el enlace |
| `started_at`, `finished_at`, `total_sec` | Inicio, fin (ISO 8601) y duración en segundos |
| `lang` | Idioma usado (`es` / `en`) |
| `screen`, `mobile` | Tamaño de la pantalla y si se respondió desde un celular |
| `pN_source` | `ia` o `real` para cada parte (N = 1, 2, 3) |
| `pN_clips` | Videos que vio en esa parte, en orden |
| `pN_watched` | Cuántos videos vio completos |
| `pN_natural`, `pN_fluid`, `pN_coord`, `pN_like` | Calificaciones de 1 a 10 |
| `c23_noticed` | 0 = no notó diferencia, 1 = no está seguro, 2 = sí |
| `c23_amount` | Qué tan diferentes le parecieron (1 a 10) |
| `c23_aspects`, `c23_aspect_other` | En qué notó la diferencia |
| `age` | Edad |
| `seen_manatees` | `never` / `video` / `in_person` / `both` |
| `final_comment` | Comentario libre |
| `skipped` | Pantallas saltadas (solo en modo de prueba) |
| `resumed` | Veces que el participante retomó el estudio después de recargar o cerrar la página |

### Comparaciones previstas

- **Parte 1 vs Parte 2:** sin referencia, ¿se califica igual el movimiento generado que el real?
- **Parte 3 vs Parte 2:** con referencia, ¿siguen pareciéndose las calificaciones?
- **Parte 1 vs Parte 3:** ¿cambia la percepción del movimiento generado después de ver los videos reales?
- **`c23_noticed`:** porcentaje de personas que no distinguen el movimiento generado del real.

---

## Arquitectura y herramientas

La aplicación es un **sitio estático sin servidor propio**. Todo corre en el navegador del participante. Las respuestas se envían al final a un servicio externo que las guarda.

```mermaid
flowchart LR
    U[Navegador del participante] -- descarga página y videos --> GH[GitHub Pages]
    U -- POST con el CSV --> DP[DataPipe<br/>pipe.jspsych.org]
    DP -- guarda el archivo --> GD[Google Drive<br/>del investigador]
```

| Herramienta | Para qué se usa | Cómo se usa |
|---|---|---|
| **HTML5 + CSS + JavaScript** (sin frameworks) | Toda la interfaz y la lógica del estudio | Un solo `index.html` con estilos y script dentro. No usa React ni jsPsych, ni necesita compilar nada. |
| **Elemento `<video>` de HTML5** | Reproducir los estímulos | Videos en silencio, con `playsinline` para celulares. Si el navegador bloquea la reproducción automática, aparece un botón "Reproducir". El siguiente video se precarga mientras se ve el actual. |
| **GitHub Pages** | Publicar la página y los videos | Sirve gratis el contenido de este repositorio. El archivo `.nojekyll` evita que GitHub procese el sitio con Jekyll. |
| **DataPipe** ([pipe.jspsych.org](https://pipe.jspsych.org)) | Guardar las respuestas sin servidor propio | Al final, la página hace un `POST` a `https://pipe.jspsych.org/api/data/` con `experimentID`, `filename` y el CSV como texto. Si falla, reintenta; si sigue fallando, ofrece descargar las respuestas. |
| **Google Drive** | Almacenamiento final de los datos | DataPipe escribe cada CSV en la carpeta de Drive vinculada al experimento. |
| **Google Fonts** (Sora, Figtree) | Tipografía | Se cargan desde Google. Si no cargan, la página usa la fuente del sistema. |
| **localStorage** | Recordar el idioma y el avance del participante | Guarda en el navegador del participante en qué pantalla va y lo que lleva respondido, para retomar si recarga o cierra la página (ver [Progreso guardado](#progreso-guardado)). |
| **Python + rembg + OpenCV + NumPy + Pillow** | Preparar los estímulos (fuera de este repositorio) | Filtro visual común (ver [Estímulos](#estímulos)). |
| **ffmpeg** | Cortar los clips de 15 s y codificarlos en H.264 | Preparación de los estímulos, fuera de línea. |

### Cómo funciona la página por dentro

- **`config.js`** define `window.ESTUDIO`: el ID de DataPipe, los bancos de videos y cuántos videos hay por parte. `index.html` lo lee al cargar.
- **Sorteo:** para cada participante se baraja el banco de generados. Los primeros 5 van a la Parte 1 y los 5 siguientes a la Parte 3. Del banco de reales salen 5 para la Parte 2. Si el banco de generados tiene menos del doble de videos por parte, la Parte 3 completa con repeticiones de la Parte 1.
- **Idioma:** todos los textos están en un diccionario español/inglés. El botón de idioma cambia los textos en la pantalla sin perder las respuestas.
- **Validación:** no se puede avanzar sin responder las preguntas obligatorias. La edad debe ser un número entre 18 y 99.
- **Envío:** el nombre del archivo combina el código, la fecha y un sufijo aleatorio, para que dos participantes nunca choquen (DataPipe rechaza nombres repetidos). Si el envío se reintenta, se usa el mismo nombre, así que una respuesta nunca queda guardada dos veces.

### Progreso guardado

Si el participante recarga la página, la cierra por error o se le va la conexión, vuelve al mismo punto al abrir de nuevo el enlace en el mismo navegador.

- Se guarda la pantalla en la que iba: introducción de una parte, el video exacto, las preguntas, la comparación o el cierre.
- También se guarda lo que llevaba marcado o escrito en esa pantalla: calificaciones, casillas, edad y comentarios.
- Se conservan los videos que le tocaron en el sorteo, así que al volver ve exactamente los mismos.
- Si recarga mientras ve un video, ese video empieza de nuevo.
- Al volver aparece el aviso "Continuamos donde lo dejó". La columna `resumed` cuenta cuántas veces retomó.
- Si ya envió sus respuestas y vuelve a abrir el enlace, ve "Ya completó este estudio". Así no se envía dos veces.
- Si el envío había fallado, al volver aparece directamente la opción de reintentar.
- El progreso se guarda solo en ese navegador y caduca a las 24 horas.
- Para empezar de cero en la misma computadora, por ejemplo con varios participantes en un laboratorio, abra el enlace con `?nuevo=1` o use el botón del panel del investigador.

### Panel del investigador

Se abre agregando `#investigador` al enlace (`…/estudio-manati/#investigador`). Los participantes no lo ven y permite:

- Confirmar que el ID de DataPipe está configurado.
- Enviar un archivo de prueba a Drive.
- Revisar cada video del banco: si carga, su duración y su resolución.
- Borrar el progreso guardado en ese navegador, para que la siguiente persona empiece desde el inicio.

---

## Estructura del repositorio

```
estudio-manati/
├── index.html     # Página del estudio: interfaz, lógica y textos ES/EN
├── config.js      # Configuración: ID de DataPipe, bancos de videos, videos por parte
├── .nojekyll      # Le indica a GitHub Pages que sirva los archivos tal cual
├── README.md      # Este documento
└── videos/
    ├── ia_*.mp4   # Videos generados (Partes 1 y 3)
    └── real_*.mp4 # Videos reales (Parte 2)
```

---

## Configuración

Todo lo que cambia entre versiones del estudio está en `config.js`:

| Clave | Significado |
|---|---|
| `datapipeId` | ID del experimento en DataPipe |
| `videosPorParte` | Videos que ve cada participante en cada parte (por defecto 5) |
| `carpetaVideos` | Carpeta de los videos (por defecto `videos/`) |
| `videosGenerados` | Lista de archivos del banco de generados |
| `videosReales` | Lista de archivos del banco de reales |
| `mostrarSaltar` | Muestra el botón "Saltar" (solo para pruebas) |

Parámetros que se pueden agregar al enlace:

| Parámetro | Efecto |
|---|---|
| `?lang=en` | Abre el estudio en inglés |
| `?id=P001` | Usa ese código de participante |
| `?PROLIFIC_PID=…` | Toma el código de participante de Prolific |
| `?skip=1` | Activa el botón "Saltar" para probar |
| `?nuevo=1` | Borra el progreso guardado en ese navegador y empieza de cero |

**Requisitos de los videos:** MP4 con códec **H.264**, 1280×720, sin audio y de unos 15 s. Chrome y Edge no reproducen MP4 con el códec MPEG-4 Part 2 (`mp4v`), que es el que escribe OpenCV por defecto. Esos videos se tienen que recodificar a H.264 antes de subirlos.

---

## Limitaciones conocidas

- **Orden fijo.** La Parte 3 siempre va de última. Una diferencia entre la Parte 1 y la Parte 3 puede deberse en parte a la referencia, pero también al cansancio o a la familiaridad con el animal.
- **Ángulo de cámara.** Los videos generados muestran al manatí sobre todo de costado. Algunos videos reales tienen otros ángulos, y eso puede influir en la comparación.
- **Apariencia.** El filtro común reduce las diferencias visuales, pero no las elimina. Por eso la comparación final pregunta en qué aspecto del movimiento se notó la diferencia.
- **Repeticiones.** Si el banco de generados tiene menos de 10 videos, algunos participantes ven un video repetido en la Parte 3.
- **Uso de datos.** GitHub Pages tiene un límite flexible de 100 GB de transferencia al mes. Con los videos actuales, cada participante descarga unos 70–90 MB, así que alcanza para alrededor de 1.000 participantes al mes.

---

**Autor:** Jefferson. Ingeniería en Computación, Instituto Tecnológico de Costa Rica (ITCR). Pasantía de investigación en la Technical University of Denmark (DTU).
