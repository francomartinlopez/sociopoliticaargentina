# Fuentes y faltantes · datos/afinidades

Actualizado: 2026-10-25. Este archivo cubre `senadores.json`. No toca `transferencias.json` ni otros archivos de la carpeta.

## Cómo se arma `senadores.json`
- `raw/*.txt`: el voto de cada senador en cada votación. Cada archivo tiene una cabecera con fecha, tema y totales oficiales, y declara un voto por defecto (`default=`); debajo van solo las excepciones (A afirmativo, N negativo, B abstención, X ausente). `raw/2623.txt` trae la nómina completa: nombre, provincia y bloque.
- `check.py` comprueba que cada archivo cubra a los 72 senadores y que los conteos coincidan con los totales oficiales. Hoy pasan todos.
- `build_senadores.py` genera el JSON. Corre con `python3 build_senadores.py`.
- La regla es la del sitio. El voto alineado vale 1, la abstención 0,5 y el voto contrario 0; las ausencias no cuentan. La provincia toma el promedio de sus 3 senadores. Afín es 66,7 % o más; opositora, 33,3 % o menos.
- También se calcula un índice alternativo, `*_solo_disputadas`. Deja afuera las votaciones casi unánimes (el ganador con 90 % o más de los votos emitidos): Mercosur–UE y los dos bloques de pliegos judiciales votados 64-0.

## Votaciones incluidas (postura del gobierno: afirmativa en todas)
| Fecha | Tema | Totales A-N-Ab-Aus | Fuente nominal |
|---|---|---|---|
| 26/12/2025 | Presupuesto 2026 (en general) | 46-25-1-0 | Tiempo de San Juan (lista uno por uno) + Elonce (negativos y abstención): coinciden |
| 26/12/2025 | Inocencia Fiscal (en general) | 43-26-?-3 | **Parcial.** Solo se conocen los ausentes: Andrada, Uñac y Vigo (Ámbito). Ninguno cuenta para el índice |
| 11/02/2026 | Modernización laboral, media sanción | 42-30-0-0 | Acta oficial 2623 |
| 26/02/2026 | Pliego de F. Iglesias (embajador ante la UE) | 38-31-1-2 | Acta oficial 2655 |
| 26/02/2026 | Mercosur–UE | 69-3-0-0 | Acta oficial 2656 |
| 26/02/2026 | Ley de Glaciares (en general) | 40-31-1-0 | Acta oficial 2657 |
| 27/02/2026 | Régimen Penal Juvenil (en general) | 44-27-1-0 | Acta oficial 2665 |
| 27/02/2026 | Modernización laboral: aceptación de cambios (sanción) | 42-28-2-0 | Acta oficial 2678 |
| 09/04/2026 | Pliego de C. L. Crexell (embajadora en Canadá) | 45-26-0-1 | Acta oficial 2686 |
| 14/05/2026 | Prórroga de Mahiques en Casación (PE-176/25) | 58-11-0-3 | Acta oficial 2691 |
| 04/06/2026 | Pliegos judiciales O.D. 29-41 | 64-0-0-8 | Acta oficial 2764 |
| 04/06/2026 | Pliego de M. J. Sosa (TOCF 3 La Plata) | 42-22-0-8 | Acta oficial 2765 |
| 04/06/2026 | Pliegos judiciales O.D. 43-89 | 64-0-0-8 | Acta oficial 2766 |
| 06-07/08/2026 | Propiedad Privada (en general) | 37-33-0-2 | Perfil + Elonce (listas coincidentes); totales confirmados por la prensa del Senado (prensa/24146) |
| 17/09/2026 | Inocencia Fiscal II (en general) | 44-23-?-? | **Parcial.** 9 votos individuales: Chaco (Perfil), Neuquén y Río Negro (LM Neuquén) |

Las actas oficiales están en `https://www.senado.gob.ar/votaciones/detalleActa/<n>`. La lista de actas de 2026 es `https://www.senado.gob.ar/votaciones/actas`.

## Datos verificados
- **Composición:** las 72 bancas son las mismas en todas las actas, de dic. 2025 a jun. 2026, sin reemplazos. Los bloques corresponden al acta 2623 (feb. 2026).
- **Cambios de bloque informados por la prensa** (van en `bloque_nota`): Rejal pasó de Justicialista a Justicia Social Federal; Perfil presenta a Schneider como LLA, aunque en el acta figura en la UCR; Elonce lista a Juez como PRO, aunque en el acta figura en LLA.
- **Fecha de la reforma laboral:** el acta oficial dice 11/02/2026 a la 01:21. La prensa habla del 12/02 porque la votación fue de madrugada.

## Excluidas y por qué
- **Votaciones en particular, mociones y trámites:** la moción de Recalde para volver a comisión (acta 2677), la habilitación sobre tablas y las designaciones internas. Las mociones de orden no son votaciones «en general».
- **Tratados técnicos y leyes sin postura oficial clara:** Austria, Francia y Singapur/Suiza/San Marino; armas de fuego (acta 2693, 14/05/2026); EAAF; reglamento; golpe de 1976. Ascensos de las FF.AA. y Autoridad de la Competencia (actas 2684 y 2685): no se abrieron.
- **Pliegos del 16/07/2026 (29) y del 27/08/2026 (66 o 67):** sin acta oficial publicada ni lista nominal de prensa.
- **Transferencia de la justicia de menores a CABA y reforma de biocombustibles (17/09/2026):** solo hay totales (44-21 para la transferencia), sin nominal y sin postura oficial confirmada.
- **DNU y vetos desde dic. 2025:** no se encontró ninguna votación del Senado sobre DNU ni vetos en el período (ver `datos/congreso/FUENTES.md`).

## Faltantes
- El sitio del Senado no publica actas posteriores al 04/06/2026, y las de 2025 no tienen URL accesible: la herramienta solo abre URL que aparecen en buscadores o páginas, y la shell recibe 403 de senado.gob.ar. Cuando se publiquen, completar Inocencia Fiscal, Inocencia Fiscal II, los pliegos de julio y agosto y cualquier sesión de sep.–oct. 2026.
- Inocencia Fiscal II: Letra P cita un tuit con 43-23 y el resto de los medios da 44-23.
- Inocencia Fiscal (dic. 2025): Ámbito ubica a Uñac en La Rioja, pero es senador por San Juan.

---

# transferencias.json

Actualizado: 2026-10-25. Esta sección cubre `transferencias.json`; lo de arriba (senadores) queda igual. Montos en millones de pesos corrientes. Cada bloque del JSON lleva `f`, `url` y `fecha`.

## Qué está completo
- **ATN por provincia, oct-2025 a sep-2026 (24 jurisdicciones), mes por mes.** Fuentes:
  - oct-2025: La Nación, 03/11/2025.
  - nov-2025: 0, según La Unión, 19/12/2025.
  - dic-2025: Chequeado, 18/12, y Primera Edición, 06/01/2026. El total de 76.000 coincide con El Destape.
  - ene-may-2026, en bloque: Infobae, 07/06/2026, con datos de Interior y del informe de JGM.
  - jun-2026: 0, derivado del acumulado de Politikon.
  - jul-2026: El Esquiú.
  - ago-2026: 0, según Noticias Chaco.
  - sep-2026: BAE Negocios, 16/10/2026.

  El acumulado ene-sep 2026 cierra exacto con Politikon Chaco (151.000 a agosto + 33.000 en septiembre = 184.000) y con los parciales de CEPA (corte al 14/09) y de la OPC (Misiones 25.000, Corrientes 19.000, Catamarca 18.500, Jujuy 13.500). Total de los 12 meses: 273.000.
- **Gasto total ejecutado 2025 por provincia:** Ministerio de Economía, Subsecretaría de Coordinación Fiscal Provincial, ejecución provisoria APNF del IV trimestre 2025 (argentina.gob.ar, archivo .xls, datos al 12/06/2026). Se incluye también el I semestre 2026 como referencia.
- **Población:** Censo 2022, resultados definitivos (suma 45.892.285, el total definitivo del INDEC). Tomada de Argentina en Datos y cruzada en 9 jurisdicciones con Infobae (21/11/2023).
- **Indicadores calculados:** ATN de 12 meses / gasto 2025 (%) y ATN por habitante.

## Qué falta
- **TNA (transferencias no automáticas corrientes + capital) por provincia, 12 meses: null en las 24.** No se pudo abrir ninguna fuente con la tabla completa:
  - repositorio DGSIAF/Presupuesto Abierto (dgsiaf-repo.mecon.gob.ar y presupuestoabierto.gob.ar, 403 desde la shell);
  - PDF de la OPC (`opc.gob.ar/download/52956`, error del sitio);
  - politikonchaco.com y PDF de zubancordoba.com (fuera de la lista permitida);
  - informes de Fundación Encuentro (los datos por provincia están en gráficos-imagen y el PDF está en Google Drive, bloqueado);
  - índice de informes de JGM (Google Sheets, bloqueado).

  La prensa publica solo las 3 primeras provincias de cada mes. Lo verificado quedó en `tna.datos_parciales`: montos mensuales de jun-sep 2026 para algunas provincias, participaciones ene-ago 2026 y componentes ene-sep 2026 de la OPC (cajas previsionales, infraestructura hídrica, subsidios eléctricos).
- **Totales nacionales de TNA (Politikon Chaco, etapa pagado):** jun 48.300, jul 98.611, ago 68.288, sep 159.975; ene-sep 966.463 (la serie suma exacto).
- **La Pampa:** la DNAP la excluye de la ejecución 2025 y 2026. Se usa el total de erogaciones de la Ley 3603 (presupuesto 2025, Adm. Central y Org. Descentralizados), que no es 1:1 con la APNF ejecutada del resto.

## Advertencias y discrepancias
- **Politikon incluye los ATN dentro de las TNA.** Para el indicador del sitio («no automáticas + ATN»), no sumarlos dos veces.
- **Tucumán:** la OPC (vía El Ancasti y Conclusión) habla de ATN -91% real en ene-sep 2026; Politikon no registra ATN para Tucumán en 2026. Se usa Politikon (0). Conviene revisarlo con el PDF de la OPC.
- **Chubut, dic-2025 (9.500):** solo en Primera Edición/Politikon. Las notas del 18-19/12 listan seis provincias porque el giro fue posterior.
- **ATN 2025:** 207.500 según Politikon/BAE; 209.000 según el informe de JGM (Infobae).
- **CABA:** en las TNA recibe montos grandes por la cautelar de la Corte por coparticipación (47% de las discrecionales de 2025). No son ATN.
- Montos nominales sin deflactar. El denominador (gasto 2025) no coincide con el período de las transferencias. Santiago del Estero informa su ejecución en etapa compromiso.

## Para completar
Bajar de Presupuesto Abierto el crédito pagado de las transferencias a gobiernos provinciales (inciso 5, corrientes y de capital) por provincia, de oct-2025 a sep-2026, o el anexo por provincia del informe de la OPC con datos a septiembre 2026. Con eso se llena `tna.total_12m_millones` y se calculan `discrecionales_pct_presupuesto` y `discrecionales_por_habitante_pesos`.

---

# Gobernadores

Actualizado: 2026-10-25. Esta sección cubre `gobernadores.json`; lo anterior (senadores y transferencias) queda igual. Cada hecho del JSON lleva su URL. El script que lo generó quedó fuera del repositorio; el JSON es el dato.

## Regla (lectura propia, también en `meta.regla`)
- **afin:** aliado electoral de LLA en 2025 (lista conjunta o acuerdo explícito), o respaldo público a la agenda del gobierno sin oponerse a sus leyes clave.
- **neutral:** acompaña algunas iniciativas y rechaza otras. Incluye a los dialoguistas, a los miembros de Provincias Unidas y a los peronistas que negocian votos.
- **opositora:** confronta abiertamente (Fuerza Patria o kirchnerismo, o quien encabeza la oposición), o sus legisladores votan en contra de todas las leyes clave.

Resultado: 6 afines, 12 neutrales y 6 opositoras.

## Fuentes principales
- **Pacto de Mayo (09/07/2024):** Los Andes (08/07/2024) y Bloomberg Línea. Firmaron 17 gobernadores y Jorge Macri. Faltaron Kicillof, Quintela, Melella, Insfrán, Ziliotto y Vidal; Vidal no fue por el clima y mandó un representante.
- **Reunión de Milei con 20 gobernadores (30/10/2025):** La Voz de San Justo. No fueron convocados Kicillof, Insfrán, Quintela ni Melella.
- **Alianzas de 2025:**
  - Escrutinio provisorio de la DINE (resultados.gob.ar, ya cargado en `datos/electoral/diputados-2025-generales.json`).
  - Los cuatro gobernadores aliados de LLA (Zdero, Frigerio, Cornejo y Poggi): El Economista, 24/04/2026.
  - Acuerdos de cada distrito: Letra P (Entre Ríos, Chaco), Sitio Andino y Los Andes (Mendoza), Canal 26 (CABA) y LPO (San Luis: sin lista propia y voto anunciado a LLA).
  - Provincias Unidas: Ámbito y Noticias NQN.
- **Votos de los senadores:** salen de `senadores.json` (Presupuesto 2026, actas 2623 y 2678 de la reforma laboral, Propiedad Privada) y llevan las mismas fuentes que allí.
- **2026:**
  - La Nación: Nueva York (11/03) y Provincias Unidas (29/09).
  - Perfil: comitiva a París (28/09), PASO (05/10) y sesión del DNU 70/23 (15/10).
  - El Economista: sesión del DNU 70/23 (15/10).
  - C5N: reuniones con Santilli (16/09).
  - Letra P: «acuerdómetro» (07/10).
  - BA Times: mapa de alianzas para 2027 (19/05).
- **Gobernadores en funciones verificados:**
  - Corrientes: Juan Pablo Valdés, electo el 31/08/2025 (Diario de Cuyo).
  - Santiago del Estero: Elías Suárez, electo el 26/10/2025 con más del 70% (La Nación); asumió el 10/12/2025 (Letra P).

## Casos dudosos (detalle en `meta.casos_dudosos`)
- **Afín por apoyo explícito, no por alianza de 2025:** San Juan (Orrego).
- **Neutrales cerca de afín:** Salta, Neuquén, Chubut, Jujuy y Corrientes.
- **Opositoras que podrían leerse neutrales:** Santiago del Estero (el gobernador tiene un tono moderado; la categoría se apoya sobre todo en el voto de sus senadores), La Pampa y Tierra del Fuego (dialogan con Santilli en 2026).
- **CABA:** afín por la lista conjunta de 2025, con tensión política por 2027.

## Discrepancias y faltantes
- **Formosa y La Rioja:** no se encontró un hecho con fuente posterior a junio de 2026. `ultima_novedad` es el último encontrado.
- **Comitiva a París:** las notas son previas al viaje (30/09–02/10/2026) y no se verificó quiénes viajaron finalmente. Perfil daba como dudosa la presencia de Llaryora.
- **Senadores de Santa Cruz (Movere):** la vinculación con Vidal se toma de La Nación (11/03/2026). Votaron en contra de la reforma laboral y de Propiedad Privada.
- **Tierra del Fuego:** la reunión Melella–Santilli prevista para el 17/09/2026 no está confirmada.
- **Sesión del DNU 70/23 (15/10/2026):** El Economista y Perfil difieren en algunos nombres. Para Misiones y Salta, ninguna de las dos aclara si los presentes sumaban al quórum opositor; Perfil dice que Biella y Outes «dieron quórum».
- **Partidos:** el nombre del partido de Poggi (Avanzar San Luis) no se verificó con una fuente específica. Letra P menciona el frente «Ahora San Luis» para mayo de 2025.

---

# transferencias.json · TNA por provincia (Presupuesto Abierto)

Actualizado: 2026-10-25. Esta sección completa los campos `tna` e `indicadores.discrecionales_*` de `transferencias.json` y reemplaza los apartados «Qué falta → TNA» y «Para completar» de la sección anterior, que quedan como registro. No se tocó ningún dato de ATN, presupuesto ni población.

## Fuente y método
- **Presupuesto Abierto** (Ministerio de Economía), visualización «¿Dónde se gasta?»: https://www.presupuestoabierto.gob.ar/sici/visualizacion-donde-se-gasta. Los datos se bajaron del endpoint público que usa la página, `POST https://www.presupuestoabierto.gob.ar/sici/rest-api/visualizaciones/donde-se-gasta/{ejercicio}/filter`, con el cuerpo `[{"column":"codigoInciso","value":5},{"column":"codigoPrincipal","value":7|8},{"column":"codigoParcial","value":1..9}]`. Devuelve crédito inicial, vigente, comprometido, devengado y **pagado** por ubicación geográfica. Las respuestas crudas, con la consulta incluida, están en `/home/claude/raw/presupuestoabierto/q/`.
- **TNA a la provincia** = crédito pagado de las partidas 5.7.1 a 5.7.5 (corrientes) y 5.8.1 a 5.8.5 (capital): Administración Pública Provincial, empresas públicas provinciales e instituciones de enseñanza provinciales. Las parciales 2 y 5 no tuvieron movimientos. Se **excluyen los municipios** (5.7.6 a 5.7.9 y 5.8.6 a 5.8.9): 17.244 millones en 2025 y 11.249 millones en 2026.
- **ATN:** mismo endpoint, filtrado por servicio 325 (Ministerio del Interior), programa 19 y actividad 21 «Aportes del Tesoro Nacional (ATN)». Los ATN están **dentro** de las TNA (partida 5.7.1), así que `discrecionales_*` ya los incluye y no se suman dos veces. El campo `tna.sin_atn_*` da el resto.
- **Período.** La fuente accesible solo da acumulados por ejercicio, sin apertura mensual. La base mensual (`credito-mensual-AAAA.zip` en dgsiaf-repo.mecon.gob.ar) sigue con 403, y la API `/api/v1/credito` pide un token personal que no se tramitó. Por eso:
  - `tna.total_12m_millones` = **año calendario 2025** (ejercicio cerrado, actualizado el 05/07/2026): son los últimos 12 meses completos por provincia;
  - `tna.acumulado_2026_millones` = del **1/1 al 23/10/2026** (última actualización del ejercicio 2026).
  
  La ventana oct-2025 a sep-2026 de los ATN no se puede armar para las TNA.
- **Indicadores** (en %, como `atn_pct_gasto`):
  - `discrecionales_pct_presupuesto` = TNA 2025 / gasto total ejecutado 2025 × 100. Numerador y denominador son del mismo año.
  - `discrecionales_por_habitante_pesos` = TNA 2025 / población del Censo 2022.
  - `discrecionales_2026_acum_*`: TNA del 1/1 al 23/10/2026 sobre el mismo gasto 2025 y por habitante. Es una referencia, no está anualizado.
  - La Pampa usa el gasto presupuestado 2025 (Ley 3603), igual que en el indicador de ATN.

## Cruces
- **Total 2025:** 2.490.134 millones contra 2.492.543 de Politikon Chaco (BAE Negocios, 05/01/2026). Diferencia: -0,10 %.
- **ATN 2025:** 207.500, igual que Politikon y BAE. El informe de JGM citado por Infobae da 209.000.
- **CABA 2025:** 47,1 % del total, en línea con el 47 % que informa Politikon.
- **ATN 2026:** 184.000 al 23/10, igual que Politikon ene-sep. Coincide en las 24 jurisdicciones con `atn.acumulado_2026_ene_sep_millones`: no hubo ATN entre el 1 y el 23 de octubre. El ATN 2025 de cada provincia también cubre lo cargado para oct-dic 2025.
- **Total 2026:** 1.010.883 al 23/10, contra 966.463 de Politikon a septiembre. La diferencia (44.420) serían los pagos de octubre, pero no se puede verificar.
- **Participaciones 2026** (Presupuesto Abierto al 23/10, contra Politikon ene-ago, que es otro período):

  | Jurisdicción | Presupuesto Abierto | Politikon |
  |---|---|---|
  | Buenos Aires | 20,1 % | 20,4 % |
  | CABA | 9,6 % | 11,7 % |
  | Entre Ríos | 7,4 % | 8,4 % |
  | Córdoba | 6,1 % | 6,8 % |
  | Santa Fe | 6,5 % | 6,6 % |
  | Río Negro | 0,6 % | 0,4 % |
  | Tierra del Fuego | 0,5 % | 0,4 % |
  | La Rioja | 0,3 % | 0,3 % |

  El orden y las magnitudes coinciden.
- **OPC / CEPA:** no se consiguió un total nacional de TNA de la OPC con la misma definición: su -49 % real incluye municipios. Los componentes de la OPC (cajas previsionales, infraestructura hídrica, subsidios eléctricos) siguen en `tna.datos_parciales`.

## Advertencias
- **Montos nominales** en millones de pesos corrientes, sin deflactar.
- **Períodos distintos.** Los ATN de 12 meses (oct-2025 a sep-2026) y las TNA de 2025 no cubren el mismo período: no se pueden sumar ni comparar directamente. El indicador `atn_pct_gasto` sigue igual.
- **CABA 2025** (1,17 billones, 8,5 % de su gasto): son casi todos pagos por la cautelar de coparticipación de la Corte Suprema, no un giro discrecional en sentido estricto. En 2026 baja al 9,6 % del total.
- **«No automática» no quiere decir «arbitraria».** Incluye financiamiento de cajas previsionales no transferidas (ANSES, subparcial 3003: 170.167 millones en 2026), educación y obras con destino fijado por convenio. Por eso La Pampa salta a 57.434 millones en 2026: la OPC registra 45.000 de caja previsional.
- **Ubicación geográfica:** es la que imputa el SIDIF. En estas partidas, Interprovincial, Nacional y No clasificado dieron 0.
- **Denominadores:** Santiago del Estero informa su gasto en etapa compromiso; La Pampa, presupuestado.

## Scripts
`/home/claude/scripts/pa_fetch.py` (descarga), `pa_summary.py` (resumen) y `tna_update.py` (escritura en el JSON).

---

# Corte del 30/10/2026
- **Senadores:** la reforma de Salud Mental (29/10/2026, 42-21-0, postura del gobierno afirmativa) no entra al índice porque no se publicó lista nominal. Diario Nuevo Día deduce los votos de Santa Cruz por pertenencia de bloque, no por votos informados: no se usa. Cargar cuando haya acta o lista de prensa.
- **Transferencias:** Presupuesto Abierto, consultado el 30/10/2026, sigue dando 184.000 millones de ATN pagados en 2026: no hubo giros de ATN en octubre hasta la última actualización de la fuente. Octubre no se carga hasta cerrar el mes.
- **Gobernadores:** no se encontraron hechos de la semana que cambien alguna categoría. Weretilneck (Río Negro) apoyó eliminar las PASO, según el título de El Destape (29/10), pero la nota no abrió.

---

## Corte del 06/11/2026 · Gobernadores
`gobernadores.json` tiene ahora `meta.actualizado` 2026-11-06. Hechos del 30/10 al 06/11/2026, más dos de septiembre que estaban pendientes de confirmación (Tierra del Fuego).

### Cambio de categoría (lectura propia)
- **Tierra del Fuego (Melella): de opositora a neutral.** Se confirmó la reunión con Santilli del 17/09/2026 (Diario Prensa, 17/09; Letra P, 18/09). Allí anunció que acompañará «en general» el Presupuesto 2027, con cambios en discapacidad y universidades, y el proyecto sobre Malvinas. Sigue en contra de eliminar las PASO. El 26/09 firmó con la Nación un anticipo financiero de hasta $45.000 millones (Letra P, 29/09; LPO, 16/10). Eso encaja en el criterio de neutral: acompaña algunas iniciativas y rechaza otras. La categoría anterior quedó en `categoria_anterior`.
- **Nuevo conteo:** 6 afines, 13 neutrales y 5 opositoras.

### Hechos cargados (sin cambio de categoría)
- **Río Negro (Weretilneck), 29/10:** adelantará las elecciones provinciales de 2027 y respaldó eliminar las PASO (Ámbito y Neuquén Post, 29/10). Sigue neutral: compitió contra LLA en 2025 y critica la apertura comercial. Se agregó a `casos_dudosos`.
- **Tucumán (Jaldo):** sigue rechazando la suspensión de las PASO (Los Andes, 02/11; Filo.news, 01/11).
- **Mendoza (Cornejo):** no definió el voto de sus senadores sobre las PASO y busca garantías sobre Petri (Los Andes, 02/11). La frase «peor es elegir mal» (29/10) se toma de una columna de Memo (30/10). Sigue afín.
- **Salta (Sáenz) y Misiones (Passalacqua):** condicionan su apoyo a las PASO (Los Andes, 02/11; Filo.news, 01/11).
- **Santa Fe (Pullaro):** Los Andes lo ubica a favor de suspender las PASO (02/11).
- **Buenos Aires (Kicillof):** el 30/10 la Corte aceptó la demanda por el fondo del transporte del interior y le dio 60 días a la Nación (El Tribuno e InfoRegión).
- **La Rioja (Quintela):** cruce con Milei por el RIGI (28/10; La Red 88.3 y Acero y Roca). Se cierra el faltante «sin hecho posterior a junio».
- **Catamarca (Jalil):** recibió a Milei en la inauguración de Rio Tinto (28/10; mismas fuentes).
- **Formosa (Insfrán):** discursos del 17/10 y del 04/11 contra Milei (El Destape). Se cierra el faltante «sin hecho posterior a junio».

### Pendientes
- **Formosa:** los dos hechos tienen una sola fuente (El Destape). Falta una segunda.
- **Mendoza:** la interpretación de Memo (Cornejo ofrecería votos por las PASO a cambio de que LLA no lleve candidato propio) es del columnista y no se cargó.
- **Senadores de Tierra del Fuego:** que el diputado Tita no diera quórum el 15/10 a cambio de los anticipos sale de fuentes sin nombre (LPO). Se usa solo para el dato del anticipo.
- **El Intransigente (29/10, Weretilneck)** y la nota de El Destape del corte anterior no abrieron. Se usaron Ámbito y Neuquén Post.

## Corte del 13/11/2026 · Gobernadores
`gobernadores.json` tiene ahora `meta.actualizado` 2026-11-13. Hechos del 07/11 al 13/11/2026 (WebSearch + WebFetch).

### Cambios de categoría
- **Ninguno.** Conteo sin cambios: 6 afines, 13 neutrales y 5 opositoras.

### Hechos cargados
- **Relevamiento de El Cronista sobre las PASO (12/11):** nueve gobernadores apoyan en público eliminarlas (Jalil, Figueroa, Zdero, Valdés, Torres, Orrego, Frigerio, Sadir y Pullaro); Vidal y Llaryora estarían «dispuestos a acompañar»; Cornejo, Sáenz y Passalacqua condicionan su apoyo y Jaldo lo rechaza. La cuenta oficial llega justo a 37 votos en el Senado. Se cargó como hecho en Catamarca, Chaco, Corrientes, San Juan, Jujuy, Santa Fe, Santa Cruz, Córdoba, Neuquén, Entre Ríos y Chubut. Es una sola fuente y es un relevamiento periodístico, no declaraciones de cada gobernador. Mendoza, Salta, Misiones y Tucumán no se tocaron: ya tenían la misma posición con fecha 02/11.
- **Neuquén (Figueroa), 09/11:** convocó por Decreto 1860/2026 a elecciones provinciales el 14/02/2027. Nadia Márquez (LLA) descartó un acuerdo y anticipó candidato propio; según Infobae (13/11), en LLA «no cayó bien». Fuentes: Ámbito (09/11), Letra P (09/11) e Infobae (13/11). Sigue neutral; se actualizó `casos_dudosos`.
- **PRO (Jorge Macri, Frigerio, Torres), 12/11:** Ritondo dijo que el bloque PRO acompañará la reforma política, pero que su postura depende de esos tres gobernadores (El Cronista, 12/11). El principio de acuerdo PRO–LLA por el Presupuesto 2027 incluye la coparticipación y un crédito de la CAF para la Ciudad y la baja del IVA del huevo que impulsó Frigerio (El Cronista, Perfil y Parlamentario, 12/11).
- **Río Negro (Weretilneck), 10/11:** acotó la elección provincial a la segunda quincena de mayo o junio de 2027 y repitió su apoyo a eliminar las PASO (Diario Río Negro, 10/11; Noti-Río, 12/11).

### Pendientes
- **Formosa:** sigue faltando una segunda fuente para los hechos del 17/10 y el 04/11; la búsqueda de la semana no la encontró.
- **Ritondo y los gobernadores del PRO:** la frase sale solo de El Cronista (12/11).
- **Sin novedades con fuente en la semana:** Buenos Aires, La Pampa, La Rioja, Formosa, Santiago del Estero, Tierra del Fuego, San Luis, Mendoza, Misiones, Salta y Tucumán. Kicillof, Insfrán y Quintela coincidieron en la recepción al papa León XIV (08/11, Infobae), pero no se cargó porque no es un hecho de la relación con la Nación.
- **MDZ (12/11, reacción del Senado a la presión por las PASO)** no abrió (error del sitio). Varias notas que el buscador mostraba como de noviembre de 2026 eran en realidad de 2024 (El Ancasti sobre Kicillof y Quintela; El Cronista sobre Jorge Macri) y se descartaron.

## Corte del 06/11/2026 · transferencias
- **Fuente:** Presupuesto Abierto, consultado el 06/11/2026. Según `rest-api/ejercicio/allForVisualizaciones`, el ejercicio 2026 se actualizó el 04/11/2026: octubre ya está cerrado en la fuente. Consultas reproducidas a mano con el mismo endpoint `donde-se-gasta/2026/filter` (los scripts de `/home/claude/scripts` no estaban); respuestas crudas en el scratchpad de la sesión, no en el repo.
- **ATN de octubre 2026 = 0 pagado en las 24 jurisdicciones.** Presupuesto Abierto da 197.500 millones pagados en 2026: 184.000 a septiembre más 13.500 (Chaco 4.000, Corrientes 3.500, Entre Ríos 3.000, Misiones 3.000). [Economis, 03/11/2026](https://economis.com.ar/?p=501235) informa que en octubre no hubo ATN pagados y que esos 13.500 se devengaron el 30/10 y se pagan en noviembre. Las dos fuentes cierran provincia por provincia. Los 13.500 quedan como nota en cada provincia y se cargan en nov-2026.
- **Ventana de 12 meses:** pasa a nov-2025 a oct-2026. Sale oct-2025 (13.000: Chaco 2.000, Entre Ríos 3.000, Neuquén 3.000, San Juan 2.000, Tucumán 3.000). Total: 273.000 → 260.000. Se recalcularon `atn_pct_gasto` y `atn_por_habitante_pesos` con los mismos denominadores.
- **TNA 2026:** se actualizó el acumulado al 04/11/2026: 1.097.403 millones (antes 1.010.883 al 23/10). Municipios excluidos: 14.664. Se recalcularon `participacion_2026_pct` y `discrecionales_2026_acum_*`. TNA 2025 e indicadores `discrecionales_*` sin cambios.
- **TNA nacional de octubre:** 89.259 millones pagados (-70,2 % real interanual), según Economis, que no nombra la fuente de la serie. Se cargó en `tna_mensual_2026_millones`. El acumulado ene-oct (1.055.722) es suma propia.
- **Pendientes:** confirmar el TNA de octubre con Politikon Chaco u otra fuente; cargar los 13.500 de ATN en nov-2026 cuando cierre el mes; la apertura mensual de las TNA sigue sin poder bajarse (dgsiaf-repo con 403, API con token).

## Corte del 06/11/2026 · senadores
- **Sin cambios en `senadores.json`:** no hubo votaciones en el Senado entre el 30/10 y el 06/11/2026; Parlamentario (06/11) llama «última sesión» a la del 29/10. La reforma de Salud Mental (29/10, 42-21-0) sigue sin lista nominal: elDiarioAR solo informa los bloques (a favor: LLA, PRO, UCR, Movimiento por Misiones, Primero los Salteños, Despierta Chubut, Provincias Unidas y Movere; en contra: Justicialismo, Independencia y Convicción Federal). Los votos no se deducen por bloque, así que no se incorpora. No se corrió `build_senadores.py` y el JSON no se tocó.
- **Pendientes:** acta o lista nominal de Salud Mental (senado.gob.ar sigue con 403 desde la shell, 06/11/2026); siguen los faltantes de arriba (Inocencia Fiscal I y II, pliegos de julio y agosto).

## Corte del 13/11/2026 · transferencias
- **Fuente:** Presupuesto Abierto, consultado el 13/11/2026. El ejercicio 2026 se actualizó el 11/11/2026 (`rest-api/ejercicio/allForVisualizaciones`). El ATN pagado de 2026 sigue en 197.500 millones: no hubo giros de ATN después de los 13.500 de comienzos de noviembre.
- **Distribución de los 13.500 (pagados a comienzos de noviembre):** Chaco 4.000, Corrientes 3.500, Entre Ríos 3.000 y Misiones 3.000. La confirman Politikon Chaco con datos de la DNAP ([Diario Río Negro/NA, 04/11](https://www.rionegro.com.ar/economia/cuatro-provincias-recibieron-atn-en-el-inicio-de-noviembre-como-se-distribuye-el-reparto-en-2026-4784202/); [El Argentino Diario, 05/11](https://elargentinodiario.com.ar/politica/05/11/2026/atn-noviembre-corrientes-chaco-entre-rios-misiones-politikon/)) y Nadin Argañaraz sobre Presupuesto Abierto ([Economis, 04/11](https://economis.com.ar/nacion-reactivo-los-atn-en-noviembre-y-giro-9-500-millones-a-misiones-corrientes-y-entre-rios/)). Coincide provincia por provincia con Presupuesto Abierto. Economis titula «9.500 millones a tres provincias» porque deja afuera a Chaco en el título; el cuerpo da los cuatro montos.
- **Cómo se cargó:** en cada provincia, `atn.nov_2026_parcial_millones` (valor al 11/11, con fuentes; 0 en las otras 20) y `atn.acumulado_2026_al_11_11_millones`; en el total nacional, `totales_nacionales.atn_2026_nov_parcial_millones`; en `meta`, `control_2026_11_13` y `actualizado` = 2026-11-13. **No cambian** la ventana de 12 meses (nov-2025 a oct-2026), `total_12m_millones` ni los indicadores: noviembre no cerró.
- **Pendientes:** al cierre de noviembre, pasar el mes a `por_mes_millones["2026-11"]` y mover la ventana a dic-2025 a nov-2026 (sale nov-2025, que es 0 en las 24; el total quedaría en 273.500 si no hay más giros), y recalcular `atn_pct_gasto` y `atn_por_habitante_pesos`. Siguen pendientes la confirmación del TNA de octubre con Politikon y la apertura mensual de las TNA.

## Corte del 13/11/2026 · senadores
- **Sin cambios en `senadores.json`:** no hubo sesiones en el recinto del Senado entre el 07 y el 13/11/2026. Noticias Argentinas (12/11) ubica la próxima sesión, con la ley de Discapacidad, el jueves de la semana siguiente; Infobae (12/11) y Perfil (13/11) no registran sesiones en la semana. No se corrió `build_senadores.py`.
- **Pendientes:** sigue sin lista nominal la reforma de Salud Mental (29/10, 42-21-0); la búsqueda de la semana no encontró ninguna lista uno por uno y senado.gob.ar sigue con 403 desde la shell (13/11/2026). Siguen los faltantes de arriba.

## Corte del 20/11/2026 — transferencias
- **Fuente:** Presupuesto Abierto, consultado el 20/11/2026 con el mismo endpoint documentado (`donde-se-gasta/2026/filter`). El ejercicio 2026 se actualizó el 18/11/2026 (`rest-api/ejercicio/allForVisualizaciones`). Las respuestas crudas quedaron en el scratchpad de la sesión, no en el repo.
- **ATN:** el ATN pagado de 2026 sigue en 197.500 millones y coincide provincia por provincia con `atn.acumulado_2026_al_11_11_millones`. No hubo giros nuevos después de los 13.500 de comienzos de noviembre. La búsqueda en prensa del 13 al 20/11 tampoco encontró giros nuevos: solo notas sobre esos 13.500. Noviembre no cerró, así que no cambian la ventana de 12 meses (nov-2025 a oct-2026), `total_12m_millones` ni los indicadores `atn_*`. Se agregó `meta.control_2026_11_20`.
- **TNA 2026:** se actualizó el acumulado al 18/11/2026: 1.103.931,4 millones, contra 1.097.403,1 al 04/11 (+6.528,3). Municipios excluidos: 14.689,6. Subieron Salta (+3.299,6), Catamarca (+1.362,5), Córdoba (+767,6), Chaco (+319,2), Jujuy (+287,7), Santiago del Estero (+148,7), CABA (+127,3), Neuquén (+92,0), Formosa (+50,5), Entre Ríos (+42,6) y Mendoza (+30,7). Las demás no cambian. Se recalcularon `tna.acumulado_2026_millones`, `sin_atn_2026_millones`, `por_partida_2026_millones`, `participacion_2026_pct` y `indicadores.discrecionales_2026_acum_*` con los mismos denominadores. En `totales_nacionales.tna_presupuesto_abierto` se agregaron los campos `*_al_18_11`. TNA 2025 e indicadores `discrecionales_*` sin cambios.
- **TNA nacional de octubre confirmado:** 89.259 millones pagados (-70,2 % real interanual, -45 % contra septiembre). Ahora lo atribuye a Politikon Chaco una segunda fuente, [Contexto Tucumán, 04/11/2026](https://www.contextotucuman.com/nota/427467/fuerte-torniquete-fiscal-las-transferencias-discrecionales-a-tucuman-cayeron-un-93-9_por_ciento-en-octubre.html), además de Economis (03/11). Se agregó a `tna_fuentes` y se ajustó `tna_nota`.

### Pendientes
- Al cierre de noviembre (próximo corte o cuando Presupuesto Abierto y Politikon publiquen el mes):
  - pasar noviembre a `por_mes_millones["2026-11"]`;
  - mover la ventana a dic-2025 a nov-2026 (273.500 si no hay más giros);
  - recalcular `atn_pct_gasto` y `atn_por_habitante_pesos`.
- La apertura mensual de las TNA por provincia sigue sin poder bajarse: dgsiaf-repo da 403 y la API pide token.

## Corte del 20/11/2026 — senadores
- **Revisión desde el 25/10/2026 (último `meta.actualizado`):** en ese lapso hubo dos sesiones del Senado con votaciones, el 29/10 y el 19/11. Ninguna tiene acta oficial ni lista nominal completa publicada, así que **no se agregó ninguna votación a `senadores.json`**. No se corrió `build_senadores.py`: depende de `raw/*.txt`, que no está en el repo (las rutas apuntan a `/home/claude/sociopolitica/...`). Solo se cambió `meta.actualizado` a 2026-11-20 y se sumó una advertencia en `meta.advertencias`.
- **29/10/2026, Salud Mental (42-21-0):** sigue sin lista nominal. Solo hay bloques (elDiarioAR).
- **19/11/2026, Propiedad Privada, sanción con los cambios de Diputados (42-26-0; A24, La Nación, Diario Río Negro):** el gobierno votó afirmativo. **No hay lista nominal completa**; las notas «uno por uno» que aparecen en los buscadores son de la media sanción de agosto (37-33). Los votos individuales publicados, que no se cargaron, son estos:
  - Catamarca: Fama A, Andrada A, Corpacci N ([FM Open, 20/11](https://fm-open.com.ar/2026/11/20/el-senado-aprobo-la-ley-de-propiedad-privada-como-votaron-los-representantes-de-catamarca/)).
  - Neuquén: Márquez A, Cervi A, Corroza N. Río Negro: Fullone A, Soria N, Marks N ([Mejor Informado](https://www.mejorinformado.com/nacionales/leyes-discapacidad-propiedad-privada-votaron-senadores-neuquen-rio-negro_1795193825) y [La Tecla Patagonia](https://www.lateclapatagonia.com.ar/102406-propiedad-privada-como-votaron-los-patagonicos-y-que-impacto-tendra-en-la-region), que coinciden).
  - Santa Cruz: A. Kirchner N, Carambia N, Gadano N. Chubut: Cristina A, Terenzi A, Linares N (solo La Tecla Patagonia).
  - Por bloque (Radio Franca/NA): a favor LLA, UCR, PRO, Despierta Chubut, Provincias Unidas, Convicción Federal y Movimiento por Misiones; en contra el bloque Justicialista, Moveré Santa Cruz, La Neuquinidad, Primero los Salteños, Frente Cívico de Santiago del Estero y Justicia Social.
- **19/11/2026, Discapacidad (71-0-0):** unánime. El único ausente (Fernández Sagasti) sale solo de Perfil. No se carga: la lista nominal no está publicada; habría que deducirla del único ausente, que tiene una sola fuente. Además sería una votación casi unánime, que no entra en el índice de las disputadas.
- **Otras votaciones del 19/11 sin nominal:** Tratado de Patentes (PCT), 47-22-0; cabotaje y marina mercante (media sanción), 42-24; Ley Joaquín, 68 afirmativos.

### Pendientes
- **Listas nominales:** Propiedad Privada (sanción, 19/11), Salud Mental (29/10) y, si se decide incluirlas, Patentes y cabotaje (19/11). Hace falta el acta oficial de senado.gob.ar o una lista de prensa completa verificada en dos medios.
- **Carta Orgánica del BCRA en el Senado (24/09/2026):** es anterior al 25/10, pero no figura en la tabla de votaciones incluidas ni en la de excluidas. Hay que revisar si hubo votación nominal.
- **`raw/` y scripts:** para volver a correr `build_senadores.py`, hay que recuperar la carpeta `raw/` y corregir las rutas.
- Siguen los faltantes de arriba (Inocencia Fiscal I y II, pliegos de julio y agosto).

## Corte del 20/11/2026 — gobernadores
`gobernadores.json` tiene ahora `meta.actualizado` 2026-11-20. Hechos del 14/11 al 20/11/2026 (WebSearch + WebFetch).

### Cambios de categoría
- **Ninguno.** Conteo sin cambios: 6 afines, 13 neutrales y 5 opositoras. Lectura propia: dejar sin quórum una sesión (Córdoba, Santa Fe, Catamarca) y firmar con disidencias el Presupuesto (Catamarca, Tucumán) encaja en «neutral»: acompañan algunas iniciativas y se oponen a otras.

### Hechos cargados
- **Córdoba (Llaryora) y Santa Fe (Pullaro), 18/11:** sus diputados de Provincias Unidas no se sentaron y la sesión del oficialismo por la ley Malvinas y el Banco Central se cayó por falta de quórum (126 de 129), en reclamo por el Consejo de la Magistratura, los biocombustibles y el Presupuesto 2027 ([Perfil Córdoba](https://perfil.com/cordoba/llaryora-y-pullaro-dejaron-al-gobierno-sin-quorum-en-diputados-y-endurecieron-sus-reclamos-asstd5X43x3c), [Contexto Tucumán](https://www.contextotucuman.com/nota/428774/diputados-el-oficialismo-no-consiguio-quorum-y-se-cayo-la-sesion-por-la-ley-malvinas-y-la-reforma-del-banco-central.html), [Perfil](https://perfil.com/politica/la-pelea-por-el-consejo-de-la-magistratura-biocombustibles-y-quejas-de-los-aliados-por-que-se-cayo-la-sesion-de-la-ley-malvinas-aEdaW8m56MUP) y [El Litoral](https://www.ellitoral.com/politica/provinciasunidas-leydebiocombustibles-giselascaglia-quorum-santafe-biocombustibles_0_HTFjVxey0K.html), 18/11). En Córdoba se suma que Vigo firmó en disidencia el dictamen de las PASO y lo llamó «una pésima ley» (Parlamentario, 17/11; Perfil, 18/11).
- **Catamarca (Jalil), 17-18/11:** Nóblega firmó con disidencias el dictamen del Presupuesto (Parlamentario y Perfil, 17/11) y, según Perfil (18/11), los tres diputados de Jalil no dieron quórum el 18/11.
- **CABA (Jorge Macri), Entre Ríos (Frigerio) y Chubut (Torres), 17/11:** participaron de la Mesa Ejecutiva del PRO que resolvió acompañar la suspensión de las PASO y pidió Ficha Limpia (Perfil e iProfesional, 17/11).
- **Salta (Sáenz), 16/11:** Decreto 762, elecciones provinciales el 16/05/2027 (TodoJujuy, 16/11; Noticias NQN, 17/11). El Ancasti (14/11) lo ubica a favor de suspender las PASO nacionales; antes, Los Andes (02/11) decía que condicionaba su apoyo. Se cargó como dato del medio.
- **Tucumán (Jaldo), 17/11:** Independencia firmó con disidencias el dictamen del Presupuesto (Parlamentario y Perfil); sigue en contra de suspender las PASO según El Ancasti (14/11) y La Política Online (12/11).
- **San Juan (Orrego), 17/11:** Producción y Trabajo firmó el dictamen del Presupuesto sin disidencias (Parlamentario y Perfil).
- **Mendoza (Cornejo), 18/11:** el senador Rodolfo Suárez firmó el dictamen de las PASO (Perfil y Diario Panorama, 18/11). Según El Ancasti (14/11), su voto dependía de un acuerdo con Cornejo. El dictamen del Presupuesto exime de impuestos a la Sociedad de Transporte de Mendoza (Parlamentario, 17/11).
- **Corrientes (Valdés), 18/11:** Vischi, que había hablado con Valdés y Cornejo, firmó el dictamen de las PASO; Espínola, en disidencia simple (Diario Panorama y Perfil, 18/11).

### Pendientes
- **Sin novedades con fuente en la semana:** Buenos Aires, Formosa, La Pampa, La Rioja, Santiago del Estero, Tierra del Fuego, San Luis, Chaco, Santa Cruz, Jujuy, Neuquén, Río Negro y Misiones. La entrevista de Sadir (Jujuy) que circuló el 18/11 (Perfil) es de septiembre: no se cargó.
- **Misiones:** el diputado Herrera Ahuad (Argentina Federal) no firmó el dictamen del Presupuesto y Argentina Federal no dio quórum el 18/11 (Perfil), pero no se encontró una fuente que vincule ese bloque con Passalacqua: no se cargó.
- **Catamarca:** la ausencia de sus diputados el 18/11 tiene una sola fuente (Perfil).
- **Formosa:** sigue faltando una segunda fuente para los hechos del 17/10 y el 04/11.
- **Kicillof:** el acto en Palpalá (Jujuy) del 31/10 (iProfesional) es anterior al período y no se había cargado; queda para revisar.
- **iProfesional (18/11)** sobre la caída de la sesión no abrió (permiso no respondido).

## Corte del 27/11/2026 — senadores
- **Votación nueva computada: suspensión de las PASO 2027** (26/11/2026, media sanción en general, 43-29-0-0, `paso-2027`, disputada). Lista nominal de prensa: El Día (26/11), Ámbito y Elonce (26/11), que coinciden; totales también en Parlamentario y La Nación. Sin acta oficial. Se cargó a mano en `senadores.json` (no se corrió `build_senadores.py`, que depende de `raw/`) con la misma regla: se agregó el voto a cada senador y se recalcularon los porcentajes y los promedios provinciales. Antes de agregarla se comprobó que los porcentajes guardados coinciden con los recalculados.
- **Claudia López (LLA, La Rioja):** votó a favor y ocupa la banca de Juan Carlos Pagotto, pero no está en la nómina del archivo; su voto no se computa hasta cargar su alta (con fecha de jura). Pagotto queda sin voto en esta votación.
- **Ninguna provincia cambia de categoría:** 15 afines, 8 neutrales y 1 opositora (índice general); 13, 7 y 4 en el de solo disputadas.

### Pendientes
- Alta de Claudia López en la nómina y criterio para el promedio de La Rioja.
- Listas nominales de Propiedad Privada (19/11) y Salud Mental (29/10); Carta Orgánica del BCRA en el Senado (24/09).

## Corte del 27/11/2026 — gobernadores
- **Sin cambios de categoría** (6 afines, 13 neutrales y 5 opositoras). Lectura propia: dar quórum para el Presupuesto y votar en contra del oficialismo en el capítulo de universidades encaja en «neutral».
- **Hechos cargados:** para las 24 jurisdicciones, cómo votaron sus senadores la suspensión de las PASO (El Día y Elonce, 26/11). Además: quórum de Provincias Unidas, Catamarca, Tucumán, San Juan, Garrido, Maureira y Capozzi para el Presupuesto (La Posta Diario, 26/11); voto de los diputados de Pullaro, Llaryora, Jaldo, Jalil y Sáenz por el texto opositor de universidades (El Cronista, 27/11, una sola fuente); créditos de Fonplata con garantía nacional por US$347 millones para Catamarca (92), Chaco (90), Jujuy (105) y Río Negro (60) (El Economista y El Argentino Diario, 26/11); menciones de Santilli en su informe del 25/11 a Kicillof, Ziliotto, Sáenz y Corrientes (Diario Río Negro); acuerdo del PRO que incluye la deuda de coparticipación con CABA (Infobae, 26/11); convocatoria a elecciones en Chubut (El Chubut y La Opinión Austral).
- **Discrepancias:** Letra P dice que los diputados de Jalil votaron en contra del Presupuesto en general y El Cronista que votaron el texto opositor de universidades; en Misiones, La Nación dice que sus diputados se negaron a dar quórum y La Posta que Argentina Federal aportó 2 bancas (no se cargó).

### Pendientes
- Declaraciones propias de los gobernadores en la semana: no se pudieron buscar por el cupo de búsquedas web.
- Votación nominal del Presupuesto en Diputados, para confirmar cómo votó cada bloque provincial.

## Corte del 27/11/2026 — transferencias
- **ATN:** Presupuesto Abierto (ejercicio 2026 actualizado el 25/11/2026, consulta del 27/11 con el mismo endpoint y filtro) da 199.500 millones pagados en 2026, contra 197.500 al 18/11. La diferencia es un giro de 2.000 millones a **Santa Cruz** (acumulado 8.000), que se sumó a su parcial de noviembre y al total nacional de noviembre (15.500). No tiene confirmación periodística: la búsqueda en prensa no se pudo hacer por el cupo de búsquedas web. Se agregó `acumulado_2026_al_25_11_millones` en cada provincia. Noviembre no cerró: la ventana de 12 meses y los indicadores no cambian.
- **TNA 2026:** no se actualizó en este corte (sigue al 18/11/2026).

### Pendientes
- Al cierre de noviembre: pasar el mes a `por_mes_millones["2026-11"]`, mover la ventana a dic-2025–nov-2026 y recalcular los indicadores `atn_*`.
- Actualizar el acumulado de TNA 2026 al 25/11.
- Confirmar en prensa el ATN a Santa Cruz.

## Corte del 04/12/2026 — senadores
- **Sin votaciones nominales nuevas** (no hubo sesiones en el recinto entre el 28/11 y el 04/12). La votación del Senado sobre la Carta Orgánica del BCRA (24/09, 46-22) se cargó en `congreso/votaciones.json`, pero sin lista nominal no se computa.

### Pendientes
- Alta de Claudia López en la nómina; listas nominales de Propiedad Privada (19/11), Salud Mental (29/10) y Carta Orgánica del BCRA (24/09).

## Corte del 04/12/2026 — gobernadores
- **Sin cambios de categoría** (6 afines, 13 neutrales y 5 opositoras).
- **Hechos cargados:** Córdoba y Santa Fe, biocombustibles en el temario de extraordinarias, según Tiempo Argentino por presión de los dos gobernadores (una sola fuente para el motivo; el temario lo confirma iProfesional); Santa Fe, calendario electoral 2027 por decreto (La Capital y Noticias NQN, 01/12).
- **Sin hechos fechados en la semana** para Kicillof, Torres, Ziliotto, Quintela, Insfrán, Melella, Vidal, Zamora, Jorge Macri, Orrego, Valdés, Weretilneck y Frigerio.

## Corte del 04/12/2026 — transferencias
- **ATN, noviembre cerrado:** Presupuesto Abierto (ejercicio 2026 actualizado el 02/12/2026; consulta del 04/12 con el mismo endpoint y filtro) sigue dando 199.500 millones pagados en 2026, igual que al 25/11. Noviembre cierra con 15.500: Chaco 4.000, Corrientes 3.500, Entre Ríos 3.000, Misiones 3.000 y Santa Cruz 2.000. Se pasó a `por_mes_millones["2026-11"]`, se movió la ventana a dic-2025–nov-2026 (sale nov-2025, que era 0 en todas) y se recalcularon `atn_12m_millones` (275.500) y los indicadores `atn_*`.
- **Devengado sin pagar:** 13.000 millones (Corrientes 2.000, Jujuy 2.000, Misiones 5.000 y Santa Fe 4.000). Con el criterio de octubre, se cargan en el mes en que se paguen. Sin confirmación periodística.
- **TNA 2026:** no se actualizó (sigue al 18/11/2026).

### Pendientes
- Confirmar en prensa el ATN a Santa Cruz (noviembre) y los devengados de fines de noviembre.
- Actualizar el acumulado de TNA 2026.

## Corte del 11/12/2026 — senadores
- **Sin votaciones nominales nuevas** (no hubo sesiones en el recinto entre el 05 y el 11/12).

## Corte del 11/12/2026 — gobernadores
- **Sin cambios de categoría** (6 afines, 13 neutrales y 5 opositoras).
- **Hechos cargados:** Kicillof, críticas a la política económica en La Plata (09/12, Letra P); Pullaro, Llaryora, Jalil, Zdero y Poggi, acto RIGI con Santilli y Caputo en San Isidro (02/12, Perfil, que lo vincula con la búsqueda de votos para el Presupuesto y las PASO).
- **Sin hechos fechados en la semana** para el resto. iProfesional (07/12) informa «preocupación entre gobernadores» por el cambio en el financiamiento de ARCA, sin nombres.

## Corte del 11/12/2026 — transferencias
- **ATN:** Presupuesto Abierto (ejercicio 2026 actualizado el 08/12/2026; consulta del 11/12 con el mismo endpoint y filtro) sigue dando 199.500 millones pagados y 212.500 devengados: sin giros pagados en diciembre al 08/12. Sin cambios en la ventana ni en los indicadores; se agregó `meta.control_2026_12_11`.

### Pendientes
- Confirmar en prensa el ATN a Santa Cruz (noviembre) y los 13.000 millones devengados sin pagar.
- Actualizar el acumulado de TNA 2026.
- Alta de Claudia López en la nómina; listas nominales de Propiedad Privada (19/11), Salud Mental (29/10) y Carta Orgánica del BCRA (24/09).

## Corte del 18/12/2026 — senadores
- **Votación nueva computada: Presupuesto 2027, revisión del Senado con cambios** (17/12/2026, en general, 44-27-1-0, `presupuesto-2027-senado`, disputada). Listas nominales de Noticias Argentinas (18/12, reproducida por El Día) y Minutouno (17/12), que coinciden nombre por nombre. Totales también en Página/12, A24 y C5N; La Nación informa 44-25-1 (discrepancia anotada). Sin acta oficial. Se cargó con el mismo recálculo manual que la de las PASO; antes se comprobó que los porcentajes guardados coinciden con los recalculados.
- **Abstención:** Alejandra Vigo (Córdoba). **Claudia López** votó a favor pero sigue sin alta en la nómina: su voto no se computa.
- **Ninguna provincia cambia de categoría:** 15 afines, 8 neutrales y 1 opositora (índice general); 13, 7 y 4 en el de solo disputadas.
- **Otras votaciones del 17/12 no computadas:** Súper RIGI (42-28-0, vuelve a Diputados), Ley Hojarasca (sancionada, 40-27-1) y 4 pliegos judiciales (66-1): sin lista nominal encontrada.

### Pendientes
- Alta de Claudia López en la nómina (fecha de jura); listas nominales de Propiedad Privada (19/11), Salud Mental (29/10) y Carta Orgánica del BCRA (24/09): no se pudieron buscar por el cupo de búsquedas web del turno.

## Corte del 18/12/2026 — gobernadores
- **Sin cambios de categoría** (6 afines, 13 neutrales y 5 opositoras).
- **Hechos cargados:** en las 24 jurisdicciones, cómo votaron sus senadores el Presupuesto 2027 (Noticias Argentinas y Minutouno). Además: voto de los diputados de Jalil (en contra), Jaldo y Orrego (a favor) y Passalacqua (en contra del capítulo PASO) en la reforma electoral del 16/12 (El Ancasti, Minutouno, C5N); dictamen del procurador Casal contra una nueva reelección de Insfrán (15/12; El Ancasti y Palabras del Derecho); decreto de Passalacqua con elecciones el 04/04/2027 (Parlamentario y El Norte, 18/12); Neuquén, según Infobae (18/12), sin candidato propio de LLA y con apoyo de Figueroa a la reelección de Milei (una sola fuente; se anotó en `casos_dudosos`); adenda de Santiago del Estero por la autovía de la RN 9 y convenio de La Pampa con la ANSES por $53.000 millones (Cholila Online, 04/12, una sola fuente cada uno).

### Pendientes
- Declaraciones propias de la semana de Valdés, Melella, Poggi, Quintela y Sáenz: no se encontraron.
- Segunda fuente para lo de Neuquén (Infobae) y para los hechos de Formosa del 17/10 y 04/11.
- La búsqueda quedó incompleta por el cupo de búsquedas web del turno.

## Corte del 18/12/2026 — transferencias
- **ATN:** Presupuesto Abierto (ejercicio 2026 actualizado el 16/12/2026; consulta del 18/12 con el mismo endpoint y filtro) da 212.500 millones pagados en 2026, igual al devengado. Se pagaron los 13.000 millones devengados el 30/11: Corrientes 2.000, Jujuy 2.000, Misiones 5.000 y Santa Fe 4.000. Coincide con [Eduardo German, 16/12](https://www.eduardogerman.com.ar/2026/12/16/atn-nacion-reparto-13000-millones-cuatro-provincias-la-rioja-sigue-en-cero-2026/) (datos de Nadin Argañaraz/IARAF), que ubica los pagos en la semana del 07 al 11/12. Se cargaron `atn.dic_2026_parcial_millones` y `atn.acumulado_2026_al_16_12_millones` en cada provincia y `totales_nacionales.atn_2026_dic_parcial_millones`. Diciembre no cerró: la ventana (dic-2025–nov-2026) y los indicadores no cambian.
- **Santa Cruz, noviembre (2.000 millones):** confirmado en prensa por Politikon Chaco ([Chaco Día por Día, 04/12](https://chacodiapordia.com/las-transferencias-no-automaticas-a-provincias-cayeron-en-noviembre-424-interanual/); [BAE Negocios, 07/12](https://www.baenegocios.com/economia/santilli-distribuyo-200-000-millones-de-atn-en-2026-pero-dejo-930-000-millones-sin-repartir/)). Según Politikon, las TNA cayeron 42,4 % real interanual en noviembre (no se cargó el monto nacional: no se leyó la cifra en pesos).

### Pendientes
- Al cierre de diciembre: pasar el mes a `por_mes_millones["2026-12"]`, mover la ventana a ene-2026–dic-2026 y recalcular los indicadores `atn_*`.
- Actualizar el acumulado de TNA 2026 (sigue al 18/11) y cargar el TNA nacional de noviembre.
