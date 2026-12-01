/* =====================================================================
   CONFIGURACIÓN DEL ESTUDIO — este es el único archivo que necesita editar.
   ===================================================================== */
window.ESTUDIO = {

  /* 1) ID del experimento en DataPipe (pipe.jspsych.org).
        Cópielo de DataPipe y péguelo entre las comillas. */
  datapipeId: "P9cc8CKxpqTz",

  /* 2) Cuántos videos ve cada participante en cada parte. */
  videosPorParte: 5,

  /* 3) Carpeta donde están los videos (dentro de este mismo proyecto). */
  carpetaVideos: "videos/",

  /* 4) Banco de videos GENERADOS (Partes 1 y 3).
        Cada participante recibe al azar 5 para la Parte 1 y otros 5 distintos para la Parte 3.
        Para que no se repitan, ponga al menos el doble de "videosPorParte" (10 o más).
        Escriba el nombre exacto de cada archivo, con .mp4, entre comillas y separado por comas. */
  videosGenerados: [
    "ia_a1.mp4", "ia_a2.mp4", "ia_a3.mp4", "ia_a4.mp4", "ia_a5.mp4",
    "ia_b1.mp4", "ia_b2.mp4", "ia_b3.mp4", "ia_b4.mp4", "ia_b5.mp4"
  ],

  /* 5) Banco de videos REALES (Parte 2). Cada participante recibe al azar 5. */
  videosReales: [
    "real_01.mp4", "real_02.mp4", "real_03.mp4", "real_04.mp4", "real_05.mp4"
  ],

  /* 6) Botón «Saltar»: déjelo en false para participantes reales.
        Para probar, abra la página con ?skip=1 al final del enlace. */
  mostrarSaltar: false
};
