# Fuentes y faltantes · datos/opinion

Actualizado: 2026-11-20. Cubre `encuestas.json`. Cada encuesta lleva al lado su `fuente_url`, su `fuente_fecha` y, cuando hay, `fuentes_cruce`.

## Criterio
- Encuestas nacionales con campo entre el 01/11/2025 y el 25/10/2026, de consultoras que publican ficha técnica (n, campo, método o margen).
- **Promedio mensual** (`promedio_mensual`): promedio simple, sin ponderar, de aprobación y desaprobación. Entran las encuestas con `tipo_medicion = "gestion"`, fecha de fin de campo conocida y `en_promedio = true`. Cada encuesta cuenta en el mes en que terminó el campo, no en el del rótulo del informe (`mes_etiqueta_informe`). Se redondea a 1 decimal.
- Quedan afuera del promedio, aunque figuran en el archivo: las mediciones de imagen del presidente (Opina Argentina, Giacobbe, Zentrix dic-2025) y las olas sin fecha de campo.

## Encuestadoras y fuentes usadas
- **D'Alessio IROL–Berensztein:** PDF propios en dalessio.com.ar/xpublico (informes mensuales de Humor Social y Político).
- **AtlasIntel (Latam Pulse / Bloomberg):** atlasintel.org (ficha), Bloomberg Línea, LPO, El Economista y Perfil.
- **UdeSA, ESPOP-LOOP:** Mercado, iProfesional, Conclusión e Infobae (oct-2026).
- **Management & Fit:** El Cronista, LPO, Letra P, Crónica, Noticias y Conclusión.
- **Zentrix (Monitor de Opinión Pública):** PDF de dic-2025 (vía InfoPlatense), iProfesional, La Voz de Rosario, Punto Capital, Grupo La Provincia, APF Digital, Infocielo y Diario de Cuyo.
- **Zuban Córdoba:** El Ancasti, El Economista, Portal Tortuga, Alto Que Radio, Perfil, Ámbito y Los Primeros. El portfolio de zubancordoba.com abre, pero sus PDF quedaron bloqueados para esta herramienta.
- **Otras:** Analogías (iProfesional), Equipo Mide (Noticias), Pulso Research (Perfil, Ámbito), Opina Argentina (BAE, Tiempo de San Juan) y Giacobbe (Noticias).
- **Índice de Confianza en el Gobierno (UTDT):** serie mensual en `indice_confianza_gobierno_utdt`. No es aprobación.
- **Confianza en instituciones:** QSocial (Ámbito, La Capital MdP, El Litoral, Infobae). ESPOP mide satisfacción con los poderes del Estado, no confianza (campo `satisfaccion_poderes`).

## Cambios de esta revisión (25/10/2026)
- **Julio 2026 pasa a 3 encuestadoras.** Se encontró la ficha de Management & Fit: campo del 20 al 31/07, 2.600 casos (2.200 ponderados), modo mixto, ±2,1 (El Cronista, 10/08/2026), y entra en el promedio. La ficha de Zentrix también quedó completa: 21 al 30/07, 1.468 casos, online, ±2,1.
- **Nuevas:** Zentrix sep-2026 (22 al 30/09, n=1.438, 35,2/56,8, entra en el promedio), Zentrix dic-2025 (solo imagen, con ficha), Zentrix ago-2026, Pulso Research mar-2026 y Zuban mar-2026. Las tres últimas no tienen fecha de campo y quedan fuera del promedio.
- **Fichas completadas:** ESPOP oct-2026 (n=1.000, ±3,15, problemas, satisfacción con los poderes, imagen de Bullrich), Zuban sep-2026 (imagen negativa de 7 dirigentes) y Zuban jul-2026 (n=2.000).
- **Verificadas contra la fuente:** dalessio-2025-12 y atlas-2025-11 coinciden. Los promedios de los meses que no cambiaron dieron igual al recalcularlos.

## Discrepancias registradas
- **Zentrix sep-2026, problemas:** El Destape da 54,3 / 48,4 / 39,6; Grupo La Provincia y APF Digital coinciden en 50,1 / 49,8 / 40,9. Se usan estos últimos.
- **Zuban jul-2026, aprobación:** 33,4 según Perfil y Ámbito; 34 según Los Primeros.
- **ESPOP mar-2026, aprobación:** 39 según Mercado; 38 según iProfesional.
- **M&F may-2026, aprobación:** Safras da 37,8/58,4; LPO y Conclusión, 37,9/58,1.
- El resto de las discrepancias está en el campo `notas` de cada encuesta.

## Faltantes
- **Diciembre 2025 y enero 2026:** una sola encuestadora con ficha y aprobación de gestión (D'Alessio). AtlasIntel dic-2025 tiene ficha (10 al 15/12, n=5.139), pero las cifras están en un PDF que no se pudo leer. Zentrix dic-2025 mide solo imagen. Zentrix ene-2026 y M&F ene-2026 no aparecen con ficha en la prensa.
- **Octubre 2026:** 3 encuestas (AtlasIntel, ESPOP y D'Alessio). Faltan las olas de M&F, Zuban y Zentrix de octubre, que todavía no se publicaron o no se encontraron.
- **Sin aparición con ficha en el período:** Poliarquía (solo como campo del índice UTDT), Taquion, CB Consultora, Synopsis, Isonomía y Opina Argentina (esta mide imagen, no gestión).
- **Confianza en instituciones:** solo QSocial (may-2026), y le faltan Justicia y Medios. No se encontraron cifras de la Argentina por institución en el Latinobarómetro 2026.
- **Índice UTDT de octubre 2026:** no publicado al 25/10.

## Cambios del corte del 30/10/2026
- **Octubre 2026 pasa a 5 encuestadoras:** promedio 36,2 % de aprobación y 59,6 % de desaprobación (AtlasIntel, D'Alessio, ESPOP, Zuban Córdoba y Synopsis). Antes: 37,8 / 59,1 con tres.
- **Zuban Córdoba oct-2026:** campo 16 al 19/10, 1.600 casos online, ±2,45; aprobación 34,1 y desaprobación 65,2. Coinciden Parlamentario, InfoPlatense y El Intransigente (26/10/2026).
- **Synopsis oct-2026 (nueva encuestadora con ficha):** campo 12 al 17/10, 1.259 casos, ±2,8; evaluación positiva 33,6, regular 10,7 y negativa 55,6. Grupo La Provincia (ficha), DataClave (30/10) y El Censor del Oeste (29/10). Método no informado. Discrepancia: «muy mala» 42 (Grupo La Provincia) o 44,2 (DataClave).
- **Índice UTDT de octubre:** 1,95 (+0,9 % contra septiembre), campo del 5 al 16/10 (Forbes y Economis, 26/10/2026).
- **No cargada:** Celag (El Destape, 26/10/2026), 2.000 casos presenciales, imagen de Milei 38,6 / 58,2: mide imagen, no gestión, y no informa fechas de campo.
- **Siguen faltando en octubre:** Management & Fit y Zentrix (de Zentrix solo se publicaron datos de ingresos, sin aprobación ni ficha).

## Cambios del corte del 06/11/2026
- **Octubre 2026 pasa a 8 encuestadoras:** promedio 34,7 % de aprobación y 59,9 % de desaprobación (AtlasIntel, D'Alessio, ESPOP, Zuban Córdoba, Synopsis, Zentrix, Analogías y Pulso Research). Antes: 36,2 / 59,6 con cinco.
- **Zentrix oct-2026 (cargada):** campo 19 al 30/10, 1.278 casos, online autoadministrado con cuotas y ponderación, ±2,7 (teórico); aprueba 36,2, desaprueba 55,5, ni una ni otra 8. Ficha en 25 se Informa (01/11) y Perfil (04/11); cifras coinciden en El Sol (02/11), El Cronista (04/11), Deuda Prometida (02/11) y Prensa Latina (01/11). Imagen de Milei 35,9 / 58. Pasa a ser la última encuesta con problemas (respuesta múltiple).
- **Analogías oct-2026 (cargada, publicada el 18/10 y no tomada en el corte anterior):** campo 10 al 14/10, 2.863 casos; gestión 31,5 positiva y 59,5 negativa (InfoPlatense, 18/10). El Cronista (25/10) confirma campo, n e imagen positiva de Milei (38,9); el sitio de la consultora confirma «seis de cada diez» negativa y saldo de -28. Método y margen no informados: entra con el mismo criterio que analogias-2026-02.
- **Pulso Research oct-2026 (cargada):** campo 13 al 21/10, 1.006 casos; gestión 28,9 positiva y 66,4 negativa (EsChaco, 04/11). Grupo La Provincia coincide en las cifras y aporta imagen de siete dirigentes, pero no informa ficha ni fecha. Método y margen no informados.
- **Noviembre 2026:** no se encontraron encuestas con campo terminado en noviembre. No se agregó la fila del mes en `promedio_mensual` (quedaría en «—»; el gráfico de `index.html` no admite valores nulos en la línea). Se agrega cuando haya datos, con alerta si hay menos de tres encuestadoras.
- `meta.generado` y `meta.actualizado`: 2026-11-06.

### No cargadas
- **Management & Fit oct-2026:** no se publicó o no se encontró. La última ola encontrada sigue siendo septiembre (14 al 28/09).
- **Opina Argentina, Poliarquía, Taquion, CB Consultora, Isonomía, Giacobbe, Circuitos, Opinaia, Trespuntozero, Proyección y Rubikon:** sin olas nacionales nuevas con aprobación de gestión y ficha en el período. Proyección (1 al 13/10, 1.231 casos, InfoPlatense 23/10) no informa aprobación de gestión. Trespuntozero (con La Sastrería, septiembre) no mide aprobación.

### Pendientes
- **Índice UTDT de noviembre:** todavía no publicado (sale hacia fin de mes).
- **Revisar olas viejas encontradas en esta búsqueda, fuera del alcance del corte:** Management & Fit feb-2026 (9 al 24/02, 2.600 casos, mixto, ±2,1; aprueba 46,8, desaprueba 50,7; El Cronista, 03/03/2026), que no está en el archivo y podría cambiar el promedio de febrero; Analogías sep-2026 (5 al 8/09, 2.932 casos, IVR, ±2,0; Fénix 95.1 y Ámbito), donde las fuentes no coinciden en si 58,1 es gestión o imagen; Poliarquía sep-2026 (La Nación, 18/09/2026), sin revisar.
- **Páginas que no abrieron:** MDZ (03/11, nota sobre varias encuestas), El Intransigente (19/10, cuatro mediciones) y Conclusión (encuesta de octubre con 60 % de rechazo, consultora no identificada). El PDF del informe de Analogías (Google Drive) no se abrió.
- **Siguen faltando:** Management & Fit de octubre; segunda fuente con ficha para Pulso Research oct-2026; método y margen de Analogías y Pulso Research.

## Cambios del corte del 13/11/2026
- **AtlasIntel nov-2026 (cargada como `atlas-2026-10w`):** campo 5 al 9/11, 2.364 casos, online, ±2 (95 %); aprueba 36,2, desaprueba 60,6, ns/nc 3,2. El informe está rotulado «octubre 2026» (El Economista), pero cuenta en noviembre por el fin de campo. Ficha en Bloomberg Línea y Mi Periódico (13/11); aprobación y desaprobación en El Economista y Política Argentina (13/11). Imagen de Milei 36/62 (antes 38/59). Por primera vez en más de un año el desempleo es el primer problema (50,2, respuesta múltiple).
- **Noviembre 2026 entra en `promedio_mensual` con una sola encuesta:** 36,2 % de aprobación y 60,6 % de desaprobación, con alerta «menos de 3 encuestadoras con ficha en el mes». Se recalcula cuando salgan más olas.
- **Pulso Research oct-2026, ficha corregida:** Perfil (06/11) publica la ficha completa: campo 10 al 17/10, 1.500 casos, online no probabilística con cuotas, ±3,0. Coinciden en campo y n Diario Neuquino (cita a Clarín), Prensa Mercosur (09/11) y Detonados (12/11). EsChaco (04/11) daba 13 al 21/10 y 1.006 casos: queda como discrepancia. Las cifras (28,9 / 66,4) no cambian y la encuesta sigue en octubre, así que el promedio de octubre queda en 34,7 / 59,9. Se agregaron Santilli (25/44,1) y Pullaro (19,2/35,8) a la imagen de dirigentes. Milei negativa: 64,6 (Perfil, Grupo La Provincia) o 64,5 (Diario Neuquino, Prensa Mercosur).
- **Octubre 2026:** sin cambios en el promedio (8 encuestadoras). Ahora solo Analogías entra sin método ni margen.
- `meta.generado`, `meta.actualizado` y fin de `meta.periodo`: 2026-11-13.

### No cargadas
- **Ranking regional de presidentes (MDZ, 11/11; Diario de Cuyo; OPI Santa Cruz, 12/11):** mide imagen de presidentes de la región, no aprobación de gestión. La nota de MDZ no abrió.
- **Sin olas nuevas encontradas con campo en noviembre:** D'Alessio, ESPOP (UdeSA), Zuban Córdoba, Management & Fit, Zentrix, Synopsis, Analogías, Opina Argentina, Poliarquía, Giacobbe, CB Consultora y el resto.

### Pendientes
- **Índice UTDT de noviembre:** todavía no publicado al 13/11 (la ola de octubre salió el 26/10).
- **Management & Fit de octubre:** sigue sin aparecer.
- **Páginas que no abrieron:** El Destape (13/11, «nueva encuesta revela que su imagen negativa trepó»; consultora no identificada, la redirección no se pudo seguir), Diario El Norte («fuerte rechazo a Milei», probablemente Pulso Research, sin confirmar) y MDZ (11/11).
- Siguen pendientes de la semana anterior: M&F feb-2026, Analogías sep-2026 y Poliarquía sep-2026 (fuera del alcance del corte); método y margen de Analogías oct-2026.

## Corte del 20/11/2026
- **Noviembre 2026 pasa a 3 encuestadoras:** promedio 33,7 % de aprobación y 59,2 % de desaprobación (AtlasIntel, ESPOP-UdeSA y Equipo Mide). Se quita la alerta. Antes: 36,2 / 60,6 con una sola.
- **ESPOP (UdeSA) nov-2026 (cargada como `espop-2026-11`):** campo 4 al 12/11, 1.003 casos, online, estratificada por región con cuotas de NSE y edad, ponderada por voto oct-2025, ±3,15; aprueba 34, desaprueba 62. Coinciden [El Argentino Diario (19/11)](https://elargentinodiario.com.ar/politica/19/11/2026/encuesta-udesa-62-reprueba-a-milei-y-4-de-cada-10-no-llegan-a-fin-de-mes/), [InfoBAN (16/11)](https://infoban.com.ar/16/11/2026/encuesta-de-la-universidad-de-san-andres-el-62-desaprueba-a-milei-y-crece-el-malestar-por-la-situacion-economica), [Urgente24 (18/11)](https://urgente24.com/actualidad/otra-encuesta-datos-preocupantes-milei-insatisfaccion-y-pesimismo-n637025) y [Noticias (20/11)](https://noticias.perfil.com/noticias/politica/encuesta-milei-tiene-62-por-ciento-de-imagen-negativa-y-31-de-positiva.phtml). Problemas: falta de trabajo 41, bajos salarios 36, corrupción 32, pobreza 29. Satisfacción con los poderes: Ejecutivo 23 (dos fuentes), Judicial 17, Senado 15 y Diputados 14 (solo Urgente24). Pasa a ser la última encuesta con problemas.
- **Equipo Mide (cargada como `mide-2026-10w`):** informe rotulado «octubre 2026», campo 28/10 al 6/11, 1.911 casos, ±2,1; gestión 31 positiva, 14 regular, 55 negativa. Cuenta en noviembre por el fin de campo. Coinciden [Perfil (17/11)](https://perfil.com/politica/una-nueva-encuesta-midio-un-escenario-de-balotaje-entre-javier-milei-y-axel-kicillof-aeQal6n8OmaF) y [El Ágora (11/11)](https://elagora.digital/argentina/encuesta-mide-2026-balotaje-javier-milei-axel-kicillof/). Modo no informado; el margen solo en Perfil. Imagen de Milei 39/59.
- **Giacobbe (cargada como `giacobbe-2026-11`, fuera del promedio):** campo 28/10 al 2/11, 2.500 casos, dispositivos móviles, ±2. Mide imagen, no gestión: Milei 34,9/56,8. [Perfil (18/11)](https://perfil.com/reperfilar/una-encuesta-midio-la-imagen-de-milei-y-otros-dirigentes-el-presidente-tiene-un-568-de-opinion-negativa-ah5hI4S6fvMC) y [El Destape (20/11)](https://eldestapeweb.com/politica/milei-sigue-cayendo-encuestas-conocio-ultimo-ranking-imagen-20261120165830).
- **AtlasIntel nov-2026 (`atlas-2026-10w`):** [Perfil (18/11)](https://www.perfil.com/politica/encuesta-javier-milei-cae-en-aprobacion-pero-ningun-dirigente-opositor-logra-una-imagen-mayoritariamente-positiva-aW60R8o7bUON) confirma ficha y cifras; se agregaron diez dirigentes a la imagen (solo esa fuente).
- **Intención de voto:** el esquema no tiene campo propio; la de ESPOP (peronismo 25, LLA 24, indecisos 25) y el balotaje de Mide (Kicillof 42, Milei 39) quedan en `notas`.
- **Índice UTDT de noviembre:** no publicado al 20/11 (la página del ICG en utdt.edu muestra como último el de octubre).
- **Confianza en instituciones:** sin mediciones nuevas; sigue QSocial (may-2026).
- `meta.generado`, `meta.actualizado` y fin de `meta.periodo`: 2026-11-20.

### No cargadas
- **Zentrix oct-2026 en El Destape (19/11) y Perfil (04/11):** misma ola ya cargada (36,2/55,5).
- **Zuban Córdoba, Management & Fit, D'Alessio, Synopsis, Analogías, Pulso Research, Opina Argentina, Poliarquía y CB Consultora:** no se encontraron olas con campo en noviembre. Las notas de Zuban que aparecieron en la búsqueda (Ámbito, Canal 12 Misiones) son de agosto y septiembre.

### Pendientes
- **Índice UTDT de noviembre:** sale hacia fin de mes.
- **Páginas que no abrieron:** El Destape, 17/11 («Encuesta de noviembre: Milei cayó fuerte y Cristina Kirchner es la sorpresa») y 18/11 («Mano a mano entre Milei y Kicillof»): redirección en bucle, consultora sin identificar. MDZ (16/11, «Las encuestas complican a Milei») no abrió. La nota de El Destape del 13/11 (imagen negativa que «trepó») probablemente sea la de Mide (El Ágora, 11/11, «imagen negativa trepó al 59 %»), sin confirmar.
- **Siguen faltando:** Management & Fit de octubre y noviembre; modo de la encuesta de Mide; segunda fuente para las negativas de CFK, Macri y Massa en ESPOP y para los poderes Judicial, Senado y Diputados.
- Siguen pendientes de cortes anteriores: M&F feb-2026, Analogías sep-2026 y Poliarquía sep-2026; método y margen de Analogías oct-2026.

## Corte del 27/11/2026
- **Noviembre pasa a 4 encuestadoras:** promedio 32,9 % de aprobación y 59,3 % de desaprobación (AtlasIntel, ESPOP-UdeSA, Equipo Mide y Analogías). Antes: 33,7 / 59,2 con tres.
- **Analogías nov-2026 (`analogias-2026-11`, en el promedio):** campo 15 al 18/11, 2.786 casos, IVR a fijos y móviles, ±2. Escala de 1 a 5: las dos notas más bajas suman 59,7 y las dos más altas 30,3 (mismo criterio que octubre). Coinciden [Infonews (21/11)](https://infonews.com/encuesta-milei-crece-oposicion-cambio-gobierno-elecciones-2027.html) y [La Tecla (20/11)](https://www.latecla.info/171325-el-60-de-los-argentinos-reprueba-la-gestion-de-milei-y-el-peronismo-se-impone-en-ballotage); Perfil (25/11) y MendozaPost (22/11) confirman ficha y cifras. Intención de voto en `notas`.
- **Management & Fit nov-2026 (`mfit-2026-11`, fuera del promedio):** campo 12 al 17/11, 2.600 casos, mixto, ±2,1; aprueba 37,6 y desaprueba 58,1 solo según [El Cronista (26/11)](https://www.cronista.com/economia-politica/milei-mejora-un-punto-su-aprobacion-y-bullrich-lidera-la-imagen-pero-el-humor-social-esta-en-rojo/). Perfil (27/11) y La Capital (26/11) coinciden en la ficha, la imagen y los problemas. Entra al promedio si aparece una segunda fuente para la gestión.
- **Índice UTDT de noviembre:** 2,04 (+4,1 % mensual, -17,5 % interanual), según Infobae, La Nación e iProfesional (23/11). El campo (3 al 17/11) solo lo da Infobae.
- `meta.generado`, `meta.actualizado` y fin de `meta.periodo`: 2026-11-27.

### No cargadas
- **Tendencias** (campo 26/10 al 02/11, 5.578 casos): sin modo ni margen y con la gestión (36,3/63,7) en una sola fuente (Urgente24).
- **D'Alessio IROL/Berensztein «octubre»** (campo 29 al 31/10): es la ola ya cargada como `dalessio-2026-10`.
- Resúmenes de El Destape del 22 y 23/11 (QSocial, PoliTech, CB Global Data, Afiches, Vozna, Reale Dalla Torre): sin ficha, y se contradicen sobre Reale Dalla Torre.

### Pendientes
- Segunda fuente para la gestión de M&F; ficha del ICG en utdt.edu.
- Las notas de El Destape del 17/11, 18/11, 21/11 y 24/11 siguen sin abrir (bucle de redirección).
- Sin olas de noviembre encontradas: Zuban Córdoba, Synopsis, Opina Argentina, Poliarquía, CB, Proyección, Trespuntozero, Isasi/Burdman, Pulso Research y Zentrix.
- Confianza en instituciones: sin mediciones nuevas.

## Corte del 04/12/2026
- **Management & Fit nov-2026 entra al promedio:** [Noticias (01/12)](https://noticias.perfil.com/noticias/politica/encuesta-solo-el-182-por-ciento-dice-que-la-situacion-del-pais-es-positiva.phtml) confirma 37,6 % de aprobación y 58,1 % de desaprobación (Ns/Nc 4,3) y la ficha (12 al 17/11, 2.600 casos, mixta, ±2,1).
- **Delfos nov-2026 (`delfos-2026-11`, fuera del promedio):** campo 21 al 25/11, 4.719 casos, online, ±1,5; aprueba 36 % y desaprueba 62 % (en octubre, 28 y 70). Una sola fuente: [Perfil Córdoba (30/11)](https://www.perfil.com/cordoba/nueva-encuesta-la-imagen-de-milei-rebota-en-noviembre-y-los-datos-inquietan-a-llaryora-aW2cR5a0qtfV). Entra si aparece una segunda.
- **Noviembre pasa a 5 encuestadoras:** 33,8 % de aprobación y 59,1 % de desaprobación (AtlasIntel, ESPOP-UdeSA, Equipo Mide, Analogías y M&F). Antes: 32,9 / 59,3 con cuatro.
- **Índice UTDT de diciembre:** no publicado al 04/12. Sin olas de diciembre con ficha técnica.

### No cargadas
- Giacobbe (Noticias, 24/11): solo imagen, campo 28/10 al 02/11 (ya relevada). Zentrix y D'Alessio: últimas olas halladas de octubre.

### Pendientes
- Segunda fuente para Delfos. Sin olas de noviembre o diciembre encontradas: Zuban Córdoba, Synopsis, Opina Argentina, Poliarquía, CB, Proyección, Trespuntozero, Isasi/Burdman, Pulso Research, Tendencias, Circuitos, Escenarios y Reale Dalla Torre.
- Confianza en instituciones: sin mediciones nuevas (la última hallada es de junio de 2026).

## Corte del 11/12/2026
- **AtlasIntel nov-2026 (`atlas-2026-11`, entra al promedio):** campo 23 al 27/11, 4.063 casos, online (Atlas RDR), ±1; aprueba 40,4 % y desaprueba 57,2 %. Coinciden [Perfil (02/12)](https://perfil.com/politica/encuesta-leve-mejora-en-noviembre-para-milei-en-su-aprobacion-y-la-evaluacion-de-gestion-aUPTi8k7mlZs) y [Buenos Aires Times (02/12)](https://batimes.com.ar/news/argentina/mileis-approval-rating-tops-40-for-first-time-since-february.phtml). Es la segunda ola de AtlasIntel con fin de campo en noviembre: las dos cuentan.
- **Noviembre pasa a 6 encuestas de 5 encuestadoras:** 34,9 % de aprobación y 58,8 % de desaprobación. Antes: 33,8 / 59,1.
- **Pulso Research nov-2026 (`pulso-2026-11`, fuera del promedio):** campo 7 al 16/11, 1.552 casos, online por cuotas, ±2,5; gestión 34,0 / 59,6. Una sola fuente: [Perfil (01/12)](https://www.perfil.com/noticias/amp/politica/encuesta-como-quedaron-cristina-kirchner-y-victoria-villarruel-en-el-ranking-de-imagen-de-12-dirigentes-politicos-aqJBR1c4ddcI.phtml).
- **Proyección nov-2026 (`proyeccion-2026-11`, fuera del promedio):** solo imagen de Milei (38,9 / 56,1), campo 1 al 9/11, 1.461 casos, CAWI, ±2,66 ([Perfil, 02/12](https://perfil.com/politica/encuesta-los-numeros-del-cara-a-cara-entre-milei-y-kicillof-y-el-mapa-de-imagen-de-los-dirigentes-aVTQ04G61xZI)).
- **No cargadas:** Zuban Córdoba (campo 1 al 5/12, 2.000 casos; Letra P, 09/12) solo informa intención de voto (LLA 37,6 %) e identificación con Milei (23,9 %); Analogías (Perfil, 08/12) es la ola de noviembre ya cargada; Opina Argentina (Perfil, 06/12) sin ficha.
- **Índice UTDT de diciembre:** no publicado al 11/12 (el de diciembre de 2025 salió el 29/12).

### Pendientes
- Segunda fuente para Delfos y Pulso Research de noviembre. Sin olas de diciembre con aprobación y ficha.
- Sin olas recientes halladas: Poliarquía, Synopsis, Trespuntozero, Isasi/Burdman, Giacobbe, Circuitos, Reale Dalla Torre, D'Alessio, Equipo Mide y ESPOP de diciembre.
- Confianza en instituciones: sin mediciones nuevas.

## Corte del 18/12/2026
- **Zuban Córdoba dic-2026 (`zuban-2026-12`, entra al promedio):** campo 1 al 5/12, 2.000 casos online, ±2,19; aprueba 35,1 % y desaprueba 63,8 % (iProfesional 10/12, Primera Edición 09/12, Conclusión y Excélsior 10/12). Corrige lo anotado en el corte anterior: la ola sí informa aprobación.
- **Proyección dic-2026 (`proyeccion-2026-12`, entra al promedio):** campo 1 al 9/12, 1.210 casos CAWI, ±2,82; gestión buena/muy buena 37,4 y mala/muy mala 57,2 (Perfil y Letra P, 16/12).
- **Diciembre (parcial):** 2 encuestas, 36,2 / 60,5, con alerta por tener menos de tres encuestadoras.
- **Fuera del promedio:** Equipo Mide dic-2026 (campo 2 al 11/12, 2.143 casos; aprobación 34 %, sin desaprobación publicada); Giacobbe dic-2026 (imagen, 33,5/56,5); CB Global Data (imagen, 40,7/55,2, una sola fuente: MDZ).
- **No cargadas:** QSocial (3-4/12, solo evaluación de la lucha contra la pobreza); Opina Argentina (sin ficha); M&F (la ola de noviembre, ya cargada).
- **Índice UTDT de diciembre:** no publicado al 18/12.

### Pendientes
- Desaprobación de Equipo Mide de diciembre; olas de diciembre de Poliarquía, Synopsis, AtlasIntel, Analogías, D'Alessio, M&F y ESPOP. La búsqueda quedó incompleta por el cupo de búsquedas web del turno.
