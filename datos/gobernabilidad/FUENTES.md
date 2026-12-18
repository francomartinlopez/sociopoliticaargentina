# Gobernabilidad: fuentes

Consulta: 25/10/2026; corte semanal del 30/10/2026. Archivo: `fracturas.json`. No había archivos previos en esta carpeta.

## Qué es dato y qué es lectura propia
- **Datos con fuente:** fechas, actores y qué pasó. Cada entrada del timeline lleva al menos dos URL.
- **Lectura propia:** `estado`, `gravedad_sugerida` (con su criterio en `meta.criterio_gravedad`) y `estado_sugerido` de las relaciones.
- **Período:** del 10/12/2023 al 25/10/2026, con 26 entradas en el timeline.

## Fuentes principales
- **Gabinete:**
  - Recuentos de [InfoRegión (04/03/2026)](https://www.inforegion.com.ar/2026/03/04/renuncia-en-el-gabinete-uno-por-uno-los-ministros-que-dejaron-el-gobierno-de-javier-milei/), [Ámbito](https://www.ambito.com/politica/gabinete-javier-milei-cuantas-bajas-tuvo-y-quienes-son-los-funcionarios-que-dejaron-el-gobierno-que-asumio-n6204923) e [Infobae (02/06/2026)](https://www.infobae.com/economia/2026/06/02/cuantos-funcionarios-dejaron-el-gobierno-desde-su-inicio-en-2023-y-cual-es-el-ministerio-que-mas-bajas-tuvo/). Este último da 258 altos funcionarios salientes y 8 cambios de ministros, según un informe privado de Pablo Salinas.
  - Cada salida se cruzó con notas del día.
- **Adorni y Santilli:**
  - Renuncia de Adorni (27/06/2026) y jura de Santilli (30/06/2026): DW vía Teletica, Canal 26 y La Gaceta.
  - Supresión del Ministerio del Interior por Decreto 571/2026: [Tiempo de San Juan, 03/07/2026](https://www.tiempodesanjuan.com/politica/el-gobierno-reorganizo-su-estructura-elimino-el-ministerio-del-interior-y-transfirio-sus-funciones-a-la-jefatura-de-gabinete_1783101694).
- **Vicepresidencia:** Sitio Andino y Misiones Online (10/07/2025), iProfesional (23/07/2025), Los Andes e iProfesional (03/08/2026).
- **PRO:**
  - Designación de auditores de la AGN: El Economista (18/12/2025), Palabras del Derecho (amparo, 21/12/2025) y BAE (Santilli, 22/12/2025).
  - Pelea entre Macri y Milei: iProfesional (07/07/2026).
  - Recomposición: El Economista (13/08/2026).
- **UCR:** La Nación (06/08/2026).
- **Gobernadores:**
  - Provincias Unidas: Ámbito (30/07/2026) y Noticias NQN (06/08/2025).
  - Reunión con Santilli: C5N (16/09/2026).
  - Disputa con Kicillof: Letra P (11/04/2026).
- **CGT:**
  - Fechas de los cuatro paros: Diario de Cuyo (16/02/2026) y Los Andes (19/02/2026).
  - Plan de protesta: El Economista (12/08/2026).
  - Diálogo congelado: Canal 26 (01/05/2026).
- **Bloques en el Congreso:**
  - Diputados: [La Gaceta, 03/12/2025](https://www.lagaceta.com.ar/nota/1115372/politica/nuevo-mapa-diputados-como-quedaron-bloques-tras-jura-nuevos-legisladores.html).
  - Senado: acta oficial 2623, reutilizada de `datos/afinidades/senadores.json`.

## Correcciones al pedido
- **Manuel Adorni ya no es jefe de Gabinete.** Renunció el 27/06/2026 y desde el 30/06/2026 el cargo lo ocupa Diego Santilli. Su causa se carga como "ex jefe de Gabinete" en `institucionalidad/corrupcion.json`.
- **El Ministerio del Interior ya no existe.** Desde julio de 2026 sus funciones están en una Vicejefatura de Interior a cargo de Gustavo Coria.

## Discrepancias
- **Ferraro:** el pedido de renuncia fue el 25/01/2024 (El Economista, "a 45 días de asumir"). Ámbito fecha la salida el 26/02/2024 y la oficialización fue el 05/03/2024. Se usa la fecha del pedido.
- **Werthein:** la renuncia trascendió el 21/10/2025; Ámbito la fecha el 22/10.
- **Marra:** la nota de Noticias NQN es del 30/01/2025. La de iProfesional sobre la expulsión podría ser anterior y no se verificó su fecha.
- **Cambios de ministros:** el recuento propio da 11 personas y 12 cambios; Infobae (Salinas) da 8 cambios de ministros al 01/06/2026. La diferencia probablemente se explica porque Salinas no cuenta a los jefes de Gabinete ni las salidas para asumir bancas, pero no se pudo confirmar.

## Faltantes
- **Composición de Diputados en 2026:** no se encontró una actualización posterior al 03/12/2025, así que los pases de bloque de 2026 no están reflejados.
- **Gobernadores opositores:** no se encontró ningún hecho de septiembre u octubre de 2026. El último registrado es la audiencia en la Corte con Buenos Aires (21/04/2026).
- **Interna de LLA:** detalle de la disputa Karina Milei–Santiago Caputo de marzo y abril de 2026. El Observador quedó fuera de la lista de dominios permitidos y se usó Infobae (10/06/2026), que se basa en fuentes reservadas.
- **Resolución del amparo del PRO sobre la AGN:** no se encontró.
- **Quinto paro de la CGT:** a la fecha de corte no se encontró ninguno convocado.

## Corte del 30/10/2026
- **PRO (28/10):** no firmó el dictamen del Presupuesto 2027 y pidió siete cambios; Goerling se opone a suspender las PASO y Macri dio por estancada la negociación electoral (La Nación, 30/10; El Cronista, 28/10; Diario Popular). Gravedad sugerida 2 (lectura propia).
- **CGT (28/10):** archivó el quinto paro general y evalúa un paro de 2 a 4 horas y un acto en un estadio (Infobae, 28/10; contexto en BAE, 29/09). Gravedad sugerida 2.
- **Fracturas abiertas:** 11 (entradas cuyo estado empieza con «abierta»).
- **No cargado:** renuncia de César Lencina, subsecretario de Ciencia y Tecnología, con efecto el 29/10 tras 37 días en el cargo (Canal 26): es tercera línea.

## Corte del 06/11/2026
Búsqueda del 30/10 al 06/11/2026 (WebSearch + WebFetch). Se agregaron tres entradas al timeline (31 en total) y se actualizaron seis relaciones.
- **Reforma electoral en el Senado (01/11):** la suspensión de las PASO sigue trabada. LLA tiene 21 bancas, necesita 37 y habría acercado 11 de los 16 votos que le faltan. Se oponen los radicales Abad, Kroneberger y Fama; el PRO tiene reparos; Jaldo la rechaza; Cornejo no definió el voto de Mendoza; Sáenz y Passalacqua la condicionan. Fuentes: Filo.news (01/11), Los Andes (02/11) y Memo (30/10, columna; de ahí se toma solo la cita de Cornejo). Gravedad sugerida 2 (lectura propia).
- **Presupuesto 2027 trabado (04/11):** además de lo que pide el PRO (ya cargado el 28/10), la UCR reclama fondos para universidades, discapacidad y la AUH; Provincias Unidas critica los subsidios al transporte del AMBA, y los bloques provinciales piden fondos para las cajas previsionales. El dictamen pasó a noviembre (11 o 17/11) y la sesión podría ser el 18 o el 25/11. Fuentes: Infobae (04/11), Diario Panorama (04/11), El Litoral (28/10) y Letra P (27/10). Gravedad sugerida 2.
- **Renuncia de Daniel González**, secretario de Coordinación de Energía y Minería: anunciada el 22/10 y oficializada el 30/10 (Decreto 1304/2026, con efecto el 01/11); el cargo no se cubre. Fuentes: El Cronista (22/10), Infobae (30/10) y Noticias Argentinas (30/10). Se carga con fecha del anuncio, cerrada, gravedad 1. Es segunda línea.
- **Relaciones actualizadas:**
  - Vicepresidenta: invitada a la recepción al papa León XIV del 08/11; el mismo día se conoció su programa de alivio de deudas para empleados del Senado (La Gaceta, 03/11; Canal 26, 05/11). Sigue en «ruptura».
  - PRO: el 02/11 postergó la definición de la alianza con LLA para 2027 (iProfesional e Informe Digital, 02/11).
  - UCR, gobernadores que negocian y Gabinete: con los hechos de arriba.
  - Gobernadores opositores: se cierra el faltante de septiembre y octubre. El 30/10 la Corte Suprema aceptó la demanda bonaerense por el fondo del transporte del interior y le dio a la Nación 60 días para responder (El Tribuno e InfoRegión, 30/10). También se suman el cruce Milei–Quintela (28/10) y las críticas de Insfrán (04/11).
- **Fracturas abiertas:** 13, dos más que el corte anterior. Se cuentan las entradas cuyo estado empieza con «abierta».

### Pendientes
- **CGT:** el cese de actividades de 4 a 6 horas (El Monterizo, 28/10) o de 2 a 4 horas (Letra P) se definiría después de la visita del Papa (07-11/11), en un Consejo Directivo sin fecha confirmada. La nota de Letra P sobre el documento que la CGT le llevará a León XIV no muestra fecha de publicación. No se cargó una entrada nueva: solo se actualizó la lectura de la relación.
- **Sebastián Pareja** (diputado, armador de LLA bonaerense): el 06/11 se presentó una denuncia por enriquecimiento ilícito (Juzgado Federal 7, Casanello; Código Baires, 06/11; elDiarioAR, 05/11). Es una denuncia, no un hecho probado, y corresponde a `institucionalidad/corrupcion.json`. Agencia Nova (06/11) dice que su entorno atribuye la causa a la interna con Santiago Caputo, pero la cita es de fuentes sin nombre y es una sola: no se cargó como hecho de la interna de LLA.
- **Villarruel:** la nota de MDZ del 31/10 sobre sus diferencias económicas con Milei no abrió (error del sitio). La de El Destape sobre la «crisis del papel» redirigió y no se leyó.
- **Interna de LLA (Karina Milei–Santiago Caputo):** no se encontró un hecho nuevo con fecha de la semana y dos fuentes.
- **Renuncias:** no se encontraron otras de primera o segunda línea entre el 30/10 y el 06/11. Ya se designó un reemplazo para César Lencina (tercera línea, Perfil y Prensa Mercosur, 01/11), pero no se carga.

## Corte del 13/11/2026
Búsqueda del 07/11 al 13/11/2026 (WebSearch + WebFetch). Se agregó una entrada al timeline (32 en total), se actualizaron tres estados y seis relaciones.
- **Interna de LLA: Milei y Bullrich (11/11):** Milei compartió en Instagram «Hay gente dispuesta a hundir el barco cuando se da cuenta que no podrá ser el capitán», leído como un mensaje a Patricia Bullrich, jefa del bloque de LLA en el Senado. Fuentes: Los Andes (11/11) y DIB (12/11); la acusación de Martín Menem por la demora en las PASO sale de La Gaceta (13/11), y la discusión sobre los votos, de Perfil (vía infogoya, 12/11). Gravedad sugerida 2 (lectura propia): afecta la conducción de un bloque legislativo, sin ruptura formal. La frase «Que me corran, pero no les sale ni una ley más» la atribuye Los Andes a Bullrich citando a Clarín; no se usó como cita textual en el JSON.
- **Estados actualizados (siguen «abierta»):**
  - PRO, 28/10: principio de acuerdo por el Presupuesto 2027 el 12/11, con dictamen previsto para el 17/11 (El Cronista y Perfil, 12/11).
  - PASO, 01/11: la comisión del Senado fue convocada para el 17/11 y el recinto, para el 26/11 (La Gaceta, 13/11; 0264 Noticias, 12/11).
  - Presupuesto, 04/11: dictamen el 17/11 y sesión el 25/11; la UCR sigue sin acuerdo por universidades (Parlamentario y Perfil, 12/11).
- **Relaciones actualizadas:**
  - Vicepresidenta: desplante de Milei en el acto con León XIV (08/11; Infobae, 09/11). Villarruel dice que no recibió la acreditación para la misa (Diario Hoy, 11/11). Sigue en «ruptura».
  - Interna de LLA, PRO, UCR y gobernadores que negocian: con los hechos de arriba. El Cronista (12/11) da la cuenta de 37 votos justos y la lista de gobernadores; Infobae (13/11) cuenta que la elección de Neuquén cayó mal en LLA.
  - CGT: al 10/11 no había convocado ninguna medida (Agencia Nova). Según dirigentes sin nombre citados por Clarín (vía Fénix, 13/11), prepara un cese parcial de 2 a 4 horas para principios de diciembre. Solo cambió la lectura y se agregó una `nota`.
- **Fracturas abiertas:** 14, una más que el corte anterior.

### Pendientes
- **No cargado:** renuncia de Carlos Terrado, vicepresidente primero de la Autoridad Regulatoria Nuclear (Decreto 1351/2026, 11/11; Canal 26). Es un directorio de organismo, no gabinete de primera o segunda línea, y no se informaron motivos.
- **CGT:** la nota de El Destape del 11/11 con detalles de la medida no abrió (redirección en bucle). El paro parcial no tiene fecha ni fuente con nombre.
- **MDZ (12/11)** sobre la reacción del Senado no abrió (error del sitio). La nota de El Intransigente (12/11) sobre el cronograma del Presupuesto tampoco.
- **Reunión Milei–Bullrich:** la prensa la anticipa para después de la visita del Papa, pero al corte no se confirmó.
- **Composición de Diputados en 2026:** sigue sin actualización.

## Corte del 20/11/2026
Búsqueda del 14/11 al 20/11/2026 (WebSearch + WebFetch). Se agregó una entrada al timeline (33 en total), se actualizaron cuatro estados (uno pasó a cerrada) y cinco relaciones.
- **Diputados sin quórum (18/11):** se cayó la sesión del oficialismo por la ley Malvinas y la reforma del Banco Central (126 presentes, hacían falta 129). Los diputados de Provincias Unidas de Llaryora y Pullaro no se sentaron, en reclamo por la cuarta banca de Diputados en el Consejo de la Magistratura (Brügge), la ley de biocombustibles y el Presupuesto 2027; tampoco dieron quórum el MID y los diputados de Jalil. Fuentes: [Contexto Tucumán](https://www.contextotucuman.com/nota/428774/diputados-el-oficialismo-no-consiguio-quorum-y-se-cayo-la-sesion-por-la-ley-malvinas-y-la-reforma-del-banco-central.html), [Perfil Córdoba](https://perfil.com/cordoba/llaryora-y-pullaro-dejaron-al-gobierno-sin-quorum-en-diputados-y-endurecieron-sus-reclamos-asstd5X43x3c), [Perfil](https://perfil.com/politica/la-pelea-por-el-consejo-de-la-magistratura-biocombustibles-y-quejas-de-los-aliados-por-que-se-cayo-la-sesion-de-la-ley-malvinas-aEdaW8m56MUP) y [El Litoral](https://www.ellitoral.com/politica/provinciasunidas-leydebiocombustibles-giselascaglia-quorum-santafe-biocombustibles_0_HTFjVxey0K.html), todas del 18/11. Gravedad sugerida 2 (lectura propia). La ausencia de los diputados catamarqueños sale solo de Perfil.
- **Estados actualizados:**
  - PRO, 28/10: pasa a **cerrada (acuerdo)**. El 17/11 sus diputados firmaron con disidencias parciales el dictamen del Presupuesto 2027 ([Parlamentario](https://www.parlamentario.com/2026/11/17/presupuesto-2027-con-la-ayuda-de-aliados-lla-obtuvo-dictamen-de-mayoria-y-se-debate-la-proxima-semana/) y [Perfil](https://www.perfil.com/noticias/amp/politica/discapacidad-rutas-y-universidades-el-gobierno-cedio-ante-sus-aliados-para-conseguir-dictamen-del-presupuesto-2027-avmeu3P1XoeP.phtml), 17/11) y la Mesa Ejecutiva resolvió acompañar la suspensión de las PASO con Ficha Limpia ([Perfil](https://perfil.com/politica/tras-la-reunion-de-la-mesa-que-encabezo-macri-el-pro-respalda-suspender-las-paso-y-pide-ficha-limpia-awvCk5K7QiFU) e [iProfesional](https://www.iprofesional.com/politica/469347-macri-confirmo-que-el-pro-apoyara-la-suspension-de-las-paso), 17/11). Lectura propia: los dos motivos de la entrada (dictamen sin firmar y rechazo a tocar las PASO) quedaron resueltos.
  - PASO, 01/11: sigue abierta. Cuarto intermedio sin firmas el 17/11 ([Parlamentario](https://www.parlamentario.com/2026/11/17/se-dilata-la-firma-del-dictamen-de-la-reforma-electoral-en-el-senado/)); dictamen con 11 firmas, tres en disidencia, el 18/11, tras retirar las colectoras ([Perfil](https://perfil.com/politica/sin-paso-ni-debate-obligatorio-pero-con-ficha-limpia-y-avales-digitales-punto-por-punto-que-cambia-con-la-reforma-electoral-aSa4A3V8Q8zD) y [Diario Panorama](https://diariopanorama.com/noticia/573444/gobierno-logro-dictamen-para-suspender-paso-2027-senado-debatira-reforma-electoral-proximo-jueves), 18/11). Sesión prevista para el 26/11, sin los 37 votos confirmados.
  - Presupuesto, 04/11: sigue abierta. Dictamen de mayoría con 27 firmas el 17/11 (UCR sin disidencias; universidades sin cambios en $7,3 billones); Provincias Unidas no firmó. Sesión prevista para el 25/11 (Perfil).
  - Bullrich, 11/11: sigue abierta. Volvió a la mesa política el 17/11 ([Perfil, 16/11](https://perfil.com/politica/tension-en-el-gobierno-por-las-paso-bullrich-vuelve-a-la-mesa-politica-de-karina-milei-pero-rechaza-las-colectoras-a3Pvj4p5Vxpz); [Diario Panorama, 17/11](https://www.diariopanorama.com/noticia/573258/con-patricia-bullrich-presente-karina-milei-reune-mesa-politica-medio-diferencias-internas)) y firmó el dictamen de las PASO el 18/11.
- **Relaciones actualizadas:** PRO, UCR, gobernadores que negocian, interna de LLA y CGT (solo lectura y `nota`). Vicepresidenta, Gabinete y gobernadores opositores, sin cambios.
- **Fracturas abiertas:** 14, igual que el corte anterior (una nueva abierta y una cerrada).

### Pendientes
- **CGT:** según [La Noticia Web (20/11)](https://www.lanoticiaweb.com.ar/la-cgt-prepara-una-nueva-marcha-para-el-26-de-noviembre-y-una-medida-de-fuerza-para-diciembre/), la mesa chica resolvió marchar el 26/11 a la Superintendencia de Servicios de Salud y prepara un cese de 2 a 4 horas para mediados de diciembre. Es una sola fuente con nombres; [Radio Dos (20/11)](https://www.radiodos.com.ar/217423-la-cgt-anuncio-un-paro-general-antes-de-fin-de-ano-cese-de-actividades-de-2-o-3-horas-por-turno) cita fuentes sin nombre. No se cargó como hecho. La nota de El Destape (20/11) volvió a dar redirección en bucle.
- **Mesa política del 17/11:** solo se encontraron notas previas; no hay crónica de lo resuelto.
- **Vicepresidenta:** no se encontró ningún hecho nuevo con fecha de la semana.
- **Renuncias:** no se encontraron salidas de primera o segunda línea entre el 14 y el 20/11.
- **iProfesional (18/11)** sobre la caída de la sesión de Diputados no abrió (permiso no respondido); se usaron Perfil, Contexto Tucumán y El Litoral.
- **Composición de Diputados en 2026:** sigue sin actualización.

## Corte del 27/11/2026
Búsqueda del 21/11 al 27/11/2026. Se agregó una entrada al timeline (34 en total), se actualizaron cuatro estados (uno pasó a cerrada) y seis relaciones.
- **Nueva entrada (26/11, gravedad sugerida 2):** en la sesión del Presupuesto 2027 el oficialismo perdió el capítulo de universidades (su texto se rechazó 121-130 y se aprobó el opositor de $11 billones) y el de INTA, INTI, SENASA y CONICET, con votos de aliados y de bloques de gobernadores que habían dado quórum (Infobae, elDiarioAR, Perfil; quién votó qué, solo El Cronista).
- **Estados actualizados (lectura propia):**
  - PASO, 01/11: pasa a **cerrada (acuerdo)**. Media sanción en el Senado por 43-29 el 26/11.
  - Presupuesto, 04/11: sigue abierta. Media sanción, con derrota en universidades; falta el Senado.
  - Quórum, 18/11: sigue abierta. El 26/11 Provincias Unidas, Catamarca, Tucumán y San Juan dieron quórum (La Posta Diario), pero los reclamos siguen.
  - Bullrich, 11/11: sigue abierta. Mesa política del 24/11 (Crónica) y declaraciones del 27/11 en radio Mitre (réplica de Examedia de TN, una sola fuente).
- **Relaciones actualizadas:** Vicepresidenta (sesión del 26/11 y viaje de Milei a Paraguay: El Destape y Crónica), CGT (marcha del 26/11 y cese de 4 horas en diciembre: La Gaceta, Ámbito, Perfil e Infobae), PRO, UCR, gobernadores que negocian (Fonplata) y opositores, e interna de LLA.
- **Fracturas abiertas:** 14, igual que el corte anterior.

### Pendientes
- Boletín Oficial del 21 al 27/11 (renuncias y designaciones) y titular actual del Ministerio del Interior: no se revisaron por el cupo de búsquedas web.
- Rumor de salida de Luis Caputo: desmentido por Quirno (El Destape, 26/11), sin origen identificado; no se cargó.
- Críticas anónimas de la Casa Rosada a Martín Menem (Infobae, 26/11): off the record, no se cargó.
- Fecha concreta del cese de 4 horas de la CGT; decreto de extraordinarias.

## Corte del 04/12/2026
Búsqueda del 28/11 al 04/12/2026. Sin entradas nuevas en el timeline; se actualizaron dos estados y dos relaciones.
- **Presupuesto (04/11):** sigue abierta. Perfil (27/11) informó que el gobierno buscaba bajar universidades a unos $9,5 billones en el Senado; Letra P (30/11, una sola fuente) que Bullrich y la bancada radical rechazaron cambiar el texto; Milei no descartó un veto (Perfil, 01/12). Comisión de Presupuesto del Senado convocada para el 03/12 y sesión prevista para el 17/12 (Parlamentario, 01/12).
- **Sesión del 26/11:** se precisó la votación del texto universitario (138-109-4 en la mayoría de las fuentes).
- **Relaciones actualizadas:** CGT (el Consejo Directivo fijó el 03/12 un cese de 4 horas para el lunes 21/12; la UTA no adhiere: Guau Formosa, Uno Santa Fe, Ámbito e iProfesional) y UCR (Letra P, 30/11).
- **Ministerio del Interior:** no existe desde el Decreto 571/2026 (BO 03/07/2026); sus funciones pasaron a la Jefatura de Gabinete de Diego Santilli, con una Vicejefatura de Interior a cargo de Gustavo Coria (Decreto 575/2026) ([Infobae, 03/07/2026](https://www.infobae.com/politica/2026/07/03/el-gobierno-elimino-el-ministerio-del-interior-y-santilli-absorbera-sus-funciones-bajo-la-jefatura-de-gabinete/)). Estaba pendiente.
- **Fracturas abiertas:** 14, igual que el corte anterior.

### Pendientes
- Revisión completa del Boletín Oficial del 21/11 al 04/12 (renuncias y designaciones): solo se halló la Resolución 2028/2026 de Economía sobre la firma de la Coordinación de Energía y Minería tras la salida de Daniel González (Ámbito, 27/11, una sola fuente).
- Rumores sobre la continuidad de Luis Caputo (Ámbito, 29/11): interpretación del medio, no se cargó.
- Hechos de la semana de la vicepresidenta: no se encontraron.

## Corte del 11/12/2026
Búsqueda del 05 al 11/12/2026. Sin entradas nuevas en el timeline; se actualizaron un estado y cuatro relaciones.
- **Presupuesto (26/11):** sigue abierta: sin dictamen en el Senado el 03/12; dictamen el 10/12 con 10 firmas tras un preacuerdo con las universidades por $9,3 billones, con disidencias de Espínola, Vischi y Fama. Sesión prevista el 17/12.
- **Relaciones actualizadas:** UCR (disidencias en el dictamen, Letra P 10/12), gobernadores opositores (Kicillof, Letra P 09/12), gobernadores que negocian (acto RIGI del 02/12, Perfil; reclamo por ARCA, iProfesional 07/12) y CGT (críticas de Aceiteros al paro de 4 horas, Contexto Tucumán 08/12).
- **10/12, tercer aniversario de gestión:** sin cadena nacional ni balance oficial; acto partidario de LLA en Pilar presentado como inicio de la campaña por la reelección, y cruce de Milei con la UCA (Perfil, 10/12). No se cargó como fractura.
- **Gabinete y vicepresidenta:** no se encontraron renuncias ni hechos en la semana.
- **Fracturas abiertas:** 14, igual que el corte anterior.

### Pendientes
- Revisión completa del Boletín Oficial del 21/11 al 11/12 (renuncias y designaciones).

## Corte del 18/12/2026
Búsqueda del 12 al 18/12/2026.
- **Timeline:** se agregó la división de Provincias Unidas en la votación de las PASO (16/12; Minutouno y C5N; gravedad 1). Se cerró la entrada del 18/11 (sesión caída por falta de quórum): el 16/12 la ley Malvinas obtuvo media sanción y se sancionó biocombustibles (lectura propia). Se actualizó la del Presupuesto (aprobado con cambios en el Senado el 17/12; vuelve a Diputados).
- **Fracturas abiertas:** 13 (antes 14).
- **Relaciones actualizadas:** Vicepresidenta (Instagram del 15/12: «quienes deciden son los 2 hermanos»; Noticias/Perfil), interna de LLA (Infobae 18/12, una sola fuente), PRO y UCR (votos del 16 y 17/12), gobernadores que negocian (cambios del Presupuesto en el Senado; La Gaceta 18/12), Gabinete (Decretos 1444 y 1445/2026 en la Vocería y Salud, 09/12; Análisis Digital) y CGT (cese de 4 horas del 21/12 sin movilización; ATE paro de 24 horas).
- **No cargado:** renuncia de Juan Antonio Lázara al directorio del Fondo Nacional de las Artes (La Nación, 18/12): no es del gabinete. La movilización de la CGT «del 18/12» fue en 2025.

### Pendientes
- Revisión completa del Boletín Oficial del 21/11 al 18/12 (renuncias y designaciones).
