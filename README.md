# Estudio de percepción del movimiento animal: manatí

**Sitio del estudio:** https://jeshon04crc.github.io/estudio-manati/

Este repositorio contiene un estudio de percepción en línea sobre el movimiento de un manatí animado cuyo nado lo genera un agente entrenado con aprendizaje por refuerzo (RL). El estudio mide cómo califican las personas el realismo de ese movimiento antes y después de ver videos de manatíes reales.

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

> ¿Cambia la percepción del realismo del movimiento generado después de ver cómo se mueven manatíes reales?

La mayoría de las personas nunca ha visto un manatí. Por eso el estudio mide la percepción del movimiento generado dos veces:
- antes de que la persona tenga una referencia;
- después de una fase de calibración con videos reales.

La comparación entre ambas mediciones la hace el equipo de investigación en el análisis. Al participante nunca se le pide comparar partes.

### Principios del diseño

- **Solo movimiento.** Las preguntas tratan sobre cómo se mueve el manatí, no sobre cómo se ve.
- **Presentación simplificada y explicada.** Antes de los videos se explica que la presentación visual se simplificó a propósito: se quitó el fondo y todos los videos tienen el mismo fondo y estilo. Así la atención va a los movimientos y no al aspecto del animal ni a su entorno.
- **Sin revelar la hipótesis.** La información para participantes describe el procedimiento, pero no las hipótesis ni los resultados esperados, para no influir en las respuestas.
- **Contrabalanceo.** La mitad de los participantes ve el grupo A de videos generados en la Parte 1 y el grupo B en la Parte 3. La otra mitad los ve en el orden contrario.
- **Consentimiento informado y datos seudonimizados.** Antes de empezar se muestran la información del estudio y el formulario de consentimiento. Cada participante recibe un código personal aleatorio, que le permite pedir que se borren sus datos.

---

## Diseño experimental

Diseño intra-sujeto en tres partes, con contrabalanceo del orden de los grupos de videos generados:

```mermaid
flowchart LR
    I[Información del estudio] --> K[Consentimiento<br/>+ código personal]
    K --> N[Aviso sobre la<br/>presentación simplificada]
    N --> P1[Parte 1 · Evaluación inicial<br/>5 videos generados<br/>grupo A o B]
    P1 --> Q1[Preguntas de movimiento]
    Q1 --> P2[Parte 2 · Calibración<br/>5 videos reales<br/>sin preguntas]
    P2 --> P3[Parte 3 · Evaluación posterior<br/>5 videos generados<br/>el otro grupo]
    P3 --> Q3[Las mismas preguntas<br/>que en la Parte 1]
    Q3 --> F[Edad, experiencia previa<br/>con manatíes, comentario]
    F --> D[Envío + debriefing<br/>se revela que las Partes 1 y 3<br/>son animaciones generadas]
```

| Parte | Videos | Qué se le dice al participante | Preguntas |
|---|---|---|---|
| 1 · Evaluación inicial | 5 generados, del grupo A o del B | "videos cortos de un manatí" | Sí |
| 2 · Calibración | 5 reales | Se le dice explícitamente que son manatíes reales, para darle una referencia común de cómo se mueve un manatí real | No |
| 3 · Evaluación posterior | 5 generados, del otro grupo | "otros videos cortos de un manatí" | Sí, las mismas que en la Parte 1 |

- **Lo que se compara:** las calificaciones de la Parte 1 contra las de la Parte 3. La Parte 2 es solo una fase de calibración entre ambas.
- **Contrabalanceo:** el orden del grupo de videos (A→B o B→A) lo asigna DataPipe con su función *condition assignment*, que alterna 0, 1, 0, 1… entre participantes. También hay enlaces fijos (`?orden=AB` y `?orden=BA`). Si la asignación de DataPipe no está activa, el orden se elige al azar. La columna `order_source` registra cuál de los tres métodos se usó.
- **Debriefing:** después de enviar las respuestas, la pantalla final explica que los videos de las Partes 1 y 3 son animaciones de un manatí virtual cuyos movimientos generó el agente de aprendizaje por refuerzo, y cuál es el objetivo del estudio. También ofrece borrar los datos escribiendo al correo de contacto con el código personal. Antes de eso no se revela, para no influir en las respuestas.
- **Orden dentro de cada parte:** los 5 videos se muestran en orden aleatorio, uno tras otro, sin preguntas entre ellos.
- **Duración de cada video:** máximo 15 s. Si un archivo es más largo, la página lo corta.

### Instrumento

Después de la Parte 1 y de la Parte 3 se hacen las mismas 5 preguntas, en escala de 1 a 10:

| Columna | Pregunta |
|---|---|
| `realistic` | ¿Qué tan realistas le parecieron los movimientos del manatí? |
| `natural` | En general, ¿qué tan natural le pareció la forma en que se movía el manatí? |
| `fluid` | ¿Qué tan fluidos (suaves y continuos) fueron sus movimientos? |
| `coord` | ¿Qué tan coordinados le parecieron los movimientos del cuerpo, la cola y las aletas? |
| `like` | ¿Cuánto le gustó cómo se movía el manatí? |

**Al final:**
- Edad, como número.
- ¿Había visto manatíes antes? (no / solo en videos / solo en persona / en videos y en persona)
- Comentario opcional.

La interfaz está disponible en español y en inglés.

### Información para participantes y consentimiento

La estructura sigue la plantilla de estudio del grupo de investigación:
- **Información del estudio:** procedimiento, riesgos, voluntariedad y anonimato, privacidad, compensación y contacto. Se puede guardar o imprimir.
- **Formulario de consentimiento:**
  - cinco afirmaciones que hay que marcar;
  - una elección obligatoria sobre el uso posterior de los datos (sí/no);
  - el código personal del participante.

Si la persona no acepta, no se registra nada. Los datos de contacto, los años de conservación, la compensación y la aprobación ética se configuran en `config.js`.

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
| `participant` | Código personal aleatorio, o el valor de `?id=` / `?PROLIFIC_PID=` en el enlace |
| `started_at`, `finished_at`, `total_sec` | Inicio, fin (ISO 8601) y duración en segundos |
| `consent_at` | Momento en que aceptó el consentimiento |
| `data_further_use` | `yes` / `no`: permiso para usar los datos fuera de este estudio |
| `lang` | Idioma usado (`es` / `en`) |
| `screen`, `mobile` | Tamaño de la pantalla y si se respondió desde un celular |
| `set_order`, `order_source` | Orden de los grupos (`A→B` / `B→A`) y cómo se asignó (`datapipe`, `url`, `random`) |
| `p1_set`, `p3_set` | Grupo de videos generados de la Parte 1 y de la Parte 3 |
| `p1_clips`, `p2_clips`, `p3_clips` | Videos que vio en cada parte, en orden |
| `p1_watched`, `p2_watched`, `p3_watched` | Cuántos videos vio completos en cada parte |
| `p1_realistic` … `p1_like` | Calificaciones de la Parte 1 (1 a 10) |
| `p3_realistic` … `p3_like` | Calificaciones de la Parte 3 (1 a 10) |
| `age` | Edad |
| `seen_manatees` | `never` / `video` / `in_person` / `both` |
| `final_comment` | Comentario libre |
| `skipped` | Pantallas saltadas (solo en modo de prueba) |
| `resumed` | Veces que el participante recargó la página y retomó el estudio |

### Análisis previsto

- **Comparación principal:** `p1_*` contra `p3_*`, la percepción del movimiento generado antes y después de la calibración.
- **Control del grupo de videos y del orden:** incluir `p1_set` / `set_order` como factor, para separar el efecto de la calibración de las diferencias entre los grupos A y B.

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
| **localStorage / sessionStorage** | Recordar el idioma y el avance del participante | `localStorage` recuerda el idioma. `sessionStorage` guarda en qué pantalla va y lo que lleva respondido, para retomar si recarga la página. Se borra al cerrar la pestaña (ver [Progreso guardado](#progreso-guardado)). |
| **Python + rembg + OpenCV + NumPy + Pillow** | Preparar los estímulos (fuera de este repositorio) | Filtro visual común (ver [Estímulos](#estímulos)). |
| **ffmpeg** | Cortar los clips de 15 s y codificarlos en H.264 | Preparación de los estímulos, fuera de línea. |

### Cómo funciona la página por dentro

- **`config.js`** define `window.ESTUDIO`: el ID de DataPipe, los bancos de videos y cuántos videos hay por parte. `index.html` lo lee al cargar.
- **Asignación:** al aceptar el consentimiento se pide el orden a DataPipe (A→B o B→A). La Parte 1 usa un grupo, la Parte 3 el otro, y la Parte 2 los videos reales. Dentro de cada parte el orden de los videos es aleatorio.
- **Idioma:** todos los textos están en un diccionario español/inglés. El botón de idioma cambia los textos en la pantalla sin perder las respuestas.
- **Validación:** no se puede avanzar sin responder las preguntas obligatorias. La edad debe ser un número entre 18 y 99.
- **Envío:** el nombre del archivo combina el código, la fecha y un sufijo aleatorio, para que dos participantes nunca choquen (DataPipe rechaza nombres repetidos). Si el envío se reintenta, se usa el mismo nombre, así que una respuesta nunca queda guardada dos veces.

### Progreso guardado

Si el participante **recarga la página**, por ejemplo con F5 o porque el navegador la recargó, vuelve al mismo punto. Si **cierra la pestaña o el navegador**, el estudio empieza de cero la próxima vez.

- Se guarda la pantalla en la que iba: introducción de una parte, el video exacto, las preguntas, la comparación o el cierre.
- También se guarda lo que llevaba marcado o escrito en esa pantalla: calificaciones, casillas, edad y comentarios.
- Se conservan los videos que le tocaron en el sorteo, así que al recargar ve exactamente los mismos.
- Si recarga mientras ve un video, ese video empieza de nuevo.
- Al recargar aparece el aviso "Continuamos donde lo dejó". La columna `resumed` cuenta cuántas veces recargó.
- Si recarga después de enviar, ve "Ya completó este estudio" y no se envía dos veces.
- Si el envío había fallado, al recargar aparece directamente la opción de reintentar.
- Técnicamente, el avance se guarda en `sessionStorage`, que el navegador conserva al recargar y borra al cerrar la pestaña.
- `?nuevo=1` en el enlace, o el botón del panel del investigador, borran el avance sin cerrar la pestaña.

### Panel del investigador

Se abre agregando `#investigador` al enlace (`…/estudio-manati/#investigador`). Los participantes no lo ven y permite:

- Confirmar que el ID de DataPipe está configurado.
- Enviar un archivo de prueba a Drive.
- Probar si la asignación de condiciones (contrabalanceo) de DataPipe está activa.
- Ver los enlaces con orden fijo (`?orden=AB` / `?orden=BA`).
- Revisar si faltan datos de contacto en `config.js`.
- Revisar cada video de los grupos A, B y reales: si carga, su duración y su resolución.
- Borrar el avance guardado en esa pestaña.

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
| `informacion` | Investigador, institución, correo, supervisión, años de conservación, compensación y aprobación ética, para la información del estudio |
| `videosGrupoA`, `videosGrupoB` | Los dos grupos de videos generados (contrabalanceados entre las Partes 1 y 3) |
| `videosReales` | Videos reales de la Parte 2 |
| `idiomaInicial` | Idioma con el que abre la página (`es` / `en`) |
| `mostrarSaltar` | Muestra el botón "Saltar" (solo para pruebas) |

Parámetros que se pueden agregar al enlace:

| Parámetro | Efecto |
|---|---|
| `?lang=en` | Abre el estudio en inglés |
| `?id=P001` | Usa ese código de participante |
| `?PROLIFIC_PID=…` | Toma el código de participante de Prolific |
| `?orden=AB` / `?orden=BA` | Fija el orden de los grupos de videos generados |
| `?skip=1` | Activa el botón "Saltar" para probar |
| `?nuevo=1` | Borra el avance guardado en esa pestaña y empieza de cero |

**Requisitos de los videos:** MP4 con códec **H.264**, 1280×720, sin audio y de unos 15 s. Chrome y Edge no reproducen MP4 con el códec MPEG-4 Part 2 (`mp4v`), que es el que escribe OpenCV por defecto. Esos videos se tienen que recodificar a H.264 antes de subirlos.

---

## Limitaciones conocidas

- **Efecto de la repetición.** La Parte 3 siempre va después de la Parte 1. El contrabalanceo de los grupos A y B controla las diferencias entre estímulos, pero una diferencia entre la Parte 1 y la Parte 3 puede deberse en parte al cansancio o a la familiaridad con la tarea, no solo a la calibración.
- **Ángulo de cámara.** Los videos generados muestran al manatí sobre todo de costado. Algunos videos reales tienen otros ángulos, y eso puede influir en la comparación.
- **Apariencia.** El filtro común reduce las diferencias visuales, pero no las elimina.
- **Uso de datos.** GitHub Pages tiene un límite flexible de 100 GB de transferencia al mes. Con los videos actuales, cada participante descarga unos 70–90 MB, así que alcanza para alrededor de 1.000 participantes al mes.

---

**Autor:** Jefferson. Ingeniería en Computación, Instituto Tecnológico de Costa Rica (ITCR). Pasantía de investigación en la Technical University of Denmark (DTU).
