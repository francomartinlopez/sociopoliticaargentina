#!/usr/bin/env python3
"""Genera datos-informe.json (raíz del sitio) para la web de informes de Plexum.

Especificación: «Datos que cada web publica para la web de informes de Plexum», v1.3,
parte común y apartado 5 (Monitor Sociopolítico). No cambia nada de lo que se ve en el sitio.

Uso, desde la raíz del repositorio y después de build_hechos.py:
    python3 datos/generar_informe.py

Publica solo lo que el sitio ya muestra:
- Indicadores: hechos de conflictividad relevados en el último mes completo, total nacional,
  por provincia (las 24, grupo «provincia») y por rubro productivo (grupo «rubro»), cada uno con su serie
  mensual desde el primer mes completo del relevamiento (COBERTURA_DESDE), hasta 25 meses.
  Los conteos salen de ev.jsonl, que guarda todos los hechos cargados (hechos.json solo tiene los últimos 12 meses).
- Novedades «conflicto»: paros, tomas y movilizaciones de los últimos 90 días de rubros productivos
  (industria, agro, minería, energía, construcción, comercio y servicios) y multisectoriales.
- Faltantes: paritarias por gremio (el sitio no las publica).
"""
import calendar, hashlib, json, re, unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
SITIO = 'https://francomartinlopez.github.io/sociopoliticaargentina/'
URL_CONF = SITIO + '#conflictividad'
FUENTE = 'Relevamiento propio de medios del Monitor Sociopolítico (cada hecho con sus fuentes)'
EJE = 'Política nacional'
# el relevamiento empezó el 20/11/2025: el primer mes completo es diciembre de 2025.
# Los meses anteriores no se publican porque su conteo estaría incompleto.
COBERTURA_DESDE = '2025-12'

PROV = {
    'BUENOS AIRES': 'Buenos Aires', 'CIUDAD AUTONOMA DE BUENOS AIRES': 'CABA', 'CATAMARCA': 'Catamarca', 'CHACO': 'Chaco',
    'CHUBUT': 'Chubut', 'CORDOBA': 'Córdoba', 'CORRIENTES': 'Corrientes', 'ENTRE RIOS': 'Entre Ríos', 'FORMOSA': 'Formosa',
    'JUJUY': 'Jujuy', 'LA PAMPA': 'La Pampa', 'LA RIOJA': 'La Rioja', 'MENDOZA': 'Mendoza', 'MISIONES': 'Misiones',
    'NEUQUEN': 'Neuquén', 'RIO NEGRO': 'Río Negro', 'SALTA': 'Salta', 'SAN JUAN': 'San Juan', 'SAN LUIS': 'San Luis',
    'SANTA CRUZ': 'Santa Cruz', 'SANTA FE': 'Santa Fe', 'SANTIAGO DEL ESTERO': 'Santiago del Estero',
    'TIERRA DEL FUEGO': 'Tierra del Fuego', 'TUCUMAN': 'Tucumán'}
# rubro del sitio -> rubro de la lista cerrada del informe
RUBRO = {'industria': 'Industria', 'agro': 'Agro', 'mineria': 'Minería', 'energia': 'Energía',
         'construccion': 'Construcción', 'comercio_servicios': 'Comercio y servicios'}
# categorías que son medidas de fuerza o movilizaciones (no atentados, motines ni conflictos policiales)
CAT = {'paro': 'Paro', 'toma': 'Toma de empresa', 'mpac': 'Movilización', 'mvio': 'Movilización con incidentes'}


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def palabras(t, n=60):
    w = t.split()
    if len(w) <= n:
        return t
    corto = ' '.join(w[:n])
    fin = corto.rfind('. ')
    return corto[:fin + 1] if fin > len(corto) * 0.5 else corto.rstrip(',;:') + '…'


def alcance(nivel, prov='', loc=''):
    return {'nivel': nivel, 'provincia': prov, 'localidad': loc, 'pais': 'Argentina'}


def main():
    d = json.loads((RAIZ / 'datos/conflictividad/hechos.json').read_text(encoding='utf-8'))
    H = d['hechos']
    EV = [json.loads(l) for l in (RAIZ / 'datos/conflictividad/ev.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    corte = date.fromisoformat(d['meta']['actualizado'][:10])

    # último mes completo al corte y el anterior
    fin = corte.replace(day=1) - timedelta(days=1)
    ini = fin.replace(day=1)
    per = ini.strftime('%Y-%m')

    # meses de la serie: desde el primer mes completo del relevamiento hasta el último mes completo, máx. 25
    meses, m = [], date.fromisoformat(COBERTURA_DESDE + '-01')
    while m <= ini:
        meses.append(m)
        m = (m + timedelta(days=32)).replace(day=1)
    meses = meses[-25:]
    ultimo_dia = lambda m: m.replace(day=calendar.monthrange(m.year, m.month)[1]).isoformat()
    interanual = len(meses) >= 13

    def ind(id_, nombre, filtro, alc, rubros=(), grupo=None):
        cuenta = lambda m: sum(1 for h in EV if h['fecha'][:7] == m.strftime('%Y-%m') and filtro(h))
        serie = [{'fecha': ultimo_dia(m), 'valor': cuenta(m)} for m in meses]
        v = serie[-1]['valor']
        r = {'id': id_, 'nombre': nombre, 'valor': v, 'unidad': 'hechos relevados',
             'tipo_valor': 'nivel', 'frecuencia': 'mensual',
             'comparar': ['mensual', 'interanual'] if interanual else ['mensual'],
             'fecha_dato': fin.isoformat(), 'periodo': per, 'fuente_original': FUENTE, 'eje': EJE,
             'alcance': alc, 'rubros': list(rubros), 'subrubros': [], 'exposicion': [], 'url': URL_CONF,
             'serie': serie}
        if len(serie) >= 2:
            r['variacion'] = {'valor': v - serie[-2]['valor'], 'unidad': 'hechos', 'contra': 'mes anterior'}
        if grupo:
            r['grupo'] = grupo
        return r

    indicadores = [ind('conflictividad-mes-nacional', 'Conflictos relevados en el mes · total del país',
                       lambda h: True, alcance('nacional'))]
    for k, p in PROV.items():
        indicadores.append(ind(f'conflictividad-mes-{slug(p)}', f'Conflictos relevados en el mes · {p}',
                               lambda h, k=k: h['provincia'] == k, alcance('provincia', p),
                               grupo={'id': 'conflictividad-mes-por-provincia', 'nombre': 'Conflictos relevados en el mes por provincia',
                                      'dimension': 'provincia', 'clave': p}))
    for k, r in RUBRO.items():
        indicadores.append(ind(f'conflictividad-mes-rubro-{slug(r)}', f'Conflictos relevados en el mes · {r}',
                               lambda h, k=k: h.get('rubro') == k, alcance('nacional'), [r],
                               grupo={'id': 'conflictividad-mes-por-rubro', 'nombre': 'Conflictos relevados en el mes por rubro',
                                      'dimension': 'rubro', 'clave': r}))

    # novedades: últimos 90 días, rubros productivos y multisectoriales, medidas de fuerza y movilizaciones
    desde = (corte - timedelta(days=90)).isoformat()
    novedades = []
    for h in sorted(H, key=lambda h: h['fecha'], reverse=True):
        rub = h.get('rubro')
        if h['fecha'] < desde or h['categoria'] not in CAT or (rub not in RUBRO and rub != 'multisectorial'):
            continue
        p = PROV[h['provincia']]
        desc = h['descripcion']
        nacional = rub == 'multisectorial' and re.search(r'\b(nacional|paro general|todo el país)\b', desc, re.I)
        loc = re.sub(r'\s*\(.*\)\s*$', '', h['lugar']).strip()
        alc = alcance('nacional') if nacional else alcance('localidad', p, loc)
        rub_lbl = RUBRO.get(rub, 'Multisectorial')
        lugar = 'alcance nacional' if nacional else (loc if loc == p else f"{loc} ({p})")
        novedades.append({
            'id': f"{h['fecha']}-{slug(h['lugar'])}-{hashlib.sha1(desc.encode()).hexdigest()[:6]}",
            'fecha_dato': h['fecha'],
            'titulo': f"{CAT[h['categoria']]} · {rub_lbl} · {lugar}",
            'resumen': palabras(desc),
            'tipo': 'conflicto', 'eje': EJE, 'alcance': alc,
            'rubros': [RUBRO[rub]] if rub in RUBRO else [],
            'subrubros': [], 'exposicion': [],
            'url': (h.get('fuentes') or [URL_CONF])[0]})

    faltantes = [{'id': 'paritarias-por-gremio', 'nombre': 'Paritarias por gremio',
                  'motivo': 'El sitio todavía no publica paritarias: no hay sección ni fuente cargada.',
                  'ultimo_dato': None}]

    out = {'web': 'Monitor Sociopolítico', 'version': '1.3',
           'generado': datetime.now(ZoneInfo('America/Argentina/Buenos_Aires')).isoformat(timespec='seconds'),
           'indicadores': indicadores, 'novedades': novedades, 'agenda': [], 'faltantes': faltantes}
    (RAIZ / 'datos-informe.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'datos-informe.json: {len(indicadores)} indicadores ({per}, serie de {len(meses)} meses), {len(novedades)} novedades desde {desde}, '
          f'{len(faltantes)} faltantes')


if __name__ == '__main__':
    main()
