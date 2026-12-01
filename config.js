/* =====================================================================
   CONFIGURACIÓN DEL ESTUDIO — este es el único archivo que necesita editar.
   ===================================================================== */
window.ESTUDIO = {

  /* 1) ID del experimento en DataPipe (pipe.jspsych.org). */
  datapipeId: "P9cc8CKxpqTz",

  /* 2) Datos que aparecen en la información para participantes y en el consentimiento.
        Revíselos con su supervisor antes de publicar. */
  informacion: {
    investigador: "Jefferson J. Salas Cordero",
    institucion: "Technical University of Denmark (DTU), Department of Engineering Technology",
    direccion: "",                       /* opcional: dirección postal */
    correo: "salascordero2003@gmail.com",
    supervision: "Supervisión: Dr. Daniel Zielasko (DTU) y Prof. Yuen C. Law (ITCR).",
    aniosConservacion: 10,               /* años que se guardan los datos seudonimizados */
    compensacion: {
      es: "No se ofrece compensación por participar en este estudio.",
      en: "No compensation is offered for taking part in this study."
    },
    aprobacionEtica: ""                  /* p. ej. número de aprobación del comité; vacío = no se muestra */
  },

  /* 3) Videos que ve cada participante en cada parte. */
  videosPorParte: 5,

  /* 4) Carpeta de los videos. */
  carpetaVideos: "videos/",

  /* 5) Grupos de videos GENERADOS. La mitad de los participantes ve A en la Parte 1 y B en la Parte 3;
        la otra mitad, al revés (contrabalanceo automático con DataPipe, o enlaces ?orden=AB / ?orden=BA). */
  videosGrupoA: ["ia_a1.mp4", "ia_a2.mp4", "ia_a3.mp4", "ia_a4.mp4", "ia_a5.mp4"],
  videosGrupoB: ["ia_b1.mp4", "ia_b2.mp4", "ia_b3.mp4", "ia_b4.mp4", "ia_b5.mp4"],

  /* 6) Videos REALES (Parte 2, calibración: se presentan como reales y no tienen preguntas). */
  videosReales: ["real_01.mp4", "real_02.mp4", "real_03.mp4", "real_04.mp4", "real_05.mp4"],

  /* 7) Idioma inicial ("es" o "en"). Los participantes pueden cambiarlo con el botón. */
  idiomaInicial: "es",

  /* 8) Botón «Saltar»: false para participantes reales (para probar use ?skip=1). */
  mostrarSaltar: false
};
