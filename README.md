# Estudio de movimiento del manatí (versión en línea)

Esta carpeta es el estudio completo, listo para publicar gratis en **GitHub Pages**.
Las respuestas se guardan en su **Google Drive** por medio de **DataPipe**, que también es gratis.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
|---|---|
| `index.html` | La página del estudio. No hace falta tocarla. |
| `config.js` | **Lo único que se edita:** el ID de DataPipe, la lista de videos y cuántos videos hay por parte. |
| `videos/` | Todos los videos (MP4 H.264, 1280×720, sin audio). |
| `.nojekyll` | Archivo vacío que GitHub Pages necesita. No lo borre. |

## Paso 1: DataPipe + Google Drive (donde quedan las respuestas)

DataPipe guarda cada participante como un archivo `.csv` en una carpeta de su Google Drive.
OSF ya no sirve para esto: DataPipe dejó de escribir en OSF el 16 de noviembre de 2026.

1. Entre a https://pipe.jspsych.org y cree una cuenta (**Sign up**).
2. Vaya a **Account Settings → Storage Providers** y pulse **Connect** junto a **Google Drive**. Inicie sesión con su cuenta de Google y dé permiso.
3. Pulse **New Experiment**:
   - Elija **Google Drive** como proveedor.
   - Escriba un **Title**, por ejemplo "Estudio manatí".
   - La carpeta es opcional. Si no elige ninguna, DataPipe usa `Mi unidad/DataPipe`.
   - Pulse **Create**.
4. En la página del experimento:
   - Active **Accept new data**.
   - Deje apagado **Data validation**.
   - Si quiere, ponga un **Session limit**, por ejemplo 200, para que no lleguen más respuestas de las que necesita.
5. Copie el **Experiment ID** que aparece en esa página.
6. Abra `config.js` con el Bloc de notas y pegue el ID entre las comillas de `datapipeId`:
   ```js
   datapipeId: "Ab12Cd34Ef56",
   ```

## Paso 2: revisar los videos

Abra la carpeta `videos` y confirme que están todos los que quiere usar. Si agrega o quita alguno, actualice la lista en `config.js` (vea "Cómo agregar o cambiar videos", más abajo).

## Paso 3: GitHub Pages (publica la página)

1. Cree una cuenta gratis en https://github.com.
2. Pulse **New repository**:
   - Nombre: `estudio-manati`.
   - Elija **Public**. GitHub Pages gratis solo funciona con repositorios públicos.
   - Marque **Add a README file**.
   - Pulse **Create repository**.
3. En el repositorio, pulse **Add file → Upload files**.
4. Arrastre **todo el contenido** de esta carpeta, incluida la carpeta `videos`. El archivo `.nojekyll` es oculto en Windows: si no aparece, súbalo después con **Add file → Create new file**, con ese nombre y sin contenido.
5. Pulse **Commit changes** y espere a que suban los videos.
6. Vaya a **Settings → Pages**:
   - En **Branch** elija `main` y `/ (root)`.
   - Pulse **Save**.
7. En uno o dos minutos aparece el enlace del estudio, por ejemplo:
   `https://SU-USUARIO.github.io/estudio-manati/`

## Paso 4: probar antes de mandarlo

1. Abra `https://SU-USUARIO.github.io/estudio-manati/#investigador`:
   - Debe decir **ID de DataPipe configurado**.
   - Pulse **Enviar un archivo de prueba**. En su carpeta de Google Drive debe aparecer un archivo `prueba_….csv`.
   - Pulse **Revisar videos**. Todos deben verse y mostrar su duración.
2. Haga el estudio completo una vez con el botón «Saltar», usando este enlace:
   `https://SU-USUARIO.github.io/estudio-manati/?skip=1`
   Al final debe aparecer un archivo nuevo en Google Drive.
3. Borre los archivos de prueba de Google Drive antes de empezar con participantes reales.

## Enlaces para los participantes

| Para qué | Enlace |
|---|---|
| Normal (español) | `https://SU-USUARIO.github.io/estudio-manati/` |
| En inglés | `https://SU-USUARIO.github.io/estudio-manati/?lang=en` |
| Con un código propio | `https://SU-USUARIO.github.io/estudio-manati/?id=P001` (el código queda en la columna `participant`) |
| Desde Prolific | Agregue `?PROLIFIC_PID={{%PROLIFIC_PID%}}` |

## Cómo agregar o cambiar videos

1. Prepare el video: MP4, **H.264**, 1280×720, 15 s y sin audio. Si usa otro códec, Chrome no lo reproduce.
2. En GitHub, entre a la carpeta `videos` y pulse **Add file → Upload files**.
3. Edite `config.js` en GitHub (ícono del lápiz) y agregue el nombre del archivo a `videosGenerados` o a `videosReales`.
4. Pulse **Commit changes**. En un minuto el estudio usa la lista nueva.

Para que los videos generados no se repitan entre la Parte 1 y la Parte 3, el banco de generados necesita al menos el doble de `videosPorParte`. Con 5 por parte son 10.

## Las respuestas

- Cada participante queda como un archivo `.csv` en la carpeta de Google Drive que eligió en DataPipe.
- Para descargar todo junto, seleccione los archivos en Google Drive y pulse **Descargar**. Google los entrega en un `.zip`.
- Columnas principales:
  - `p1_*`, `p2_*`, `p3_*`: preguntas de movimiento (1 a 10) de cada parte.
  - `p1_clips`, `p2_clips`, `p3_clips`: qué videos vio y en qué orden.
  - `c23_noticed`: 0 = no notó diferencia, 1 = no está seguro, 2 = sí.
  - `c23_amount`: qué tan diferentes le parecieron (1 a 10).
  - `c23_aspects`: en qué notó la diferencia.
  - `age`: edad.
  - `seen_manatees`: si había visto manatíes (never / video / in_person / both).
  - `final_comment`: comentario final.
  - `screen`, `mobile`: tamaño de la pantalla y si respondió desde un celular.
