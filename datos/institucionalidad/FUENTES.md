# Institucionalidad: fuentes

Consulta: 25/10/2026; corte semanal del 30/10/2026. Archivos: `designaciones.json`, `incumplimientos.json`, `corrupcion.json` y `transparencia.json`. No había archivos previos en esta carpeta.

## Reutilización
- **Datos de `datos/justicia/estado.json`:** vacantes (298, 29,7 %), Corte (3 de 5), Procurador interino (Casal) y pliegos de 2026 (218 enviados, 129 aprobados, 2 rechazados). No se recalcularon; `designaciones.json` los referencia.
- **Datos de `datos/congreso/ejecutivo.json`:** fechas de veto e insistencia de las leyes 27.793, 27.795 y 27.796, y el rechazo del DNU 656/2024.
- **Datos de `datos/afinidades`:** el acta 2691, sobre el nuevo acuerdo de Carlos Mahiques.

## Fuentes oficiales consultadas
Argentina.gob.ar/normativa (Infoleg), leído desde la terminal:
- Ley 27.795 ([norma-419006](https://www.argentina.gob.ar/normativa/nacional/norma-419006)) y Decreto 759/2025 ([norma-419007](https://www.argentina.gob.ar/normativa/nacional/norma-419007)): "Promúlgase … sin perjuicio de lo dispuesto por el artículo 5° de la Ley N° 24.629".
- Ley 27.796 ([ley-27796-419008](https://www.argentina.gob.ar/normativa/nacional/ley-27796-419008)) y Decreto 760/2025 ([norma-419009](https://www.argentina.gob.ar/normativa/nacional/norma-419009)), con los considerandos de costo fiscal ($196.270 millones) y déficit de Salud ($102.400 millones).
- Resolución 542/2026 de Salud ([norma-425270](https://www.argentina.gob.ar/normativa/nacional/norma-425270)), sobre residencias.
- El Boletín Oficial (boletinoficial.gob.ar) no se pudo abrir: robots.txt. El Decreto 681/2025 se tomó de Palabras del Derecho (22/09/2025).

## Hallazgos principales
- **$LIBRA:** el 23/10/2026 el juez Martínez de Giorgi sobreseyó a Javier y Karina Milei y a otros nueve investigados, a pedido del fiscal Taiano y sin indagatorias. Fuentes: [Ámbito](https://www.ambito.com/politica/el-celular-mauricio-novelli-un-supuesto-acuerdo-y-los-millones-cripto-las-pruebas-que-no-alcanzaron-la-causa-libra-n6337466) y [El Heraldo](https://www.elheraldo.com.ar/noticias/judiciales/la-justicia-sobreseyo-al-presidente-javier-milei-y-a-su-hermana-karina-en-la-causa-libra). Antes se había apartado a las querellas (03/07/2026), decisión que la Cámara confirmó el 04/09/2026 ([Infobae](https://www.infobae.com/judiciales/2026/09/04/confirmaron-la-decision-de-apartar-a-las-querellas-en-la-causa-libra/)).
- **ANDIS:** 19 procesados el 09/02/2026, confirmados por la Cámara Federal el 22/09/2026.
- **Adorni:** el expediente está en etapa de justificación patrimonial (juez Lijo, fiscal Pollicita), sin indagatoria. Presentó su descargo el 21/09/2026 y el fiscal pidió nuevas medidas el 28/09/2026.
- **Espert:** citado a indagatoria el 23/06/2026 (juez Mirabelli, San Isidro).
- **Ley 27.795:** el 06/10/2026 el juzgado declaró inconstitucional el Decreto 759/2025 y ordenó cumplir la ley de inmediato. La Corte ya había dejado firme la cautelar el 25/06/2026.
- **Informes del jefe de Gabinete:** 7 presentados desde dic. 2023 (Posse 1, Francos 5, Adorni 1, Santilli 0). Ningún jefe de Gabinete fue al Senado desde el 26/06/2025.

## Criterios
- **Etapa judicial:** se toma la etapa más alta alcanzada y se aclara en `etapa_nota`. En $LIBRA, "imputación" significa que el fiscal impulsó la acción nombrando al Presidente; no hubo indagatorias. En el caso Adorni se deja "denuncia", porque las fuentes no informan una imputación formal ni una indagatoria.
- **Respuesta oficial:** cita breve o paráfrasis marcada como tal.
- **Responsabilidad de la AGN y la Defensoría del Pueblo:** la AGN la designó Diputados y la Defensoría depende del Congreso. Se marcan como responsabilidad del Congreso, no del Ejecutivo.

## Discrepancias
- **ANDIS:** Buenos Aires Times dice que la Cámara "ordenó el juicio"; Perfil habla de confirmación de procesamientos. Se usa "procesamiento".
- **Juzgados:** el de ANDIS figura como Juzgado Federal N° 11 en las fuentes, con Casanello y luego Lijo como subrogante. Para $LIBRA no se confirmó el número del juzgado de Martínez de Giorgi.
- **Renuncia de García-Mansilla:** la carta fue del 14/04/2025 según Diario Judicial; el Decreto 276/2025 fija la vigencia desde el 07/04/2025.

## Faltantes
- **AAIP:** la tasa de pedidos denegados y la serie posterior a abril de 2025 no se pudieron calcular, porque el proxy rechazó `descarga.aaip.gob.ar`. Tampoco se verificó quién dirige hoy la AAIP.
- **Decretos y estadísticas:** no hay conteo publicado de decretos secretos o reservados, ni relevamiento de estadísticas discontinuadas.
- **Ley 27.793:** no se sabe si el fallo de Campana quedó firme ni cómo están los aranceles en 2026.
- **Ley 27.796:** no se encontró resolución del amparo del Garrahan, ni si la emergencia de un año se considera vencida.
- **Sentencia del 06/10/2026 (Ley 27.795):** no se sabe si el Estado la apeló.
- **Amparo del PRO sobre la AGN:** no se encontró resolución.
- **Espert:** falta la fecha de la indagatoria y si declaró.
- **Sobreseimiento de $LIBRA:** pendiente de las quejas ante Casación.

## Corte del 30/10/2026
- **$LIBRA:** el sobreseimiento del 23/10 no está firme. Lo apelaron las querellas apartadas (27/10; El Destape, Revista Quórum) y la PIA pidió reabrir la causa y apeló en subsidio ante la Sala I de la Cámara Federal (Infobae, 30/10). Según Infobae, el fiscal Taiano no apeló. Misiones Online tituló que «la Fiscalía Anticorrupción apeló», pero la nota no abrió: se toma la versión de Infobae.
- **ANDIS:** el 29/10 trascendió un informe de Gendarmería sobre los audios de Spagnuolo. Infobae y MDZ titulan que «no son auténticos»; Página/12, Rosario3 y La Capital, que «no pudo determinar» su autenticidad, y según La Capital todavía no hay informe firmado en el expediente. Se carga la versión prudente. La etapa (procesamiento confirmado) no cambia.
- **Espert:** pasa de imputación a **procesamiento**: el 22/10/2026 Mirabelli lo procesó por presunto lavado, con prohibición de salir del país y embargo de $1.000 millones (MDZ, Canal 26, Tiempo de San Juan). Apeló el 27/10 ante la Cámara Federal de San Martín. En la indagatoria del 07/07/2026 no respondió preguntas y presentó un escrito. Este dato era anterior al corte del 25/10 y se había pasado por alto.
- **Ley 27.795:** el Estado apeló la sentencia del 06/10; el juez concedió el recurso con efecto suspensivo y mantuvo la cautelar (iProfesional, 09/10/2026). Se cierra ese faltante.
- **Informes del jefe de Gabinete:** Santilli acordó presentar su primer informe en el Senado el 25/11/2026 (Infobae, 29/10). No cambia el conteo hasta que ocurra.
- **Sin cambios:** designaciones (el Senado solo dio ingreso a nuevas postulaciones judiciales el 29/10, sin votación).

## Corte del 06/11/2026
Búsqueda del 30/10 al 06/11/2026.
- **$LIBRA (etapa: imputación; estado: sobreseimiento no firme):** el 04/11 la Sala II de Casación (Slokar y Ledesma; Yacobucci en disidencia) hizo lugar a la queja de los damnificados apartados y concedió el recurso de casación contra su apartamiento ([El Destape](https://www.eldestapeweb.com/politica/reves-milei-libra-camara-casacion-acepto-queja-victimas-allana-camino-reincorporarlas-querellantes-2026114144934), [LPO](https://www.lapoliticaonline.com/judiciales/reves-para-milei-casa/)). LPO dice que «readmitió a dos damnificados»; El Destape, que el fondo sigue pendiente: se usa la versión de El Destape. El pedido de reapertura de la PIA lo resuelve Daniel Rafecas, que subroga el Juzgado N° 8 durante la licencia de Martínez de Giorgi ([La Nación](https://www.lanacion.com.ar/politica/milei-impulsa-el-ascenso-del-juez-rafecas-y-se-podria-abrir-una-nueva-vacante-en-comodoro-py-nid03112026/), [La Capital MdP](https://www.lacapitalmdp.com/libra-una-fiscalia-especializada-apelo-el-sobreseimiento-de-milei-y-busca-reabrir-la-causa/)).
- **ANDIS (etapa: procesamiento; en trámite):** al 04/11 el peritaje de Gendarmería todavía no estaba en el expediente ([Examedia/NA](https://examedia.com.ar/portada/post/88179238)). Desde el 03/11 Lijo toma 39 indagatorias, sobre todo a directivos de Suizo Argentina. Los fiscales pidieron el 16/10 indagar a Spagnuolo por ese tramo y el juez aún no lo ordenó ([El Destape](https://eldestapeweb.com/politica/andis-comenzo-nueva-tanda-39-indagatorias-hechos-corrupcion-discapacidad-numero-2-kovalivker-202611320414)).
- **Adorni (etapa: denuncia; en trámite):** el 06/11 Pollicita dictaminó que no hay elementos para sostener el enriquecimiento ilícito durante la función y pidió pasar la causa al fuero Penal Económico por posible evasión. No es un archivo ni un sobreseimiento: decide Lijo ([elDiarioAR](https://www.eldiarioar.com/politica/fiscal-pollicita-no-encontro-elementos-suficientes-acusar-enriquecimiento-ilicito-manuel-adorni_1_13644790.html), [El Esquiú](https://elesquiu.com/politica/2026/11/6/la-causa-contra-adorni-podria-cambiar-de-fuero-tras-el-dictamen-del-fiscal-pollicita-602464.html), [La Capital](https://www.lacapital.com.ar/politica/segun-el-fiscal-pollicita-no-hay-elementos-suficientes-sostener-que-adorni-se-enriquecio-ilicitamente-n10290858.html)).
- **Espert (etapa: procesamiento; en trámite):** sin novedades en el período.
- **Causa agregada: Reidel / Nucleoeléctrica (etapa: imputación, 08/05/2026; en trámite).** Faltaba en el archivo ([La Nación](https://www.lanacion.com.ar/politica/imputaron-a-demian-reidel-por-los-gastos-con-la-tarjeta-corporativa-de-nucleoelectrica-nid08052026/), [Infobae](https://www.infobae.com/judiciales/2026/05/08/demian-reidel-rechazo-las-acusaciones-en-un-descargo-espontaneo-ante-la-justicia/)).
- **Designaciones:** el 03/11 se envió al Senado el pliego de Rafecas para la Cámara Nacional de Casación en lo Criminal y Correccional ([iProfesional](https://www.iprofesional.com/legales/468250-ascenso-daniel-rafecas-disputa-comodoro-py-tablero-judicial)), dentro de una tanda de 27 a 30 pliegos. Acuerdos fijó audiencias para 64 postulantes el 17, 18 y 27/11 ([Parlamentario](https://www.parlamentario.com/2026/11/06/antes-que-culminen-las-ordinarias-acuerdos-analizara-los-pliegos-de-mas-de-60-candidatos/)). Corte Suprema y Procurador: sin pliegos; La Nación (06/11) recoge versiones de que Mahiques aspira a la Procuración, sin confirmación oficial.
- **Incumplimientos:** el 05/11 el Senado dictaminó la ley de discapacidad que reemplaza la emergencia de la Ley 27.793 (vence el 31/12) y va al recinto el 19/11 ([El Argentino Diario](https://elargentinodiario.com.ar/politica/05/11/2026/ley-discapacidad-senado-dictamen-19-noviembre/)). Se cierra el faltante de la Ley 27.796: la emergencia venció el 21/10/2026 y la prórroga no logró quórum en Diputados (Gestión Sindical, Examedia, Parlamentario). Santilli no concurrió al Congreso en el período, así que el conteo del art. 101 no cambia.
- **Transparencia:** se cargó la presentación de FOPEA ante el Relator de la ONU (26/10).

### Pendientes
- **Fuentes bloqueadas:** `monitoreo.fopea.org/comunicados/` no respondió al pedido de permiso. elintransigente.com y conclusion.com.ar fallaron al abrir.
- **Sin resolver:** Casación sobre las querellas de $LIBRA y el juzgado sobre la PIA; informe firmado de Gendarmería (ANDIS); Cámara de San Martín (Espert); decisión de Lijo sobre la competencia (Adorni); actividad de la causa Reidel posterior a mayo.
- **Causas sin cargar:** créditos del Banco Nación a funcionarios, porque no se verificó su estado actual.
- **Transparencia:** AAIP, ya que el sitio oficial sigue mostrando a Beatriz de Anchorena y no hay confirmación reciente; tasa de denegaciones (descarga.aaip.gob.ar); publicación de las declaraciones juradas 2025.
- **Leyes:** amparo del Garrahan; apelación de la Ley 27.795 ante la Cámara.

## Corte del 13/11/2026
Búsqueda del 07/11 al 13/11/2026.
- **$LIBRA (etapa: imputación; estado: sobreseimiento no firme):** el 12/11 se conoció que Taiano dictaminó contra el pedido de la PIA de reabrir la causa y de asumir la investigación. Mantiene su pedido de sobreseimiento ([iProfesional](https://www.iprofesional.com/legales/468937-taiano-rechazo-reabrir-la-causa-libra-y-cuestiono-el-pedido-de-la-pia), [Examedia/NA](https://examedia.com.ar/portada/post/88225537)). Había sido Rafecas, como subrogante, quien le corrió vista ([Cholila Online](https://cholilaonline.ar/2026/11/escandalo-libra-definiran-si-reabren-la-causa-contra-los-milei.html)). Decide ahora Martínez de Giorgi; la PIA apeló en subsidio ante la Cámara Federal. Según Examedia, Casación podría hacer la audiencia sobre las querellas antes de fin de año y resolver en 2027. Tiempo Argentino (07/11) menciona que la Sala I rechazó un pedido de las querellas de volver a la causa, pero no da la fecha: no se carga.
- **ANDIS (etapa: procesamiento; en trámite):** el 12/11 se conoció la pericia final de Gendarmería. Concluye que «no fue posible establecer» si las voces son de Spagnuolo y detecta rasgos «compatibles con un proceso de regrabación» y «posibles operaciones de edición». No concluye que los audios sean falsos. La firmaron tres peritos oficiales y nueve de parte; cinco de la fiscalía y la Datip lo hicieron en disidencia ([La Nación vía Examedia](https://examedia.com.ar/portada/post/88228973)). Hay una sola fuente con este detalle. Diario Panorama (29/10) ya había anticipado conclusiones similares. Continúan las indagatorias del tramo Suizo Argentina.
- **Adorni (etapa: denuncia; en trámite):** Lijo no resolvió la incompetencia. MDZ y [Perfil](https://noticias.perfil.com/noticias/politica/caso-adorni-el-juez-lijo-toma-distancia-del-fiscal-y-analiza-pedir-mas-pruebas.phtml) informan, con fuentes cercanas al juez, que evalúa pedir más pruebas. Se carga como trascendido. La nota de MDZ no abrió (error del sitio).
- **Espert y Reidel:** sin novedades en el período.
- **Excluida:** la causa por la salida de Flávio Bolsonaro (Capuchetti, fiscal Ochoa) investiga presunto encubrimiento, no corrupción, y no tiene imputados ([Radio Rafaela, 05/11](https://radiorafaela.com.ar/nacionales/la-fiscalia-investiga-si-el-gobierno-utilizo-fondos-publicos-en-la-fuga-de-flavio-bolsonaro)). No se carga en `corrupcion.json`.
- **Designaciones:**
  - Casal sigue interino ([Diario Judicial, 11/11](https://www.diariojudicial.com/news-104860-casal-abre-el-libro-de-pases)).
  - Corte: sin pliegos.
  - Acuerdos confirmó las audiencias del 17, 18 y 27/11 (Parlamentario 12/11, Infobae 10/11). La presidencia de la comisión sigue en disputa.
  - Última tanda de pliegos: Palabras del Derecho dice 27, con 28 entradas en su lista; Parlamentario, unos 30.
- **Antecedentes que faltaban:**
  - Decreto 467/2026 (16/06/2026), que modificó el 222/2003 y eliminó la etapa de observaciones ciudadanas ([Chequeado](https://chequeado.com/nota/el-gobierno-modifico-el-decreto-para-nombrar-jueces-de-la-corte-y-elimino-instancias-de-participacion-ciudadana), [Ámbito](https://www.ambito.com/politica/por-decreto-el-gobierno-javier-milei-oficializo-nuevos-requisitos-designar-jueces-la-corte-suprema-n6289071)).
  - Designación de Gabriela Zangaro en la OA (Decreto 194/2026; Palabras del Derecho y Canal 26, que habla de «resolución»).
  - Suspensión, el 28/04/2026, de la Bicameral del Defensor del Pueblo (Ámbito).
  - Sesión del Senado del 16/07/2026 con 29 a 36 pliegos (ver `datos/justicia/FUENTES.md`).
- **Incumplimientos:** sin cambios de estado. No hubo resolución de la Cámara sobre la Ley 27.795 ni sobre el amparo del Garrahan. La ley de discapacidad sigue prevista para el recinto el 19/11. Santilli no concurrió al Congreso, así que el conteo del art. 101 no cambia.
- **Transparencia:**
  - AAIP: Beatriz de Anchorena firma como titular la Res. AAIP 104/2026 ([Boletín Oficial, 21/05/2026](https://www.boletinoficial.gob.ar/detalleAviso/primera/342206/20260521)). Esta vez el Boletín Oficial sí abrió.
  - DDJJ 2025: presentadas a fines de agosto (iProfesional 31/08, Chequeado 01/09). Presti no la había presentado al 01/09.

### Pendientes
- **Sin resolver:**
  - $LIBRA: decisión de Martínez de Giorgi sobre la reapertura; fondo de Casación; apelación de Marchetto.
  - ANDIS: incorporación formal de la pericia, con segunda fuente.
  - Espert: Cámara de San Martín.
  - Adorni: decisión de Lijo.
  - Reidel: actividad posterior a mayo.
- **Causas sin cargar:** créditos del Banco Nación (hoy en el juzgado de Capuchetti) y Francisco Adorni (IOSFA y enriquecimiento ilícito), porque no se verificó su etapa actual.
- **Transparencia:** tasa de denegaciones de la AAIP (descarga.aaip.gob.ar sigue sin probarse); DDJJ de Presti; titular de la SIGEN.
- **Fuentes que fallaron:** conclusion.com.ar y mdzol.com dieron error al abrir. eldestapeweb.com entró en un bucle de redirección.

## Corte del 20/11/2026
Búsqueda del 14/11 al 20/11/2026.
- **$LIBRA (etapa: imputación; estado: sobreseimiento no firme):** el 16/11 se conoció que fueron recusados dos de los tres jueces de la Sala II de Casación que deben decidir sobre las querellas: Ledesma, por el investigado Novelli (INECIP), y Yacobucci, por el damnificado Marchetto (patrocinio de Grabois), porque su hijo fue designado en el Ministerio de Justicia por la Disposición 439/2026 (BO 29/09/2026) ([Perfil](https://perfil.com/politica/causa-libra-recusaron-a-dos-de-los-tres-jueces-de-casacion-que-deben-decidir-si-vuelve-a-abrirse-el-expediente-acecb7y6N6VS), [La Noticia Web](https://lanoticiaweb.com.ar/caso-libra-recusaron-a-un-juez-clave-porque-su-hijo-fue-designado-en-un-alto-cargo-del-ministerio-de-justicia)). Al 20/11 no se encontró la decisión de Martínez de Giorgi sobre la reapertura. Contexto Tucumán (12/11) dice que Taiano «no se opondría» a la PIA, a diferencia de iProfesional, Perfil y La Gaceta, que informan que se opuso: se mantiene la versión mayoritaria.
- **ANDIS (etapa: procesamiento; en trámite):** el 19/11 la defensa de Spagnuolo pidió su sobreseimiento, la exclusión de los audios y la nulidad de la resolución inicial del 21/08/2025 ([Tiempo Argentino](https://www.tiempoar.com.ar/ta_article/spagnuolo-pidio-ser-sobreseido-de-la-causa-andis-y-que-se-declare-la-nulidad-de-la-investigacion), [Diario Panorama](https://diariopanorama.com/noticia/573525/causa-andis-spagnuolo-pidio-sobreseimiento-tras-peritaje-no-pudo-confirmar-voz-audios)). Es un pedido de la defensa, no resuelto. Tiempo Argentino es la segunda fuente que confirma que la pericia de Gendarmería se incorporó al expediente. Del 17 al 19/11 hubo 13 indagatorias del tramo de droguerías, todas sin declaración; quedan unas 20 entre el 23 y el 26/11 ([El Destape](https://eldestapeweb.com/politica/andis-avanzan-indagatorias-caso-investiga-corrupcion-discapacidad-2026111821439)).
- **Causa agregada: Secretaría de Energía / Harbour Energy (etapa: denuncia; en trámite).** Denuncia de la PIA del 29/09/2026 contra Tettamanti, Rodríguez Chirillo y Veller por habilitar a una petrolera inhabilitada por operar en Malvinas; Lijo ordenó medidas de prueba a pedido de Stornelli. La PIA aclara que no hay pruebas de pagos indebidos ([La Nación, 17/11](https://www.lanacion.com.ar/politica/un-fiscal-anticorrupcion-denuncio-a-la-secretaria-de-energia-la-acuso-de-favorecer-a-una-empresa-nid17112026/), [Perfil, 18/11](https://perfil.com/actualidad/denunciaron-a-maria-tettamanti-y-eduardo-rodriguez-chirillo-por-habilitar-a-una-petrolera-inhabilitada-por-operar-en-malvinas-azZup3y1u9t8)).
- **Adorni, Espert y Reidel:** sin novedades en el período.
- **Excluida:** la causa por la mansión de Pilar (Toviggino, AFA), que la Corte devolvió a Rafecas (Examedia, 20/11), no involucra a funcionarios del gobierno.
- **Designaciones:**
  - 18/11: Acuerdos (presidida por Abad) escuchó a una treintena de candidatos judiciales ([Parlamentario](https://www.parlamentario.com/2026/11/18/una-treintena-de-candidatos-al-poder-judicial-expusieron-en-el-senado/)). No se encontró cobertura de la audiencia del 17/11.
  - 19/11: tomó estado parlamentario la tanda con el pliego de Rafecas (29 postulaciones en la lista de [Parlamentario](https://www.parlamentario.com/2026/11/19/tomo-estado-parlamentario-el-pliego-de-daniel-rafecas-propuesto-para-integrar-la-camara-nacional-de-casacion/); 27 según [Examedia](https://examedia.com.ar/portada/post/88276958)). No se aprobaron pliegos judiciales en esa sesión.
  - Corte, Procurador (Casal interino), AGN, Defensoría, ENRGE: sin novedades.
- **Incumplimientos:**
  - Ley 27.793: el 19/11 el Senado sancionó por unanimidad (71 votos) la nueva ley de discapacidad que reemplaza la emergencia por un régimen permanente, con cronograma de pago a prestadores ([Ámbito](https://www.ambito.com/politica/sesion-senado-aprobar-discapacidad-patentes-y-la-ley-tierras-n6346844), [Minuto Uno](https://www.minutouno.com/politica/por-amplia-mayoria-el-senado-aprobo-la-nueva-ley-discapacidad-n6347277), [Chequeado](https://chequeado.com/el-explicador/nueva-ley-de-discapacidad-que-propone-el-proyecto-que-debate-el-senado-y-cual-es-la-situacion-del-sector/), que da 71-0-0 y 237-9-4 en Diputados). El estado del ítem no cambia hasta la promulgación.
  - Ley 27.795: antecedentes que faltaban. El 14/10 Cormick multó a Santilli con $100.000 diarios; el 15/10 la Sala III suspendió las multas y el 20/10 habilitó la apelación del Estado contra la ejecución de la cautelar ([iProfesional](https://www.iprofesional.com/legales/466705-multas-gobierno-universidades-suspendida-respiro-inesperado), [A24](https://www.a24.com/politica/ley-financiamiento-universitario-la-justicia-acepto-una-nueva-apelacion-del-gobierno-n1608235), [El Litoral](https://www.ellitoral.com/politica/financiamiento-universitario-medida-cautelar-universidades-publicas-leydefinanciamientouniversitario-medidacautelar-martincormick-salariosdocentes-ministeriodecapitalhumano-becasestudiantiles_0_lEHKaDNIpq.html)). Sin novedades judiciales en el período.
  - Art. 101: informe de Santilli en el Senado confirmado para el 25/11, con 1.659 preguntas ([Perfil](https://www.perfil.com/politica/diego-santilli-llega-al-congreso-para-responder-1659-preguntas-sobre-la-gestion-de-javier-milei-aLVv39y4gnx4), [Parlamentario](https://www.parlamentario.com/2026/11/20/santilli-dara-su-primer-informe-de-gestion-en-el-senado/)). El conteo no cambia.
- **Transparencia:** se cargó la denuncia de FOPEA (09/11, antecedente que faltaba) por los periodistas acreditados que no pudieron entrar a la zona de prensa de la misa papal; la responsabilidad no está establecida ([Inforama](https://inforama.com.ar/actualidad/2026/11/09/fopea-alerto-por-las-dificultades-para-acreditar-a-periodistas-en-la-visita-del-papa-leon-xiv/), [Agencia Nova](https://www.agencianova.com/politica/2026/11/09/175026/la-libertad-no-avanza-denuncian-que-el-gobierno-dejo-a-cientos-de-periodistas-acreditados-afuera-de-la-misa-papal/)). Se cargó también la confirmación del informe de Santilli. AAIP: sin novedades.

### Pendientes
- **Sin resolver:**
  - $LIBRA: reapertura (Martínez de Giorgi), recusaciones y fondo en Casación.
  - ANDIS: pedido de sobreseimiento y nulidad de Spagnuolo; indagatorias del 23 al 26/11.
  - Espert: Cámara de San Martín.
  - Adorni: incompetencia (Lijo).
  - Reidel: actividad posterior a mayo.
  - Harbour/Energía: imputación formal y respuesta oficial.
- **Leyes:** promulgación de la nueva ley de discapacidad; Cámara (Sala III) sobre la Ley 27.795; amparo del Garrahan; informe de Santilli del 25/11.
- **Causas sin cargar:** créditos del Banco Nación y Francisco Adorni, porque no se verificó su etapa actual.
- **Transparencia:** tasa de denegaciones de la AAIP; DDJJ de Presti; titular de la SIGEN; responsable del recorte de acreditaciones en la visita papal.
- **Fuentes que fallaron:** conclusion.com.ar (error del sitio, pedido de informes de Paulón) y eldestapeweb.com (bucle de redirección en la nota de FOPEA).

## Corte del 27/11/2026
Búsqueda del 21/11 al 27/11/2026, incompleta: se agotó el cupo de búsquedas web del turno.
- **$LIBRA (imputación; sobreseimiento no firme):** el 24/11 Ledesma y Yacobucci rechazaron apartarse ([Ámbito](https://www.ambito.com/politica/casacion-confirmo-los-jueces-la-causa-libra-y-rechazo-los-cuestionamientos-n6348962), [El Argentino Diario](https://elargentinodiario.com.ar/politica/24/11/2026/libra-yacobucci-y-ledesma-rechazaron-las-recusaciones-y-siguen-en-la-causa/)); la decisión final la toma un tribunal ampliado ([Voces Críticas, 25/11](https://vocescriticas.com/noticias/2026/11/25/227895-caso-libra-los-jueces-recusados-se-aferran-al-expediente)), integrado según Examedia (26/11) con Petrone y Hornos junto a Slokar (una sola fuente). Sin resolución sobre la reapertura.
- **ANDIS (procesamiento; en trámite):** indagatoria de Atchabahian el 24/11 (Perfil, una sola fuente). El pedido de sobreseimiento y nulidad de Spagnuolo sigue sin resolver.
- **Harbour/Energía (denuncia):** El Esquiú (21/11) ubica la causa en el Juzgado Federal 11 con Pollicita; las notas anteriores hablaban de Lijo y Stornelli. Discrepancia anotada en `faltantes`.
- **Espert, Adorni, Reidel, Banco Nación y Francisco Adorni:** sin novedades halladas.
- **Designaciones:** pliegos aprobados el 26/11 por 67-0-0, sin total oficial (Parlamentario, Quórum). Corte, Procurador, AGN, SIGEN, Defensoría y ENRGE: sin novedades halladas.
- **Incumplimientos:** art. 101: Santilli presentó su primer informe en el Senado el 25/11 (Elonce, Diario Río Negro, Diario Huarpe, Todo Jujuy); el conteo pasa a 8 informes en 27 meses de sesiones ordinarias (19 no presentados, cálculo propio). Ley 27.795: el fiscal de Cámara Rodrigo Cuesta dictaminó el 24/11 que el Decreto 759/2025 es inconstitucional (solo La Nación). Nueva ley de discapacidad: sin promulgación al 27/11.
- **Transparencia:** se cargó el informe de Santilli. AAIP: sin noticias entre el 21 y el 27/11 (su página de noticias, último aviso del 16/11).

### Pendientes
- $LIBRA: decisión del tribunal ampliado, querella y reapertura. ANDIS: resto de las indagatorias y decisión de Lijo. Espert: Cámara de San Martín. Adorni: incompetencia.
- Promulgación de la ley de discapacidad; Sala III sobre la Ley 27.795.
- Reidel, Banco Nación, Francisco Adorni, organismos de control, declaraciones juradas y prensa acreditada: no se pudieron buscar a fondo.

## Corte del 04/12/2026
Búsqueda del 28/11 al 04/12/2026.
- **$LIBRA (imputación; sobreseimiento no firme):** el 27/11 se sortearon Petrone y Hornos para integrar con Slokar el tribunal que resolverá las recusaciones de Ledesma y Yacobucci ([Perfil, 27/11](https://perfil.com/politica/causa-libra-designan-a-los-jueces-que-deben-definir-la-recusacion-contra-ledesma-y-yacobucci-aqqR14R3F73x)); pasa a tener dos fuentes. Sin decisión al 04/12.
- **ANDIS, Espert, Adorni, Reidel, Banco Nación y Francisco Adorni:** sin novedades halladas en la semana.
- **Harbour/Energía (denuncia):** La Política Online (01/10) ubica la causa (CFP 4810/2026) en el Federal 11 subrogado por Lijo, con Pollicita; Perfil (18/11) nombra a Stornelli. Discrepancia anotada en el caso y en `faltantes`.
- **Denuncias sin avance:** se agregó la ampliación de la denuncia por el oro del BCRA (senadores Di Tullio, López y Soria, 01/12, con un informe de la AGN del 26/11; Parlamentario). Es solo una denuncia.
- **Incumplimientos:** la ley de discapacidad no estaba promulgada al 30/11 (Base Infoleg act. 02/12, sin leyes publicadas en noviembre). Ley 27.795: la Cámara no resolvió; el gobierno espera el fallo antes de fin de año (Perfil, 27/11).
- **Designaciones:** pliegos del 26/11 sin total oficial (Palabras del Derecho habla de 43 en el texto y su desglose suma 71). Corte, Procurador, AGN, SIGEN, Defensoría y ENRGE: sin novedades.
- **Transparencia:** sin novedades halladas sobre la AAIP, declaraciones juradas ni prensa acreditada.

### Pendientes
- $LIBRA: decisión sobre las recusaciones y la reapertura. ANDIS: decisión de Lijo sobre el pedido de Spagnuolo. Espert: Cámara de San Martín. Adorni: incompetencia.
- Promulgación de la ley de discapacidad; fallo de la Sala III sobre la Ley 27.795.

## Corte del 11/12/2026
Búsqueda del 05 al 11/12/2026 (más lo que faltaba del 02 al 04/12).
- **$LIBRA (imputación; sobreseimiento no firme):** el 03/12 el tribunal ampliado de la Sala II de Casación apartó a Ledesma por mayoría (Hornos y Petrone; Slokar en disidencia) y rechazó por unanimidad la recusación de Yacobucci ([Perfil, 03/12](https://www.perfil.com/politica/causa-libra-casacion-desplazo-a-la-jueza-angela-ledesma-al6Di2A0XrXx); [iProUP, 04/12](https://www.iproup.com/economia-digital/73698-caso-libra-casacion-aparto-jueza-ledesma-novelli-inversores-diciembre-2026)). La queja de los damnificados se resolvería en 2027 según iProUP.
- **Adorni:** Lijo autorizó a la PIA a consultar el expediente (BAE Negocios, 02/12); sin resolución sobre la incompetencia.
- **ANDIS, Espert, Reidel, Banco Nación, Francisco Adorni, Harbour/Energía y oro del BCRA:** sin novedades halladas.
- **Designaciones:** audiencia de la Comisión de Acuerdos el 18/12 para 25 candidatos (Parlamentario, 03/12). Corte, Procurador, AGN, SIGEN y Defensoría: sin novedades.
- **Incumplimientos:** no se halló el fallo de la Sala III sobre la Ley 27.795 ni la promulgación de la ley de discapacidad.
- **Transparencia:** sin novedades halladas.

### Pendientes
- $LIBRA: decisión sobre la reapertura. ANDIS: decisión de Lijo sobre el pedido de Spagnuolo. Espert: Cámara de San Martín. Adorni: incompetencia.
- Promulgación de la ley de discapacidad; fallo de la Sala III sobre la Ley 27.795.

## Corte del 18/12/2026
Búsqueda del 12 al 18/12/2026.
- **$LIBRA (imputación; sobreseimiento no firme):** el 11/12 la Sala II de Casación (Yacobucci y Hornos; Slokar en disidencia) declaró inadmisibles los recursos de los damnificados que buscaban ser querellantes ([Palabras del Derecho, 12/12](https://www.palabrasdelderecho.com.ar/articulo/7161/Casacion-declaro-inadmisibles-los-planteos-de-las-victimas-que-pretendian-ser-querellantes-en-la-causa-$LIBRA); [Tiempo Argentino, 11/12](https://tiempoar.com.ar/ta_article/casacion-confirmo-apartamiento-de-los-querellantes-y-dejo-la-causa-libra-al-borde-del-cierre)). Los damnificados evalúan ir a la Corte.
- **ANDIS (procesamiento):** Lijo rechazó nulidades y el sobreseimiento de Spagnuolo (11/12); Casación rechazó las quejas de Spagnuolo y otros 9 (16/12); la defensa apeló a la Cámara (18/12). Una sola fuente ([Infobae, 18/12](https://www.infobae.com/judiciales/2026/12/18/causa-andis-spagnuolo-apelo-el-fallo-de-lijo-y-busca-invalidar-las-pruebas-que-sustentaron-su-procesamiento/)).
- **Denuncias nuevas o cerradas (en `denuncias_sin_avance_relevado`):** PAMI Santa Cruz (denuncias de Pagano y de Rechanik, unificadas por Martínez de Giorgi el 18/12; etapa denuncia, sin imputaciones; Infobae); denuncia de Garín por las políticas de discapacidad, archivo firme (Sala IV de Casación, 11/12; Infobae).
- **Adorni, Espert, Reidel, Banco Nación, Francisco Adorni, Harbour y oro del BCRA:** sin novedades halladas.
- **Incumplimientos:** la nueva ley de discapacidad quedó promulgada de hecho el 15/12 como Ley 27.829 (Microjuris, 16/12; una sola fuente). No se halló el fallo de la Sala III sobre la Ley 27.795.
- **Designaciones y transparencia:** sin novedades halladas (solo `meta.actualizado`).

### Pendientes
- $LIBRA: reapertura pedida por la PIA y eventual recurso ante la Corte. ANDIS: Cámara Federal; segunda fuente. Espert: Cámara de San Martín. Adorni: incompetencia.
- Ley 27.829 en el Boletín Oficial; fallo de la Sala III sobre la Ley 27.795.
