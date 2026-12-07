"""Portadas de la línea «IA para empresas» (v2, 2026-12-07).
Marc: «siempre sale la misma foto». La v1 repetía la misma escena de oficina en las 12.
Aquí cada portada es una escena distinta (composición, objeto principal, fondo y luz).
Mismos nombres de archivo que la v1, así el bot del blog no cambia.
Uso: python portadas_empresas_v2.py <carpeta_salida>  -> <salida>/html/*.html (se capturan con Edge)."""
import os, sys

out = sys.argv[1]
os.makedirs(os.path.join(out, 'html'), exist_ok=True)

A = '#3ee6c8'; T = '#2d9494'; L = '#eaf4f0'; S = '#8aa39a'; D = '#06110f'; C = '#0c1d1a'; M = '#d3e6df'
AM = '#f2b84b'  # toque cálido, poco
FONT = 'font-family="Outfit,Arial,sans-serif"'


def bar(x, y, w, h=12, c=S, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}" opacity="{op}"/>'


def check(cx, cy, r=26, c=A):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
            f'<path d="M{cx-r*.45} {cy} l{r*.32} {r*.32} l{r*.55} -{r*.6}" stroke="{D}" stroke-width="{r*.22}" '
            f'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def card(x, y, w, h, fill=C, stroke=A, sw=3, rx=24):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chispa(x, y, s=1, c=A):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -18 L5 -5 L18 0 L5 5 L0 18 L-5 5 L-18 0 L-5 -5 Z" fill="{c}"/>'


def persona(x, y, s=1, camisa=T, pelo='#5b3a26'):
    """Busto sencillo (cabeza + hombros)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-60 120 C-60 50 -30 35 0 35 C30 35 60 50 60 120 Z" fill="{camisa}"/>'
            f'<circle cx="0" cy="0" r="34" fill="#f1c7a3"/>'
            f'<path d="M-36 2 A36 38 0 0 1 36 2 C28 -10 10 -14 -6 -12 C-20 -10 -30 -4 -36 2 Z" fill="{pelo}"/></g>')


ESCENAS = {}

# 1 · Presupuesto: documento grande inclinado + calculadora + monedas
ESCENAS['presupuesto'] = ('#123a33', (420, 450), f'''
<g transform="translate(560 470) rotate(-6)">
  <rect x="-210" y="-300" width="420" height="560" rx="26" fill="{L}"/>
  <text x="-160" y="-210" {FONT} font-size="44" font-weight="700" fill="{T}">PRESUPUESTO</text>
  {bar(-160,-170,180,10,S,.7)}
  {''.join(bar(-160,-110+i*58,300-(i%3)*60,16,M) + bar(110,-110+i*58,50,16,T) for i in range(5))}
  <rect x="-160" y="190" width="320" height="4" fill="{T}"/>
  <text x="160" y="240" text-anchor="end" {FONT} font-size="46" font-weight="700" fill="{D}">€</text>
  {bar(-160,212,150,18,T)}
</g>
<g transform="translate(1080 560) rotate(8)">
  <rect x="-130" y="-190" width="260" height="380" rx="30" fill="#14302b" stroke="{A}" stroke-width="4"/>
  <rect x="-100" y="-160" width="200" height="80" rx="12" fill="{D}"/>
  <text x="85" y="-103" text-anchor="end" {FONT} font-size="44" font-weight="700" fill="{A}">1.250</text>
  {''.join(f'<rect x="{-100+c*70}" y="{-55+r*62}" width="56" height="48" rx="12" fill="{A if (r,c)==(3,2) else T}" opacity="{1 if (r,c)==(3,2) else .75}"/>' for r in range(4) for c in range(3))}
</g>
{''.join(f'<ellipse cx="1340" cy="{760-i*22}" rx="70" ry="22" fill="{AM}" stroke="#c98f2a" stroke-width="4"/>' for i in range(5))}
{check(800, 220, 40)}
{chispa(1300, 280, 1.4)}{chispa(260, 200, 1)}
''')

# 2 · Factura: facturas que pasan por un escáner y caen ordenadas en una carpeta
ESCENAS['factura'] = ('#0f2f3a', (800, 380), f'''
<path d="M120 640 H1480" stroke="{T}" stroke-width="18" stroke-linecap="round" opacity=".5"/>
{''.join(f'<circle cx="{180+i*160}" cy="640" r="14" fill="{C}" stroke="{T}" stroke-width="4"/>' for i in range(9))}
{''.join(f'<g transform="translate({240+i*170} {470+(i%2)*14}) rotate({-8+i*5})"><rect x="-70" y="-110" width="140" height="190" rx="12" fill="{L}" opacity="{.55+i*.15}"/>' + ''.join(bar(-48,-80+k*30,96-(k%2)*30,10,S) for k in range(4)) + '</g>' for i in range(3))}
<rect x="690" y="250" width="220" height="380" rx="26" fill="#14302b" stroke="{A}" stroke-width="4"/>
<rect x="700" y="420" width="200" height="10" fill="{A}"/>
<rect x="690" y="380" width="220" height="90" fill="{A}" opacity=".18"/>
<text x="800" y="320" text-anchor="middle" {FONT} font-size="40" font-weight="700" fill="{A}">IA</text>
<g transform="translate(1250 470)">
  <path d="M-170 -150 H-40 L-10 -115 H170 V140 H-170 Z" fill="{T}"/>
  <rect x="-150" y="-90" width="300" height="200" rx="10" fill="{L}"/>
  {''.join(bar(-120,-60+k*36,240-(k%2)*60,12,S) for k in range(5))}
  <path d="M-170 -60 H170 V140 H-170 Z" fill="{T}" opacity=".85"/>
  {check(140, 120, 34)}
</g>
{chispa(1460, 220, 1.3)}{chispa(560, 200, .9)}
''')

# 3 · Calendario: calendario de pared grande con citas y avisos
ESCENAS['calendario'] = ('#12322a', (900, 470), f'''
<g transform="translate(700 470)">
  <rect x="-470" y="-330" width="940" height="640" rx="30" fill="{L}"/>
  <rect x="-470" y="-330" width="940" height="110" rx="30" fill="{T}"/><rect x="-470" y="-260" width="940" height="40" fill="{T}"/>
  <text x="-420" y="-255" {FONT} font-size="52" font-weight="700" fill="{L}">Semana</text>
  {''.join(f'<rect x="{-440+c*128}" y="{-200+r*120}" width="112" height="104" rx="14" fill="{M}"/>' for r in range(4) for c in range(7))}
  {''.join(f'<rect x="{-440+c*128+10}" y="{-200+r*120+14}" width="{w}" height="26" rx="8" fill="{col}"/>' for c, r, w, col in [(1,0,92,A),(3,1,92,T),(4,1,70,AM),(0,2,92,T),(5,2,92,A),(2,3,92,A),(6,0,80,T)])}
  <circle cx="-260" cy="-375" r="18" fill="{C}"/><circle cx="260" cy="-375" r="18" fill="{C}"/>
</g>
<g transform="translate(1330 300)">
  <rect x="-150" y="-60" width="300" height="120" rx="24" fill="{C}" stroke="{A}" stroke-width="4"/>
  {check(-90, 0, 30)}{bar(-40,-22,150,14,L)}{bar(-40,10,100,12,S)}
</g>
<g transform="translate(1360 560)">
  <rect x="-150" y="-60" width="300" height="120" rx="24" fill="{C}" stroke="{T}" stroke-width="4"/>
  <circle cx="-90" cy="0" r="30" fill="{AM}"/><path d="M-90 -14 v16 M-90 12 v2" stroke="{D}" stroke-width="7" stroke-linecap="round"/>
  {bar(-40,-22,150,14,L)}{bar(-40,10,100,12,S)}
</g>
{chispa(1480, 160, 1.2)}
''')

# 4 · Correo: sobres que vuelan por una ruta hasta una bandeja ordenada
ESCENAS['correo'] = ('#0f2c36', (1150, 430), f'''
<path d="M140 760 C 420 760, 420 300, 760 330 S 1120 600, 1220 420" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="14 16" opacity=".6"/>
{''.join(f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-80" y="-52" width="160" height="104" rx="12" fill="{L}"/><path d="M-80 -46 L0 12 L80 -46" fill="none" stroke="{T}" stroke-width="8" stroke-linejoin="round"/></g>' for x, y, r, s in [(230,700,-12,.9),(470,470,-20,1),(760,330,6,1.1),(1000,470,14,1)])}
<g transform="translate(1260 520)">
  <path d="M-200 -40 L-160 -130 H160 L200 -40 V140 H-200 Z" fill="#14302b" stroke="{A}" stroke-width="4"/>
  <path d="M-200 -40 H-70 L-50 0 H50 L70 -40 H200" fill="none" stroke="{A}" stroke-width="4"/>
  {''.join(f'<rect x="-150" y="{-120+i*22}" width="300" height="14" rx="7" fill="{L}" opacity="{.5+i*.15}"/>' for i in range(4))}
  <circle cx="170" cy="-140" r="46" fill="{A}"/><text x="170" y="-124" text-anchor="middle" {FONT} font-size="46" font-weight="700" fill="{D}">0</text>
</g>
<g transform="translate(300 260) rotate(-18)"><path d="M-90 0 L90 -60 L30 60 L10 10 Z" fill="{A}"/><path d="M10 10 L90 -60" stroke="{D}" stroke-width="5"/></g>
{chispa(1450, 210, 1.2)}
''')

# 5 · Chat: móvil grande en el centro con conversación y asistente
ESCENAS['chat'] = ('#103430', (800, 450), f'''
<g transform="translate(800 470)">
  <rect x="-210" y="-400" width="420" height="800" rx="56" fill="{D}" stroke="{L}" stroke-width="12"/>
  <rect x="-60" y="-380" width="120" height="22" rx="11" fill="#1a2c28"/>
  <rect x="-180" y="-330" width="360" height="80" rx="18" fill="#14302b"/>
  <circle cx="-130" cy="-290" r="26" fill="{A}"/><text x="-130" y="-280" text-anchor="middle" {FONT} font-size="26" font-weight="700" fill="{D}">IA</text>
  {bar(-90,-305,160,14,L)}{bar(-90,-280,100,10,S)}
  <rect x="-180" y="-220" width="250" height="90" rx="24" fill="#1c3a35"/>{bar(-155,-195,190,12,L)}{bar(-155,-168,130,12,S)}
  <rect x="-50" y="-110" width="230" height="90" rx="24" fill="{A}"/>{bar(-25,-85,170,12,D)}{bar(-25,-58,110,12,D,.6)}
  <rect x="-180" y="0" width="270" height="130" rx="24" fill="#1c3a35"/>{bar(-155,25,210,12,L)}{bar(-155,52,180,12,S)}{bar(-155,79,120,12,S)}
  <rect x="-50" y="150" width="230" height="60" rx="24" fill="{A}"/>{bar(-25,174,140,12,D)}
  <rect x="-180" y="300" width="360" height="66" rx="33" fill="#14302b"/><circle cx="145" cy="333" r="24" fill="{A}"/>
</g>
{''.join(f'<g transform="translate({x} {y})"><rect x="-110" y="-46" width="220" height="92" rx="28" fill="{f}" opacity=".9"/>' + bar(-80,-16,150,12,c) + bar(-80,8,100,10,c,.6) + '</g>' for x, y, f, c in [(330,300,L,S),(1270,640,T,L),(1290,300,'#14302b',S),(320,640,'#14302b',S)])}
{chispa(1100, 160, 1.2)}{chispa(480, 820, .9)}
''')

# 6 · Gráfica: cuadro de mando con tarjetas de datos y curva que sube
ESCENAS['grafica'] = ('#14303a', (1000, 500), f'''
<rect x="140" y="110" width="1320" height="700" rx="34" fill="{C}" stroke="{T}" stroke-width="4"/>
{''.join(f'<g transform="translate({200+i*320} 170)"><rect width="280" height="140" rx="20" fill="#14302b"/>{bar(26,30,120,12,S)}<text x="26" y="104" {FONT} font-size="50" font-weight="700" fill="{c}">{t}</text></g>' for i, (t, c) in enumerate([('+32%', A), ('128', L), ('4,8', L), ('-6 h', AM)]))}
<g transform="translate(200 360)">
  {''.join(f'<line x1="0" y1="{k*90}" x2="1200" y2="{k*90}" stroke="{T}" stroke-opacity=".25" stroke-width="2"/>' for k in range(5))}
  {''.join(f'<rect x="{40+i*140}" y="{360-h}" width="70" height="{h}" rx="12" fill="{T}" opacity=".55"/>' for i, h in enumerate([90,120,110,170,200,230,280,330]))}
  <path d="M40 300 C 200 280, 300 260, 420 220 S 700 200, 820 130 S 1080 40, 1160 20" fill="none" stroke="{A}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="1160" cy="20" r="20" fill="{A}"/><circle cx="1160" cy="20" r="40" fill="{A}" opacity=".2"/>
</g>
{chispa(1500, 90, 1.3)}
''')

# 7 · Seguridad: escudo grande con candado y llaves alrededor
ESCENAS['seguridad'] = ('#0e2a33', (800, 450), f'''
{''.join(f'<circle cx="800" cy="460" r="{r}" fill="none" stroke="{A}" stroke-opacity="{o}" stroke-width="3" stroke-dasharray="6 14"/>' for r, o in [(260,.5),(360,.3),(460,.15)])}
<g transform="translate(800 460)">
  <path d="M0 -250 L210 -170 L210 0 C210 140 105 220 0 260 C-105 220 -210 140 -210 0 L-210 -170 Z" fill="{T}"/>
  <path d="M0 -210 L170 -145 L170 0 C170 115 85 180 0 215 Z" fill="{A}" opacity=".25"/>
  <rect x="-80" y="-30" width="160" height="130" rx="22" fill="{L}"/>
  <path d="M-50 -30 v-44 a50 50 0 0 1 100 0 v44" fill="none" stroke="{L}" stroke-width="22"/>
  <circle cx="0" cy="25" r="18" fill="{T}"/><rect x="-7" y="30" width="14" height="40" rx="7" fill="{T}"/>
</g>
{''.join(f'<g transform="translate({x} {y})"><rect x="-70" y="-70" width="140" height="140" rx="30" fill="{C}" stroke="{A}" stroke-width="3"/>{ic}</g>' for x, y, ic in [
  (360, 260, f'<circle cx="-18" cy="0" r="24" fill="none" stroke="{AM}" stroke-width="10"/><path d="M6 0 H44 M30 0 V18 M42 0 V14" stroke="{AM}" stroke-width="10" stroke-linecap="round"/>'),
  (1240, 260, f'<rect x="-40" y="-30" width="80" height="60" rx="8" fill="none" stroke="{L}" stroke-width="8"/><path d="M-40 -18 L0 8 L40 -18" fill="none" stroke="{L}" stroke-width="8"/>'),
  (360, 680, f'<text x="0" y="16" text-anchor="middle" {FONT} font-size="46" font-weight="700" fill="{L}">***</text>'),
  (1240, 680, check(0, 0, 36))])}
{chispa(1460, 450, 1.1)}{chispa(140, 450, 1.1)}
''')

# 8 · Clientes: red de personas conectadas a una ficha central (CRM)
pos = [(300,230),(250,560),(520,760),(1080,760),(1350,560),(1300,230)]
ESCENAS['clientes'] = ('#12322a', (800, 450), f'''
{''.join(f'<path d="M{x} {y} Q {(x+800)/2} {(y+450)/2-60} 800 450" fill="none" stroke="{A}" stroke-width="4" stroke-dasharray="10 12" opacity=".55"/>' for x, y in pos)}
<defs><clipPath id="av"><circle r="76"/></clipPath></defs>
{''.join(f'<g transform="translate({x} {y})"><circle r="78" fill="{C}"/><g clip-path="url(#av)">{persona(0, -4, .95, [T, AM, "#3a6ea5", T, "#7a5ca8", AM][i], ["#5b3a26", "#2a2a2a", "#8a5a2b", "#2a2a2a", "#5b3a26", "#c98f2a"][i])}</g><circle r="78" fill="none" stroke="{A if i%2 else T}" stroke-width="4"/></g>' for i, (x, y) in enumerate(pos))}
<g transform="translate(800 450)">
  <rect x="-200" y="-150" width="400" height="300" rx="30" fill="{L}"/>
  <rect x="-200" y="-150" width="400" height="70" rx="30" fill="{T}"/><rect x="-200" y="-110" width="400" height="30" fill="{T}"/>
  <text x="-160" y="-100" {FONT} font-size="36" font-weight="700" fill="{L}">CRM</text>
  {''.join(f'<circle cx="-150" cy="{-40+k*60}" r="20" fill="{[A,T,AM][k]}"/>' + bar(-115,-50+k*60,200-(k%2)*50,14,S) + bar(110,-50+k*60,50,14,[A,T,AM][k]) for k in range(3))}
</g>
''')

# 9 · Reloj: reloj de arena grande y horas ganadas en una línea de tiempo
ESCENAS['reloj'] = ('#103430', (520, 450), f'''
<g transform="translate(520 450)">
  <rect x="-200" y="-330" width="400" height="40" rx="14" fill="{T}"/><rect x="-200" y="290" width="400" height="40" rx="14" fill="{T}"/>
  <path d="M-160 -290 H160 C160 -150 30 -60 30 0 C30 60 160 150 160 290 H-160 C-160 150 -30 60 -30 0 C-30 -60 -160 -150 -160 -290 Z" fill="{L}" opacity=".18" stroke="{L}" stroke-width="8"/>
  <path d="M-100 -200 H100 C80 -130 20 -70 0 -40 C-20 -70 -80 -130 -100 -200 Z" fill="{A}"/>
  <path d="M-6 -40 H6 V230 H-6 Z" fill="{A}" opacity=".7"/>
  <path d="M-140 280 C-110 180 -40 150 0 140 C40 150 110 180 140 280 Z" fill="{A}"/>
</g>
<g transform="translate(860 230)">
  {''.join(f'<g transform="translate(0 {k*150})"><rect width="580" height="110" rx="24" fill="{C}" stroke="{A if k==2 else T}" stroke-width="4"/><text x="34" y="72" {FONT} font-size="46" font-weight="700" fill="{A if k==2 else L}">{t}</text>{bar(230,34,260-(k%2)*70,14,S)}{bar(230,62,170,12,S,.6)}</g>' for k, t in enumerate(['8:00', '10:30', '+3 h']))}
</g>
{chispa(1480, 140, 1.2)}{chispa(200, 140, .9)}
''')

# 10 · Móvil: furgoneta en ruta con el móvil que manda el parte
ESCENAS['movil'] = ('#14303a', (1150, 400), f'''
<path d="M80 720 H1520" stroke="{T}" stroke-width="6" opacity=".5"/>
{''.join(f'<rect x="{120+i*180}" y="716" width="90" height="8" rx="4" fill="{L}" opacity=".35"/>' for i in range(8))}
<path d="M220 600 C 420 300, 760 520, 980 260" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="12 14" opacity=".6"/>
{''.join(f'<g transform="translate({x} {y})"><path d="M0 0 C-36 -40 -36 -90 0 -90 C36 -90 36 -40 0 0 Z" fill="{c}"/><circle cx="0" cy="-58" r="12" fill="{D}"/></g>' for x, y, c in [(220,600,T),(600,420,AM),(980,260,A)])}
<g transform="translate(470 610)">
  <path d="M-230 100 V-60 C-230 -90 -210 -110 -180 -110 H90 L190 -10 H230 V100 Z" fill="{L}"/>
  <path d="M100 -95 L180 -20 H100 Z" fill="#9fd9ce"/>
  <rect x="-200" y="-80" width="250" height="60" rx="10" fill="{T}"/>
  <text x="-75" y="-38" text-anchor="middle" {FONT} font-size="34" font-weight="700" fill="{L}">OBRA</text>
  <circle cx="-140" cy="100" r="44" fill="{D}" stroke="{S}" stroke-width="12"/><circle cx="140" cy="100" r="44" fill="{D}" stroke="{S}" stroke-width="12"/>
</g>
<g transform="translate(1220 450) rotate(6)">
  <rect x="-140" y="-270" width="280" height="540" rx="40" fill="{D}" stroke="{L}" stroke-width="10"/>
  <rect x="-110" y="-220" width="220" height="70" rx="14" fill="{T}"/><text x="0" y="-174" text-anchor="middle" {FONT} font-size="32" font-weight="700" fill="{L}">Parte</text>
  {''.join(check(-75, -100+k*80, 20) + bar(-40,-108+k*80,140-(k%2)*40,14,L) for k in range(3))}
  <rect x="-110" y="150" width="220" height="70" rx="35" fill="{A}"/><text x="0" y="197" text-anchor="middle" {FONT} font-size="30" font-weight="700" fill="{D}">Enviado</text>
</g>
{chispa(1480, 150, 1.2)}
''')

# 11 · Engranajes: flujo de automatización (bloques conectados) con engranaje
ESCENAS['engranajes'] = ('#0f2f3a', (800, 450), f'''
{''.join(f'<path d="M{x1} {y1} C {x1+90} {y1}, {x2-90} {y2}, {x2} {y2}" fill="none" stroke="{A}" stroke-width="5" opacity=".7"/>' for x1, y1, x2, y2 in [(390,300,590,450),(390,620,590,450),(1010,450,1210,300),(1010,450,1210,620)])}
{''.join(f'<g transform="translate({x} {y})"><rect x="-150" y="-80" width="300" height="160" rx="26" fill="{C}" stroke="{c}" stroke-width="4"/><circle cx="-90" cy="0" r="36" fill="{c}"/>{bar(-40,-22,150,14,L)}{bar(-40,10,100,12,S)}</g>' for x, y, c in [(240,300,T),(240,620,AM),(1360,300,A),(1360,620,T)])}
<g transform="translate(800 450)">
  {''.join(f'<rect x="-26" y="-210" width="52" height="70" rx="10" fill="{L}" transform="rotate({k*45})"/>' for k in range(8))}
  <circle r="170" fill="{L}"/><circle r="120" fill="{C}"/>
  <text y="22" text-anchor="middle" {FONT} font-size="64" font-weight="700" fill="{A}">IA</text>
</g>
<g transform="translate(1010 190) rotate(15)">{''.join(f'<rect x="-12" y="-74" width="24" height="34" rx="6" fill="{A}" transform="rotate({k*45})"/>' for k in range(8))}<circle r="58" fill="{A}"/><circle r="24" fill="{C}"/></g>
''')

# 12 · Tareas: tablero con tres columnas y tarjetas que avanzan
ESCENAS['tareas'] = ('#12322a', (1100, 450), f'''
{''.join(f'<g transform="translate({180+i*430} 140)"><rect width="390" height="640" rx="28" fill="{C}" stroke="{T}" stroke-width="3"/><text x="30" y="62" {FONT} font-size="38" font-weight="700" fill="{c}">{t}</text><rect x="30" y="84" width="330" height="4" rx="2" fill="{c}" opacity=".5"/></g>' for i, (t, c) in enumerate([('Pendiente', S), ('En marcha', AM), ('Hecho', A)]))}
{''.join(f'<g transform="translate({210+col*430} {250+k*130})"><rect width="330" height="108" rx="18" fill="{L}"/>' + bar(24,26,200-(k%2)*60,14,S) + bar(24,56,130,12,M) + (check(290, 54, 22) if col == 2 else f'<circle cx="290" cy="54" r="20" fill="none" stroke="{[S, AM][col]}" stroke-width="6"/>') + '</g>' for col, n in [(0, 3), (1, 2), (2, 4)] for k in range(n))}
<g transform="translate(830 520) rotate(-5)" opacity=".95"><rect width="330" height="108" rx="18" fill="{A}"/>{bar(24,26,200,14,D)}{bar(24,56,130,12,D,.6)}</g>
<path d="M800 470 C 880 430, 960 430, 1020 470" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="10 10"/>
{chispa(1500, 110, 1.2)}
''')

ORDEN = ['presupuesto', 'factura', 'calendario', 'correo', 'chat', 'grafica', 'seguridad', 'clientes', 'reloj', 'movil', 'engranajes', 'tareas']
for i, nombre in enumerate(ORDEN):
    fondo, (gx, gy), cuerpo = ESCENAS[nombre]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{fondo}"/><stop offset="1" stop-color="#06110f"/></linearGradient>
<radialGradient id="r" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3ee6c8" stop-opacity=".2"/><stop offset="1" stop-color="#3ee6c8" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#g)"/>
<g opacity=".06" stroke="#3ee6c8">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="900"/>' for x in range(0, 1601, 80))}{''.join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}"/>' for y in range(0, 901, 80))}</g>
<circle cx="{gx}" cy="{gy}" r="460" fill="url(#r)"/>
{cuerpo}
</svg>'''
    html = f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700&display=block" rel="stylesheet"><style>html,body{{margin:0;background:#06110f;overflow:hidden}}svg{{display:block}}</style></head><body>{svg}</body></html>'
    open(os.path.join(out, 'html', f'empresa-{i+1:02d}-{nombre}.html'), 'w', encoding='utf-8').write(html)
print(len(ORDEN), 'portadas')
