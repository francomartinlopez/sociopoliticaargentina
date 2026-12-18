# Fuentes y faltantes · datos/congreso

Actualizado: 2026-11-20. Cada número de `votaciones.json` y `ejecutivo.json` lleva su URL al lado. Este archivo resume de dónde salió todo y qué falta.

## Fuentes usadas

**Oficiales**
- Senado, prensa: https://www.senado.gob.ar/prensa/23921/noticias (74 pliegos, 04/06/2026) · https://www.senado.gob.ar/prensa/24088/noticias (29 pliegos, 16/07/2026)
- HCDN, actas de votación: https://votaciones.diputados.gob.ar/pdf/acta/5672. La herramienta bloqueó el resto del sitio, así que no se pudieron leer otras actas.
- **Base Infoleg de Normativa Nacional** (Ministerio de Justicia, datos.jus.gob.ar, dataset d9a963ea-8b1d-4ca3-9dd9-07a4773e8c23, recurso bf0ec116-ad4e-4572-a476-e57167a84403, act. 05/10/2026): de ahí sale la serie mensual de DNU firmados. Detalle en la sección «DNU firmados por mes» más abajo.
- argentina.gob.ar/normativa (`/normativa/nacional/norma-<id>/texto`): textos completos de los decretos, usados para validar la clasificación de Infoleg. El Boletín Oficial y servicios.infoleg.gob.ar siguen bloqueados.

**Observatorios y verificadores**
- ODCL, Universidad Austral: informes de sep. 2024 y oct. 2025 y comunicado de feb. 2026, con conteos anuales de DNU, la lista de DNU rechazados y las leyes vetadas e insistidas en 2025.
- Chequeado: ranking de DNU (base SAIJ, act. 30/09/2025), lista de vetos (act. 12/09/2025), ranking de vetos (act. 15/09/2025) y notas de sesiones.
- ACIJ, «De la excepción a la regla» (DNU 2011–2024), consultado a través de Hoy Día (07/10/2025). No se encontró el PDF original.
- Dir. de Información Parlamentaria de HCDN (vía La Nación, 30/08/2024) y Noticias Argentinas (24/08/2025): vetos e insistencias históricas.

**Prensa (cruce de al menos dos medios por votación cuando fue posible)**
La Capital, Los Andes, El Economista, Ámbito, Chequeado, Noticias NQN, Diario de Cuyo, Tiempo de San Juan, BAE Negocios, Canal 26, C5N, La Nación, Infobae, La Gaceta, Palabras del Derecho, Al Día Argentina (Microjuris), El Ancasti, Memo, Bloomberg Línea, iProfesional, Parlamentario, Diario Panorama, Primera Edición, ANBariloche, Aire de Santa Fe, A24, MDZ, Hoy Día, Tiempo Argentino y otros. Las URL exactas están en cada registro.

## Correcciones al index.html actual
1. **Propiedad Privada:** Diputados la aprobó el 21/10/2026 con 124-119-6, con cambios (restituye la Ley de Tierras Rurales 26.737), y vuelve al Senado. La nota «Diputados todavía no la trató» quedó vieja.
2. **DNU rechazados por ambas cámaras:** no es solo el 656/2024. El **DNU 340/2025** (marina mercante y huelga) también cayó: Diputados lo rechazó el 06/08/2025 y el Senado el 21/08/2025, con 55 votos por el rechazo.
3. **Financiamiento universitario 2024:** la insistencia en Diputados fue 160-84-5 en las dos fuentes, no 160-85.
4. **Propiedad Privada en el Senado:** las notas fechan la sesión el jueves 6/8/2026, no el 7/8; las crónicas se publicaron en la madrugada del 7.

## Discrepancias registradas (detalle en el campo `discrepancias`)
- Paquete fiscal en Diputados (28/06/2024): Chequeado da 144-108-3 en general; Diario Panorama da 136-116-3, que según Chequeado corresponde a Ganancias.
- Emergencia en discapacidad en Diputados: 148-71-3 (El Ancasti, Memo), 143 (ANBariloche) o 149 (Los Andes).
- Emergencia en discapacidad en el Senado: 56-0 (BAE, Microjuris) o 55 (Noticias NQN).
- Garrahan en el Senado (sanción): 62-8 (C5N, Blog del Contador, Primera Edición) o 60-8 (Ámbito).
- Insistencia universitaria en Diputados (2025): 174-67-2 (El Economista, epígrafe de Los Andes) o 175 (cuerpo de la nota de Los Andes).
- Mercosur–UE en el Senado: 69-3. Forbes suma 3 abstenciones, lo que da 75 votos para 72 bancas: es imposible.
- Bloque de pliegos del 27/08/2026: 66 (Infobae, La Gaceta) o 67 votos (Palabras del Derecho).
- Número del DNU de la SIDE: 656/2024. Algunos medios escribieron 256 o 565 por error.
- Senado 656/2024: Palabras del Derecho invierte las etiquetas; tres medios coinciden en 49 por el rechazo y 11 a favor del decreto.
- DNU de A. Fernández: 177 (Chequeado) o 179 (ODCL). Vetos de A. Fernández: 13 (Chequeado) o 12 (DIP-HCDN). DNU de CFK en 2007–2015: 78 (Chequeado) u 81 (ODCL). DNU de Macri: 71, aunque Chequeado escribe 78 en un párrafo.
- Fecha de publicación del veto 534/2025: 04/08/2025 (Chequeado) o 06/08/2025 (Microjuris).

## Faltantes
- **DNU firmados en oct. 2026:** quedan fuera del corte de la Base Infoleg (último BO cargado: 30/09/2026). El DNU 1157/2026 es de ese mes.
- **Total de DNU de 2026:** no hay un conteo publicado para cruzarlo. La Base Infoleg, ya validada, da 29 entre enero y septiembre (por fecha de firma).
- **DNU validados o rechazados:** solo están los casos documentados (70/2023, 656/2024, 179/2025 y 340/2025). No hay un conteo exhaustivo de la Bicameral ni de las cámaras; puede haber otras validaciones de una sola cámara que no se encontraron.
- **Votos de Diputados sobre el DNU 340/2025:** no se publicaron. Del Senado solo se conocen los 55 votos por el rechazo.
- **Senado y DNU 179/2025 (FMI):** no se encontró votación.
- **Vetos de 2026:** no se encontró ninguno, pero tampoco una fuente que confirme cero; por eso van como null.
- **Insistencia del ATN en Diputados:** no se encontró votación. El ODCL lo cuenta como no insistido.
- **Bahía Blanca:** la insistencia del Senado (10/07/2025, 51 afirmativos) tiene una sola fuente.
- **Pliegos de sep. y oct. 2026:** no se encontraron sesiones. Tampoco el detalle de los 7 pliegos que faltan para llegar a los 177 que informa La Gaceta (74 + 29 + 67 = 170).
- **Abstenciones sin publicar:** Senado en Ley Bases (12/06/2024) y paquete fiscal (13/06/2024); Penal Juvenil en Diputados (0 implícito por el conteo de ausentes); Mercosur–UE y Propiedad Privada en el Senado.
- **Ausentes:** solo se cargaron donde una fuente los publica.
- **Eliminación de las PASO 2027:** no se votó. Al 21/10/2026 sigue en el Senado sin dictamen.

## DNU firmados por mes (Base Infoleg) · agregado 2026-10-25
- **Fuente:** Base Infoleg de Normativa Nacional (ZIP del 05/10/2026; CSV generado el 01/10/2026). **Corte:** último Boletín Oficial cargado el 30/09/2026 y última fecha de sanción el 29/09/2026. Septiembre está completo: 294 decretos cargados ese mes. Octubre de 2026 queda en null.
- **Criterio:** `tipo_norma = "Decreto"` y `clase_norma = "DNU"` (la base no tiene un tipo «Decreto de Necesidad y Urgencia»: el marcador va en `clase_norma`), firmados desde el 10/12/2023. Se cuenta por **mes de firma** (`fecha_sancion`) → `serie_mensual[].dnu_firmados`. La misma lista contada por mes de publicación en el BO está en `dnu_publicados_mensual`.
- **Validación con el texto completo** (argentina.gob.ar/normativa): se leyeron los 116 DNU marcados y los 3.229 decretos no marcados del período. Se buscó la fórmula «en acuerdo general de ministros decreta», la invocación del art. 99 inc. 3 y la cita de la Ley 26.122. Correcciones:
  - **se excluye el 44/2026** (nomenclatura del Mercosur): Infoleg lo marca DNU, pero se dicta por el art. 99 inc. 1 y el art. 664 del Código Aduanero, sin acuerdo de ministros;
  - **se agregan el 493/2025** (marco regulatorio de agua potable de AySA), **el 521/2025** (ejercicios militares) y **el 867/2026** (modificación del Presupuesto 2026): son DNU con la fórmula completa, pero Infoleg no los marca;
  - el 302/2024 es DNU aunque el texto escribe «MNISTROS»;
  - el 254/2024 lleva acuerdo de ministros, pero es una promulgación parcial (art. 80 CN): no se cuenta;
  - el 28/2023 figura con sanción el 13/11/2023, cosa imposible por la numeración (la serie 2023 se reinició el 10/12). Se cuenta en dic. 2023 por su publicación del 13/12.
- **Casos de control:** 70/2023, 656/2024, 179/2025, 340/2025 y 681/2026 son DNU. El 681/2025 no lo es: es la promulgación de la Ley 27.793.
- **Totales por año de firma:** 2023 (desde el 10/12): 7 · 2024: 47 · 2025: 35 · 2026 (ene–sep): 29. **Por año de publicación:** 7 · 47 · 33 · 31. La diferencia entre los dos criterios son el 941 y el 942/2025, firmados el 31/12/2025 y publicados el 02/01/2026.
- **Cruce con el ODCL (U. Austral):** coincide en 2023 (7), 2024 (47) y 2025 (35); en los cortes acumulados del 10/09/2024 (39), el 23/09/2024 (42) y el 08/07/2025 (76); y en el detalle de dic. 2025 a feb. 2026 (2, 8 y 1). Sin las correcciones, Infoleg daba 33 en 2025 y 9 en ene. 2026.
- **Cruce con Chequeado (base SAIJ):** la lista suma 48 al 12/11/2024, contra 46 de Chequeado, y 83 al 30/09/2025, contra 82. No se identificaron las normas que explican la diferencia.
- **En `ejecutivo.json`:** `serie_mensual[].dnu_firmados` y `dnu_firmados_detalle`, `meta.dnu_firmados_fuente`, `meta.granularidad.dnu_firmados`, `dnu_publicados_mensual` y `dnu_lista` (número, fecha de firma, fecha del BO, título, tema y URL de cada uno). El resto de los campos no se tocó.
- **Scripts:** `/home/claude/scripts/dnu_extract.py`, `dnu_scan_texts.py`, `dnu_verify.py`, `dnu_update.py` y `dnu_cum.py`.

## Corte del 30/10/2026
- **Nueva votación:** reforma de la Ley de Salud Mental (proyecto del Ejecutivo), media sanción del Senado el 29/10/2026 (votada en la madrugada del 30) con 42-21-0. Fuentes: Parlamentario (0 abstenciones), El Intransigente, Información Regional y Desarrollo Zonal. No hay lista nominal ni ausentes publicados. En la misma sesión se aprobaron el RIIR, el mercado voluntario de carbono y otros proyectos, sin votos publicados (no se cargan).
- **PASO 2027:** sigue sin dictamen en el Senado; el Gobierno postergó la comisión por falta de votos y el bloque PRO se opone (El Liberal, 18/10; La Nación, 30/10).
- **Presupuesto 2027:** el dictamen previsto para el 28/10 en Diputados no se firmó porque el PRO no acompañó; se habla del 18 o el 25/11 para la sesión (El Cronista, La Nación). No hubo votación.
- **DNU de octubre:** la Base Infoleg no se actualizó desde el 05/10/2026 (consultado el 30/10 en la API de datos.jus.gob.ar), así que octubre sigue en null. Se registró por prensa el DNU 1286/2026 (IOSFA/OSFA, BO 28/10/2026; Infobae y El Cronista) en `serie_mensual[2026-10].dnu_conocidos_prensa`, sin conteo exhaustivo.
- **Vetos 2026:** no se encontró ninguno nuevo.

## Corte del 06/11/2026
- **Votaciones:** no hubo sesiones en el recinto de ninguna de las dos cámaras entre el 30/10 y el 06/11/2026. Parlamentario (06/11) llama «última sesión del Senado» a la del 29/10 y anticipa que la semana del 09/11 no habrá actividad por la visita del papa; Infobae (01/11) no registra sesiones para esta semana. No se cargó ninguna votación nueva.
- **Presupuesto 2027:** sigue sin dictamen en Diputados. La firma pasó al 11 o el 17/11 (Perfil, 31/10) o al 12/11 (Infobae, 01/11); la sesión se piensa para el 18 o el 25/11, y el oficialismo ya cuenta con sesiones extraordinarias desde diciembre.
- **PASO 2027:** sin dictamen ni votación. Se actualizó el `estado` en `votaciones.json` con Perfil (31/10) y El Tribuno (02/11).
- **Salud Mental:** sigue sin lista nominal ni acta publicada. Se sumó elDiarioAR como fuente (solo bloques a favor y en contra).
- **DNU firmados:** la Base Infoleg **se actualizó el 02/11/2026** (CSV del 01/11; último BO cargado: 30/10/2026; última fecha de sanción: 29/10/2026). Octubre se cargó en `serie_mensual[2026-10].dnu_firmados` = **2** (1157/2026 del 08/10, ejercicio «Arandú 2026»; 1286/2026 del 27/10, OSFA), en `dnu_lista` y en `dnu_publicados_mensual` (2). Totales 2026: 31 por firma y 33 por publicación. La lista de DNU marcados de dic. 2023 a sep. 2026 no cambió con la nueva versión.
  - **Validación preliminar:** de los 177 decretos publicados en octubre, argentina.gob.ar/normativa solo devolvió el texto de 10 (los otros 167, incluidos el 1157 y el 1286, dan 404). Ninguno de los 10 tiene la fórmula de DNU. La prensa presenta a los dos como DNU (Economis para el 1157; Infobae y El Cronista para el 1286). Octubre queda marcado `dnu_firmados_estado: "preliminar"`.
  - Scripts (en el scratchpad de la sesión, no en el repo): extracción del CSV, escaneo de textos de octubre y comparación con `dnu_lista`.
- **DNU de la semana (02-06/11) por prensa:** no se encontró ninguno.
- **Vetos e insistencias:** no se encontró ninguno nuevo. En Infoleg (BO hasta el 30/10) no hay decretos de 2026 con «observase» o «veto» en título o resumen. La búsqueda no es exhaustiva (en 2025 encuentra 4 de los 5 decretos de veto), así que los vetos de 2026 siguen en null.

### Pendientes
- **Validar octubre con el texto completo** cuando argentina.gob.ar publique los 167 textos que faltan, y buscar DNU sin marcar.
- **Decretos firmados el 30-31/10** que salgan en el BO de noviembre: entran con la próxima versión de Infoleg.
- **Lista nominal de Salud Mental (Senado, 29/10, 42-21-0):** sin acta ni lista de prensa. senado.gob.ar sigue bloqueado desde la shell (403 del proxy, 06/11).
- **Presupuesto 2027 y PASO 2027:** revisar el dictamen del 11-17/11 y las sesiones del 18 o el 25/11.
- Siguen vigentes los faltantes de la sección «Faltantes».

## Corte del 13/11/2026
- **Votaciones:** no hubo sesiones en el recinto de ninguna de las dos cámaras entre el 07 y el 13/11/2026. Perfil (13/11) e Infobae (12/11) solo registran negociaciones, como la reunión del 12/11 en la Presidencia de Diputados entre LLA y los bloques aliados. Noticias Argentinas (12/11) ubica la próxima sesión del Senado, con la ley de Discapacidad, el jueves de la semana siguiente. No se cargó ninguna votación nueva.
- **Presupuesto 2027:** sigue sin dictamen. El cronograma acordado el 12/11 es dictamen el martes 17/11 y sesión el miércoles 25/11 (El Liberal, 12/11; Perfil, 13/11, que aclara que la fecha no es segura). Infobae (12/11) anticipa que antes podría tratarse la reforma de la Carta Orgánica del BCRA.
- **PASO 2027:** sin dictamen ni sesión. Martín Menem espera la media sanción del Senado «en las próximas dos semanas» y lo llamó «expresión de deseo» (Infobae, 12/11). Se actualizó el `estado` en `votaciones.json`.
- **Salud Mental:** sigue sin lista nominal ni acta.
- **DNU firmados:** la Base Infoleg **no tuvo versión nueva**: la API de datos.jus.gob.ar da la última modificación del recurso el 02/11/2026 (consulta del 13/11). Noviembre no se carga.
- **Validación de octubre (sigue preliminar, pero avanzó):** se volvió a bajar el ZIP del 02/11 y se pidieron los textos de los 177 decretos publicados en octubre en argentina.gob.ar/normativa. Respondieron 36 (antes 10); 141 siguen con 404. **El 1157/2026 y el 1286/2026 quedan validados** con el texto completo: acuerdo general de ministros, art. 99 inc. 3 CN y Ley 26.122. Ninguno de los otros 34 textos tiene esas marcas. El conteo de octubre sigue en 2 y `dnu_firmados_estado` sigue en «preliminar». Se actualizaron `meta.granularidad.dnu_firmados`, `dnu_firmados_fuente.validacion_oct_2026` y `control_2026_11_13`, la nota de octubre en `serie_mensual` y las notas del 1157 y el 1286 en `dnu_lista`. Los scripts quedaron en el scratchpad de la sesión, no en el repo.
- **DNU de la semana (07-13/11) por prensa:** no se encontró ninguno. El Decreto 1350/2026 (BO 11/11, iniciativa privada para el Centro de Fronteras de Paso de los Libres; El Destape) no figura como DNU en la nota y no se cuenta. La Disposición 721/2026 (IOSFA, retiros voluntarios; Infobae, 12/11) no es un decreto.
- **Vetos e insistencias:** no se encontró ninguno nuevo. Los vetos de 2026 siguen en null.

### Pendientes
- **Validar octubre** con los 141 textos que faltan en argentina.gob.ar y buscar DNU sin marcar.
- **Base Infoleg de noviembre:** cuando se publique, cargar los decretos firmados el 30-31/10 y los DNU de noviembre.
- **Lista nominal de Salud Mental (Senado, 29/10, 42-21-0):** senado.gob.ar sigue con 403 desde la shell (13/11).
- **Presupuesto 2027:** dictamen del 17/11 y sesión del 25/11. **PASO 2027:** posible sesión del Senado. **Discapacidad:** posible sesión del Senado la semana del 16/11.
- Siguen vigentes los faltantes de la sección «Faltantes».

## Corte del 20/11/2026
- **Propiedad Privada: sancionada.** El Senado aceptó el 19/11/2026 los cambios de Diputados (restituyen la Ley de Tierras Rurales 26.737 y dejan sin efecto el art. 154 del DNU 70/2023) con **42-26-0**. Fuentes: [A24](https://www.a24.com/politica/el-senado-aprobo-el-proyecto-inviolabilidad-la-propiedad-privada-n1618276) (0 abstenciones), [La Nación](https://www.lanacion.com.ar/politica/el-senado-aprobo-la-reforma-del-regimen-de-propiedad-privada-que-restablece-la-ley-de-tierras-nid19112026/), [Diario Río Negro](https://www.rionegro.com.ar/politica/en-vivo-senado-hoy-19-de-noviembre-cambios-en-discapacidad-ley-de-patentes-y-propiedad-privada-el-debate-minuto-a-minuto-4804270/) (0 abstenciones), [Mejor Informado](https://www.mejorinformado.com/nacionales/leyes-discapacidad-propiedad-privada-votaron-senadores-neuquen-rio-negro_1795193825) y [Desarrollo Zonal](https://desarrollozonal.com/el-senado-convirtio-en-ley-la-nueva-norma-de-discapacidad-y-otras-iniciativas/). Ausentes no publicados (4 por diferencia). Se agregó la votación al ítem `propiedad-privada-2026` y se cambió el `estado`.
- **Nueva votación: Ley de Discapacidad** (régimen permanente; ítem nuevo `ley-discapacidad-2026`, impulsor gobierno: dictamen oficialista de LLA).
  - Diputados, 21/10/2026: **237-9-4** ([Parlamentario](https://www.parlamentario.com/2026/10/22/con-amplio-con-consenso-se-aprobo-la-ley-de-fortalecimiento-al-sistema-de-discapacidad/), [Al Día Argentina](https://aldiaargentina.microjuris.com/2026/10/22/actualidad-diputados-aprobo-la-nueva-ley-de-discapacidad-y-giro-el-proyecto-al-senado/), El Litoral). Faltaba en los cortes anteriores. Las notas son del 22/10 y hablan de «este miércoles».
  - Senado, 19/11/2026: **71-0-0**, sanción sin cambios ([Perfil](https://www.perfil.com/politica/el-senado-sanciono-por-unanimidad-la-ley-de-discapacidad-aDCMV1g8TxqC), Mejor Informado, [La Nación](https://www.lanacion.com.ar/politica/el-senado-sanciono-la-ley-de-discapacidad-y-la-oposicion-reclamo-al-gobierno-que-cumpla-con-su-nid19112026/), Desarrollo Zonal). Un ausente (Fernández Sagasti, licencia), **solo según Perfil**.
- **Presupuesto 2027 (ítem nuevo `presupuesto-2027`, sin votaciones):** dictamen de mayoría del 17/11/2026 con 27 firmas (20 de LLA y 7 de aliados) y dictámenes de minoría de UxP y Provincias Unidas. La sesión en Diputados está prevista para el 25/11 ([Parlamentario](https://www.parlamentario.com/2026/11/17/presupuesto-2027-con-la-ayuda-de-aliados-lla-obtuvo-dictamen-de-mayoria-y-se-debate-la-proxima-semana/), [El Sol](https://www.elsol.com.ar/el-pais/el-oficialismo-firmo-el-dictamen-de-mayoria-del-presupuesto-2027/), [Mundo Empresarial](https://mundoempresarial.ar/presupuesto-2027-dictamen-aprobado-y-debate-en-diputados-el-25-de-noviembre/)).
- **PASO 2027:** sin votación, pero con dictamen. El 18/11 Asuntos Constitucionales del Senado firmó la suspensión de las PASO 2027, junto con la eliminación de la veda, Ficha Limpia permanente y la baja del financiamiento de campañas. Noticias NQN cuenta 11 firmas, 3 de ellas en disidencia; Parlamentario nombra 8 y dice que faltaban firmas. Va al recinto el 26/11 ([Parlamentario](https://www.parlamentario.com/2026/11/18/reforma-electoral-el-senado-dictamino-el-proyecto-y-lo-lleva-al-recinto-el-26-de-noviembre/), [Noticias NQN](https://www.noticiasnqn.com.ar/noticias/2026/11/18/361425-el-senado-firmo-el-dictamen-para-suspender-las-paso-de-2027-y-eliminar-la-veda-electoral)). Se actualizaron el `estado`, las `fuentes_estado` y la `nota`.
- **Diputados, 18/11:** se cayó por falta de quórum la sesión especial por la Ley de Defensa de la Soberanía («Ley Malvinas») y la Carta Orgánica del BCRA. Hubo 126 presentes de 129 necesarios ([El Tribuno](https://eltribuno.com/nacionales/2026-11-19-0-0-0-sin-apoyo-aliado-se-cayo-la-sesion-en-diputados-para-trata-la-ley-malvinas), [El Esquiú](https://www.elesquiu.com/politica/2026/11/18/reves-para-el-gobierno-se-cayo-la-sesion-en-diputados-por-la-ley-malvinas-y-el-banco-central-603893.html)). No hubo votaciones.
- **No cargadas (no están entre las más importantes, o les faltan datos):** se votaron en el Senado el 19/11:
  - Tratado de Cooperación en materia de Patentes: 47-22-0 (Diario Río Negro, Desarrollo Zonal);
  - cabotaje y marina mercante: media sanción 42-24 (solo Desarrollo Zonal);
  - Ley Joaquín: 68 afirmativos;
  - ascenso del jefe de la Casa Militar: 59-3-1.
- **Salud Mental:** sigue sin lista nominal; no se encontró tratamiento en Diputados.
- **DNU firmados:** la Base Infoleg **no tuvo versión nueva** (la API de datos.jus.gob.ar sigue dando el 02/11/2026; consulta del 20/11). Se agregó `serie_mensual[2026-11]` con `dnu_firmados` null y el **DNU 1391/2026** por prensa (firmado el 18/11 y publicado en el BO el 19/11): modifica el Presupuesto 2026, amplía en $78,7 billones la autorización de crédito público, refuerza ANSES y suma $6.157 millones a la SIDE ([Radio Estación](https://www.radioestacion.com.ar/el-gobierno-modifico-el-presupuesto-2026-y-amplio-en-787-billones-el-tope-de-endeudamiento/), [Análisis Digital](https://www.analisisdigital.com.ar/nacionales/2026/11/20/milei-dispuso-un-aumento-de-6157-millones-en-el-presupuesto-de-la-side)). No se validó con el texto. `meta.dnu_firmados_fuente.control_2026_11_20` y la nota de vetos quedaron actualizados.
- **Vetos e insistencias:** no se encontró ninguno nuevo. Los vetos de 2026 siguen en null.

### Pendientes
- **Base Infoleg de noviembre:** cuando se publique, cargar los decretos firmados el 30-31/10 y los DNU de noviembre (incluido el 1391/2026), y validarlos con el texto.
- **Validar octubre:** quedan los 141 textos que faltan en argentina.gob.ar. No se repitió la consulta en este corte.
- **Ausentes de Propiedad Privada (19/11)** y segunda fuente del ausente de Discapacidad en el Senado. Faltan el acta oficial y las listas nominales de las dos votaciones.
- **Próxima semana:** Presupuesto 2027 en Diputados (25/11) y PASO 2027 en el Senado (26/11). Carta Orgánica del BCRA y Ley Malvinas: sin nueva fecha.
- Siguen vigentes los faltantes de la sección «Faltantes».

## Corte del 27/11/2026
- **Presupuesto 2027: media sanción en Diputados**, 137-111-3 en general (Infobae, elDiarioAR, Diagonales, La Nación y Letra P). La sesión empezó el jueves 26/11 y la votación en general fue en la madrugada del 27/11; se carga con fecha 27/11. Ausentes no publicados. En particular, el capítulo II del oficialismo (universidades, $7,35 billones) se rechazó 121-130 y se aprobó el texto opositor de $11 billones: 138-109 (Infobae, Diagonales), 138-109-4 (elDiarioAR) o 136-111 tras dos rectificaciones (La Nación); Letra P publicó 130-109, que parece una errata. También cayó el capítulo IV (INTA, INTI, SENASA, CONICET), sin cifras. El voto por bloque sale solo de Letra P. Va al Senado, a mediados de diciembre según Infobae.
- **Suspensión de las PASO 2027: media sanción en el Senado** (26/11), 43-29-0-0 (Parlamentario, Ámbito, Diario Río Negro, El Día, El Ocho y La Nación). Lista nominal completa en El Día, Ámbito y Elonce, que coinciden. El art. 13 (Parlasur) salió 70-2. Ítem `eliminacion-paso-2027` actualizado.
- **Ítem nuevo: Carta Orgánica del BCRA** (`carta-organica-bcra-2026`). Diputados aceptó el 26/11 los cambios del Senado: 141 afirmativos y 99 abstenciones (La Nación y Noticias Argentinas; los 0 negativos solo en La Nación). Falta cargar la votación del Senado del 24/09/2026.
- **Pliegos:** el 26/11 el Senado aprobó por 67-0-0 un paquete de pliegos judiciales, del Ministerio Público y diplomáticos (Parlamentario, Radio Franca, La Capital), sin total oficial. Se agregó al ítem `pliegos-jueces-2026`.
- **No cargadas (no están entre las más importantes o les faltan datos):** Senado 26/11: ludopatía es ley (72-0-0), juego ilegal (71 votos, media sanción), prórroga del Estatuto del Periodista (68-3), vandalismo rural (49-9-0; sería sanción definitiva, sin confirmar), bullying (unanimidad) y rechazo del tratamiento sobre tablas de deep fakes (28-43). Diputados 26/11: ley de pymes con cooperativas (246 votos, solo La Nación).
- **DNU firmados:** la Base Infoleg sigue sin versión nueva (la API de datos.jus.gob.ar da el 02/11/2026; consulta del 27/11). No se encontraron DNU nuevos entre el 20 y el 27/11 (el último es el 1391/2026, BO 19/11), ni vetos ni insistencias.
- **Extraordinarias:** al 27/11 por la tarde el decreto no estaba publicado (Todo Jujuy y Crónica decían que se firmaría ese día). Temario anunciado: reforma electoral, Presupuesto, Ley Malvinas, Súper RIGI, cabotaje, acuerdo con EE.UU., pliegos y otros.

### Pendientes
- Lista nominal y ausentes del Presupuesto en Diputados (la nota «uno por uno» de La Nación abrió sin la tabla; probar votaciones.hcdn.gob.ar) y resultado definitivo del texto universitario (138-109 o 136-111).
- Acta oficial del Senado del 26/11 (el listado de senado.gob.ar no la muestra).
- Ausentes y lista nominal de Propiedad Privada (19/11) y de Salud Mental (29/10).
- Si vandalismo rural quedó como ley; promulgación y número de las leyes de discapacidad, ludopatía y Carta Orgánica del BCRA; número del decreto de extraordinarias.
- Base Infoleg de noviembre y validación de octubre, como en el corte anterior.
- La búsqueda de DNU y vetos quedó incompleta por el cupo de búsquedas web del turno.

## Corte del 04/12/2026
- **Sin votaciones en el recinto entre el 28/11 y el 04/12.** Las sesiones de extraordinarias se prevén para mediados de diciembre: Diputados el 15 o 16/12 (reforma electoral y PASO, Ley Malvinas, biocombustibles) y el 22/12 (Súper RIGI y cabotaje); Senado el 17/12 (Presupuesto 2027, acuerdo con EE.UU., Súper RIGI) ([Parlamentario, 01/12](https://www.parlamentario.com/2026/12/01/diputados-preve-ir-dos-veces-al-recinto-este-mes-con-la-reforma-electoral-y-la-ley-malvinas-como-prioridades/); [Parlamentario, 01/12](https://www.parlamentario.com/2026/12/01/el-senado-abre-el-debate-del-presupuesto-2027-este-jueves-al-mediodia/)). La Comisión de Presupuesto del Senado estaba convocada para el 03/12; no se encontró si hubo dictamen.
- **Extraordinarias: Decreto 1433/2026**, firmado el 27/11 y publicado en el BO del 30/11 según la Base Infoleg (norma 432708; Perfil hablaba del 28/11). Convoca del 01 al 31/12 con 11 temas: Ley Malvinas, Presupuesto 2027, Súper RIGI, reforma electoral con suspensión de las PASO, cabotaje y marina mercante, biocombustibles, juego ilegal, Ley Hojarasca, alianza estratégica con EE.UU. y competitividad financiera (estas dos sin enviar al 30/11) y pliegos ([Palabras del Derecho, 30/11](https://www.palabrasdelderecho.com.ar/articulo/7130/El-Gobierno-convoco-al-Congreso-a-sesiones-extraordinarias-hasta-el-31-de-diciembre); [El Ancasti, 30/11](https://www.elancasti.com.ar/politica-y-economia/nacion-llamo-sesiones-extraordinarias-n627139); [iProfesional, 28/11](https://www.iprofesional.com/politica/470347-sesiones-extraordinarias-que-proyectos-tratara-el-congreso-en-diciembre)).
- **Carta Orgánica del BCRA:** se cargó la votación del Senado del 24/09/2026 (46-22, abstenciones y ausentes no publicados; Forbes y El Litoral), que estaba pendiente.
- **Presupuesto 2027 en Diputados:** el texto universitario opositor fue 138-109-4 (elDiarioAR, Perfil, Tiempo Argentino) o 138-109 sin abstenciones (Infobae, Diagonales, Forbes, El Ancasti, Ámbito); el 136-111 sigue solo en La Nación. En general: 137-111-3 en la mayoría de las fuentes, 136-111-3 en Letra P y 136-112-3 en Parlamentario (01/12). Se agregó la discrepancia en la nota. Milei no descartó vetar el aumento universitario (Perfil, 01/12).
- **Vandalismo rural:** es ley desde el 26/11 (49-9 en el Senado; Perfil y La Capital, 27/11). No se carga como ítem (no está entre las más importantes del período).
- **DNU firmados:** la Base Infoleg **se actualizó el 02/12/2026** (CSV del 01/12; último BO cargado: 30/11/2026). Noviembre se cargó con **2** DNU por firma: 1391/2026 (18/11, modificación del Presupuesto 2026) y 1428/2026 (27/11, despliegue de fuerzas nacionales en el ejercicio «Operación Dragón» en Brasil, del 30/11 al 13/12). Los dos se validaron con el texto completo en argentina.gob.ar (acuerdo general de ministros, art. 99, inciso 3 y Ley 26.122). Totales 2026: 33 por firma y 35 por publicación. Noviembre queda preliminar (faltan los decretos firmados el 28-30/11 que salgan en diciembre). En `index.html` se cambiaron dos textos fijos: el rótulo «2026 (ene–nov)» y la nota de la sección («datos hasta noviembre de 2026»).
- **Vetos, insistencias y promulgaciones:** la Base Infoleg no tiene decretos de veto ni leyes publicadas en el BO entre el 01 y el 30/11: las leyes de discapacidad (sancionada el 19/11), ludopatía y Carta Orgánica del BCRA (26/11) no estaban promulgadas al 30/11. La prensa no informó vetos ni insistencias del 28/11 al 04/12.

### Pendientes
- Lista nominal y ausentes del Presupuesto en Diputados (votaciones.hcdn.gob.ar sigue bloqueado; ninguna nota los publica).
- Resultado de la sesión preparatoria de Diputados del 02/12 (ratificación de Martín Menem) y dictamen del Presupuesto en el Senado (03/12).
- Acta oficial del Senado del 26/11; listas nominales de Propiedad Privada (19/11) y Salud Mental (29/10).
- Promulgación y número de las leyes de discapacidad, ludopatía y Carta Orgánica del BCRA (BO de diciembre).
- Decretos firmados el 28-30/11 que salgan en el BO de diciembre (próxima versión de Infoleg).

## Corte del 11/12/2026
- **Sin votaciones en el recinto entre el 05 y el 11/12.** Una nota de Parlamentario con URL del 10/12 sobre la sanción de la ley de apuestas en línea corresponde a la sesión del 26/11 (otros medios la fechan ese día).
- **Sesión preparatoria de Diputados (02/12):** Martín Menem fue ratificado como presidente; vicepresidencias para Cecilia Moreau, Luis Petri y Guillermo Agüero (UCR); UxP, la Coalición Cívica y el FIT se abstuvieron ([Tiempo Argentino, 02/12](https://www.tiempoar.com.ar/ta_article/con-apoyo-de-aliados-menem-fue-reelecto-como-presidente-en-la-camara-de-diputados/); [El Sol, 02/12](https://www.elsol.com.ar/el-pais/martin-menem-fue-reelegido-en-diputados-y-luis-petri-seguira-como-vicepresidente/)). Sin cifras de votos.
- **Presupuesto 2027 en el Senado:** sin dictamen el 03/12; dictamen con 10 firmas el 10/12 tras un preacuerdo con las universidades por $9,3 billones (unos $9,7 billones según el CIN); sesión prevista para el 17/12 y, si cambia el texto, vuelve a Diputados (Parlamentario, Letra P, Diario Panorama, iProfesional y Perfil). Se actualizó el estado en `votaciones.json`.
- **Reforma electoral / PASO:** dictamen en Diputados con 39 firmas (Letra P, 02/12) y pedido de sesión especial para el 16/12 a las 12 (El Ancasti, 09/12). Ley Malvinas, con dictamen, iría el mismo día. Biocombustibles (61 firmas) y cabotaje (65) tienen dictamen en Diputados (Agrofy, 03/12).
- **Carta Orgánica del BCRA:** promulgada como Ley 27.833 por el Decreto 1446/2026, BO 09/12 (iProfesional y Tiempo Argentino, 09/12). Se actualizó el ítem.
- **DNU firmados:** la Base Infoleg no tuvo versión nueva (sigue la del 02/12/2026; API de datos.jus.gob.ar consultada el 11/12). La prensa del 01 al 11/12 no informó DNU nuevos; el Decreto 1432/2026 (bono previsional) se dictó por el art. 99 inc. 1 y no es DNU.
- **Vetos e insistencias:** no se encontró ninguno. Milei no descartó vetar artículos del Presupuesto (Perfil, 02/12); el preacuerdo del 10/12 apunta a resolverlo en el Senado.

### Pendientes
- Promulgación y número de las leyes de discapacidad y ludopatía.
- Decretos firmados el 28-30/11 y en diciembre (próxima versión de Infoleg, esperada a comienzos de enero).
- Lista nominal y ausentes del Presupuesto en Diputados; acta oficial del Senado del 26/11; listas nominales de Propiedad Privada (19/11) y Salud Mental (29/10).

## Corte del 18/12/2026
- **Diputados, sesión especial del 16/12 (terminó el 17/12 a las 3:38):**
  - **Reforma electoral / suspensión de las PASO 2027: sancionada.** 139-113-1 en general (abstención de Outes); capítulo PASO 133-118 (El Ancasti) o 133-118-1 (Minutouno). Coinciden El Ancasti, Forbes, C5N y Minutouno. Se agregó la votación a `eliminacion-paso-2027`.
  - **Ley Malvinas:** media sanción, 138-110-0 (Infobae y La Noticia 1); pasa al Senado. No se agregó como ítem nuevo.
  - **Biocombustibles:** sancionada, 145-69-23 (Infobae y La Noticia 1; Corta confirma la sanción). No se agregó como ítem nuevo.
  - Cabotaje y marina mercante: no figura tratado en las crónicas leídas.
- **Senado, sesión del 17/12 (siguió hasta el 18/12):**
  - **Presupuesto 2027:** aprobado con cambios, 44-27-1 (listas nominales de Noticias Argentinas/El Día y Minutouno; La Nación da 44-25-1). Vuelve a Diputados (sesión prevista el 22/12). Se agregó la votación a `presupuesto-2027`.
  - **Súper RIGI** 42-28-0 (vuelve a Diputados) y **Ley Hojarasca** sancionada 40-27-1 (Infobae y La Nación); no se agregaron como ítems nuevos. Cinco tratados aprobados sin cifras.
  - **Pliegos:** 4 aprobados por 66-1 (C5N y A24). Se agregaron a `pliegos-jueces-2026`.
- **Ley de discapacidad:** promulgada de hecho el 15/12 como Ley 27.829 según Microjuris (16/12); una sola fuente, sin verificar en el BO. **Ley de ludopatía:** Conclusión (12/12) la identifica como Ley 27.834, sin decreto ni fecha de promulgación; no se cargó.
- **DNU firmados:** la Base Infoleg no tuvo versión nueva (sigue la del 02/12/2026; API de datos.jus.gob.ar consultada el 18/12). La Bicameral de Trámite Legislativo postergó el 15/12 el dictamen sobre el DNU 867/2026 y otros (Parlamentario). No se pudo armar la lista de DNU del 01 al 18/12.
- **Vetos e insistencias:** no se encontró ninguno. El Presupuesto 2027 todavía no es ley.

### Pendientes
- Promulgación y número de la ley de suspensión de las PASO, de biocombustibles y de Hojarasca; promulgación de la Ley 27.834.
- DNU de diciembre (próxima versión de Infoleg, esperada a comienzos de enero).
- Votación de Diputados del 22/12 sobre el Presupuesto; listas nominales pendientes de corte anteriores (el cupo de búsquedas web del turno se agotó).
