# Guía de actualización — Monitor Sociopolítico Argentino

El sitio es estático: `index.html` (estructura, mapas y gráficos), `argentina.json` (mapa base de provincias y departamentos, no se toca) y la carpeta `datos/` (todos los datos). **Para actualizar se cambian solo los archivos de `datos/`**, salvo que haga falta un bloque nuevo.

## Reglas editoriales

- **Qué cubre:** solo variables sociales y políticas de la Argentina. Nada de economía, clima ni política internacional: eso está en datosargentina, alertahidrica y monitormundial.
- **Tono:** neutral. Se muestran datos y posiciones de todos los sectores, sin línea editorial.
- **Idioma:** español rioplatense, claro y sin jerga.
- **Datos con fuente:** cada dato lleva fuente (`f`), enlace (`url`) y fecha (`fecha`). No se inventa ni se completa de memoria: si no hay fuente, el dato queda en «—» con una nota.
- **Cifras sensibles** (votaciones, resultados, muertos en conflictos, encuestas): se verifican en al menos dos fuentes.
- **Juicios propios** (por ejemplo, la clasificación de afinidad): se marcan como «lectura propia» y se publican con su criterio.

## Criterios fijos

- **Electoral:** solo las dos últimas elecciones de cada cargo (presidente, gobernador, intendente de ciudades de más de 100.000 habitantes, Congreso nacional y legislaturas provinciales). El Congreso compara las dos últimas elecciones solo legislativas.
  - **Afinidad:** cada fuerza va a izquierda, centro o derecha según `datos/electoral/fuerzas.json` (campo `bloque` y `motivo`). El kirchnerismo y la izquierda (FIT) van juntos; Cambiemos/JxC y LLA van juntos; los partidos provinciales que no se alinean con un extremo van al centro.
  - **Tendencia:** por partido, cada fuerza contra sí misma; por afinidad, cada bloque contra sí mismo.
- **Postura de los gobernadores (lectura propia):** afín = aliado electoral de LLA en 2025 o apoyo explícito a la agenda del gobierno; neutral = acompaña algunas iniciativas y se opone a otras; opositora = confronta abiertamente. Cada clasificación lleva sus hechos con fuente.
- **Afinidades políticas:** provincia afín si sus senadores votaron con el gobierno 2/3 o más de las votaciones nominales en general desde diciembre de 2025; opositora si fue 1/3 o menos; neutral en el medio. Abstención = medio voto; ausencias no cuentan. Transferencias discrecionales (no automáticas + ATN, últimos 12 meses) divididas por el presupuesto total de cada provincia.
- **Votaciones:** lista cerrada de leyes, decretos y pliegos relevantes desde el 10/12/2023 (`datos/congreso/votaciones.json`). Se agrega una votación nueva solo si es de las más importantes del período.
- **Conflictividad:** últimos 12 meses. Tamaño del punto por personas involucradas, en 5 tramos. Daños en 4 niveles (sin daños, menores, importantes, graves).
  - **Rubro (campo `rubro` en `ev.jsonl`, obligatorio en cada hecho):** sector de actividad en el que se origina el conflicto, no el tipo de hecho. Valores: `industria` (fábricas, frigoríficos, ingenios y otra agroindustria, autopartes, metalúrgicos), `agro` (productores, tareferos, peones, cooperativas rurales), `mineria` (trabajadores, proveedores y comunidades frente a proyectos mineros, incluidas las protestas ambientales contra la minería y por la Ley de Glaciares), `energia` (petróleo, gas, electricidad y combustibles, privados o mixtos), `construccion` (obra pública o privada, UOCRA, cooperativas de obra), `comercio_servicios` (comercio, gastronomía, transporte, logística, bancos, servicios portuarios y otros servicios privados), `publico` (administración nacional, provincial y municipal, educación, salud, justicia, universidades, organismos científicos y fuerzas de seguridad que reclaman como trabajadores), `multisectorial` (paros generales y marchas de la CGT, las CTA u otras centrales que reúnen gremios de varios sectores) y `sin_rubro` (jubilados, derechos humanos, género, motines, atentados, reclamos de comunidades por servicios y protestas políticas). Si un hecho encaja en dos, va el sector del empleador o de la actividad en disputa. `build_hechos.py` rechaza un hecho sin rubro válido.
  - **Cobertura por rubro:** cada semana, además de los paros estatales y las marchas, buscar a propósito conflictos en el sector privado: despidos, suspensiones, tomas y paros en fábricas (UOM, SMATA, alimentación, textiles, frigoríficos), el campo (productores, tractorazos, cortes rurales), la minería y la energía (petroleros, Vaca Muerta, litio, cobre), la construcción (UOCRA, obras paralizadas) y el comercio y los servicios (comercio, transporte, bancos, gastronomía, aeronáuticos, puertos). Así el desglose por rubro no queda sesgado hacia el sector público, que es el que más cubren los medios.
- **Opinión pública:** solo consultoras con ficha técnica, mínimo tres por mes para el promedio.
- **Homicidios:** solo homicidios dolosos (SNIC, Ministerio de Seguridad).
- **Gobernabilidad:** estados y gravedad son lectura propia, con los criterios escritos en `datos/gobernabilidad/fracturas.json`.
- **Corrupción:** cada causa muestra su etapa judicial real (denuncia, imputación, procesamiento, juicio, condena) y, si se cerró sin condena, cómo (desestimación, sobreseimiento o absolución). Nunca se presenta una denuncia como hecho probado.

## Fuentes y accesos

- Sitios que tienen que estar habilitados en la sesión: datos.gob.ar, www.argentina.gob.ar, resultados.gob.ar, datos.jus.gob.ar, www.presupuestoabierto.gob.ar, www.electoral.gob.ar.
- Cada carpeta de `datos/` tiene su `FUENTES.md` con fuentes, controles y faltantes. Los scripts de reconstrucción están documentados ahí.
- Mapa base: `argentina.json` se genera con `geo.mjs` (topojson de departamentos de mgaitan/departamentos_argentina). Los puntos de conflictividad e intendencias se proyectan con el mismo script.

## Frecuencia

- **Semanal (viernes, publicación a las 20 h de Argentina; corte de datos el mismo viernes a la tarde):** conflictividad, opinión pública, votaciones nuevas, DNU y vetos, gobernabilidad, institucionalidad, postura de los gobernadores, alineamiento de los senadores, calendario político y prensa.
- **Cuando sale el dato:** transferencias (ATN mensual; no automáticas por año en Presupuesto Abierto), DNU firmados (base Infoleg en datos.jus.gob.ar, se actualiza cada mes), homicidios (anual, SNIC), elecciones (después de cada elección: nacionales, gobernador, intendentes y legislaturas), justicia (designaciones o cambios en la Corte).

## Paso a paso semanal

1. Clonar `francomartinlopez/sociopoliticaargentina` y leer los archivos de `datos/`.
2. Actualizar la fecha de corte en `datos/meta.json`.
3. Cargar los hechos nuevos de conflictividad (en `datos/conflictividad/ev.jsonl`, cada uno con su provincia y su rubro; después correr `python3 datos/conflictividad/build_hechos.py AAAA-MM-DD` con la fecha de corte), las encuestas nuevas, las votaciones nuevas, los DNU, vetos e insistencias, y las novedades del calendario.
4. Si hubo una elección: cargar el resultado por provincia y por departamento en `datos/electoral/` y correr la tendencia contra la elección anterior.
4 bis. **Archivo para la web de informes de Plexum:** correr `python3 datos/generar_informe.py` (después de `build_hechos.py`). Regenera `datos-informe.json` en la raíz: hechos de conflictividad del último mes completo (total, por provincia y por rubro productivo), las novedades «conflicto» de los últimos 90 días en rubros productivos y multisectoriales, y las paritarias como faltante mientras el sitio no las publique. No cambia nada de lo que se ve en la web. Sigue la especificación «Datos que cada web publica para la web de informes de Plexum» v1.3 (parte común y apartado 5): cada indicador lleva su serie mensual desde diciembre de 2025 (primer mes completo del relevamiento) y los grupos por provincia y por rubro. Los `id` de los indicadores no se cambian nunca. Las series salen de `datos/conflictividad/ev.jsonl`: **no borrar hechos viejos de ese archivo**, aunque ya no aparezcan en el mapa de 12 meses.
5. **Verificar:** validar el JSON; levantar `python3 -m http.server`, abrir el sitio con Playwright, revisar que no haya errores de consola ni «—» nuevos sin nota, y revisar a ojo tres bloques al azar.
6. **Publicar:** commit («Actualización semanal: corte DD/MM») y push a `main`. GitHub Pages publica solo.
7. **Avisar:** no se manda mail si todo salió bien: el sábado a la mañana otra tarea arma el boletín semanal leyendo los cambios del repositorio. Los datos que quedaron sin fuente se anotan en los propios archivos (`faltantes`, notas o `FUENTES.md`). Solo si falla la publicación se avisa por mail a francomartinlopez@gmail.com.
