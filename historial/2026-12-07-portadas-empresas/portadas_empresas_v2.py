"""Portadas de la línea «IA para empresas» (v2, 2026-12-07). 30 escenas, colores del diseño azul eléctrico (#2E9BFF, negro y blanco) con destellos.
Marc: «siempre sale la misma foto». La v1 repetía la misma escena de oficina en las 12.
Aquí cada portada es una escena distinta (composición, objeto principal, fondo y luz).
Mismos nombres de archivo que la v1, así el bot del blog no cambia.
Uso: python portadas_empresas_v2.py <carpeta_salida>  -> <salida>/html/*.html (se capturan con Edge)."""
import os, sys

out = sys.argv[1]
os.makedirs(os.path.join(out, 'html'), exist_ok=True)

A = '#2E9BFF'; T = '#1F5FB8'; L = '#F4F7FF'; S = '#8D9AB8'; D = '#05070D'; C = '#0A1020'; M = '#DCE4F5'
AM = '#FF8A3D'  # toque cálido, poco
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
ESCENAS['presupuesto'] = ('#0B1A3A', (420, 450), f'''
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
  <rect x="-130" y="-190" width="260" height="380" rx="30" fill="#0F1A33" stroke="{A}" stroke-width="4"/>
  <rect x="-100" y="-160" width="200" height="80" rx="12" fill="{D}"/>
  <text x="85" y="-103" text-anchor="end" {FONT} font-size="44" font-weight="700" fill="{A}">1.250</text>
  {''.join(f'<rect x="{-100+c*70}" y="{-55+r*62}" width="56" height="48" rx="12" fill="{A if (r,c)==(3,2) else T}" opacity="{1 if (r,c)==(3,2) else .75}"/>' for r in range(4) for c in range(3))}
</g>
{''.join(f'<ellipse cx="1340" cy="{760-i*22}" rx="70" ry="22" fill="{AM}" stroke="#D9652A" stroke-width="4"/>' for i in range(5))}
{check(800, 220, 40)}
{chispa(1300, 280, 1.4)}{chispa(260, 200, 1)}
''')

# 2 · Factura: facturas que pasan por un escáner y caen ordenadas en una carpeta
ESCENAS['factura'] = ('#0A1633', (800, 380), f'''
<path d="M120 640 H1480" stroke="{T}" stroke-width="18" stroke-linecap="round" opacity=".5"/>
{''.join(f'<circle cx="{180+i*160}" cy="640" r="14" fill="{C}" stroke="{T}" stroke-width="4"/>' for i in range(9))}
{''.join(f'<g transform="translate({240+i*170} {470+(i%2)*14}) rotate({-8+i*5})"><rect x="-70" y="-110" width="140" height="190" rx="12" fill="{L}" opacity="{.55+i*.15}"/>' + ''.join(bar(-48,-80+k*30,96-(k%2)*30,10,S) for k in range(4)) + '</g>' for i in range(3))}
<rect x="690" y="250" width="220" height="380" rx="26" fill="#0F1A33" stroke="{A}" stroke-width="4"/>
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
ESCENAS['calendario'] = ('#0D1838', (900, 470), f'''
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
ESCENAS['correo'] = ('#091430', (1150, 430), f'''
<path d="M140 760 C 420 760, 420 300, 760 330 S 1120 600, 1220 420" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="14 16" opacity=".6"/>
{''.join(f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-80" y="-52" width="160" height="104" rx="12" fill="{L}"/><path d="M-80 -46 L0 12 L80 -46" fill="none" stroke="{T}" stroke-width="8" stroke-linejoin="round"/></g>' for x, y, r, s in [(230,700,-12,.9),(470,470,-20,1),(760,330,6,1.1),(1000,470,14,1)])}
<g transform="translate(1260 520)">
  <path d="M-200 -40 L-160 -130 H160 L200 -40 V140 H-200 Z" fill="#0F1A33" stroke="{A}" stroke-width="4"/>
  <path d="M-200 -40 H-70 L-50 0 H50 L70 -40 H200" fill="none" stroke="{A}" stroke-width="4"/>
  {''.join(f'<rect x="-150" y="{-120+i*22}" width="300" height="14" rx="7" fill="{L}" opacity="{.5+i*.15}"/>' for i in range(4))}
  <circle cx="170" cy="-140" r="46" fill="{A}"/><text x="170" y="-124" text-anchor="middle" {FONT} font-size="46" font-weight="700" fill="{D}">0</text>
</g>
<g transform="translate(300 260) rotate(-18)"><path d="M-90 0 L90 -60 L30 60 L10 10 Z" fill="{A}"/><path d="M10 10 L90 -60" stroke="{D}" stroke-width="5"/></g>
{chispa(1450, 210, 1.2)}
''')

# 5 · Chat: móvil grande en el centro con conversación y asistente
ESCENAS['chat'] = ('#0C1A3C', (800, 450), f'''
<g transform="translate(800 470)">
  <rect x="-210" y="-400" width="420" height="800" rx="56" fill="{D}" stroke="{L}" stroke-width="12"/>
  <rect x="-60" y="-380" width="120" height="22" rx="11" fill="#1A2238"/>
  <rect x="-180" y="-330" width="360" height="80" rx="18" fill="#0F1A33"/>
  <circle cx="-130" cy="-290" r="26" fill="{A}"/><text x="-130" y="-280" text-anchor="middle" {FONT} font-size="26" font-weight="700" fill="{D}">IA</text>
  {bar(-90,-305,160,14,L)}{bar(-90,-280,100,10,S)}
  <rect x="-180" y="-220" width="250" height="90" rx="24" fill="#152442"/>{bar(-155,-195,190,12,L)}{bar(-155,-168,130,12,S)}
  <rect x="-50" y="-110" width="230" height="90" rx="24" fill="{A}"/>{bar(-25,-85,170,12,D)}{bar(-25,-58,110,12,D,.6)}
  <rect x="-180" y="0" width="270" height="130" rx="24" fill="#152442"/>{bar(-155,25,210,12,L)}{bar(-155,52,180,12,S)}{bar(-155,79,120,12,S)}
  <rect x="-50" y="150" width="230" height="60" rx="24" fill="{A}"/>{bar(-25,174,140,12,D)}
  <rect x="-180" y="300" width="360" height="66" rx="33" fill="#0F1A33"/><circle cx="145" cy="333" r="24" fill="{A}"/>
</g>
{''.join(f'<g transform="translate({x} {y})"><rect x="-110" y="-46" width="220" height="92" rx="28" fill="{f}" opacity=".9"/>' + bar(-80,-16,150,12,c) + bar(-80,8,100,10,c,.6) + '</g>' for x, y, f, c in [(330,300,L,S),(1270,640,T,L),(1290,300,'#0F1A33',S),(320,640,'#0F1A33',S)])}
{chispa(1100, 160, 1.2)}{chispa(480, 820, .9)}
''')

# 6 · Gráfica: cuadro de mando con tarjetas de datos y curva que sube
ESCENAS['grafica'] = ('#0E1B3A', (1000, 500), f'''
<rect x="140" y="110" width="1320" height="700" rx="34" fill="{C}" stroke="{T}" stroke-width="4"/>
{''.join(f'<g transform="translate({200+i*320} 170)"><rect width="280" height="140" rx="20" fill="#0F1A33"/>{bar(26,30,120,12,S)}<text x="26" y="104" {FONT} font-size="50" font-weight="700" fill="{c}">{t}</text></g>' for i, (t, c) in enumerate([('+32%', A), ('128', L), ('4,8', L), ('-6 h', AM)]))}
<g transform="translate(200 360)">
  {''.join(f'<line x1="0" y1="{k*90}" x2="1200" y2="{k*90}" stroke="{T}" stroke-opacity=".25" stroke-width="2"/>' for k in range(5))}
  {''.join(f'<rect x="{40+i*140}" y="{360-h}" width="70" height="{h}" rx="12" fill="{T}" opacity=".55"/>' for i, h in enumerate([90,120,110,170,200,230,280,330]))}
  <path d="M40 300 C 200 280, 300 260, 420 220 S 700 200, 820 130 S 1080 40, 1160 20" fill="none" stroke="{A}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="1160" cy="20" r="20" fill="{A}"/><circle cx="1160" cy="20" r="40" fill="{A}" opacity=".2"/>
</g>
{chispa(1500, 90, 1.3)}
''')

# 7 · Seguridad: escudo grande con candado y llaves alrededor
ESCENAS['seguridad'] = ('#081330', (800, 450), f'''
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
ESCENAS['clientes'] = ('#0D1838', (800, 450), f'''
{''.join(f'<path d="M{x} {y} Q {(x+800)/2} {(y+450)/2-60} 800 450" fill="none" stroke="{A}" stroke-width="4" stroke-dasharray="10 12" opacity=".55"/>' for x, y in pos)}
<defs><clipPath id="av"><circle r="76"/></clipPath></defs>
{''.join(f'<g transform="translate({x} {y})"><circle r="78" fill="{C}"/><g clip-path="url(#av)">{persona(0, -4, .95, [T, AM, "#3a6ea5", T, "#7a5ca8", AM][i], ["#5b3a26", "#2a2a2a", "#8a5a2b", "#2a2a2a", "#5b3a26", "#D9652A"][i])}</g><circle r="78" fill="none" stroke="{A if i%2 else T}" stroke-width="4"/></g>' for i, (x, y) in enumerate(pos))}
<g transform="translate(800 450)">
  <rect x="-200" y="-150" width="400" height="300" rx="30" fill="{L}"/>
  <rect x="-200" y="-150" width="400" height="70" rx="30" fill="{T}"/><rect x="-200" y="-110" width="400" height="30" fill="{T}"/>
  <text x="-160" y="-100" {FONT} font-size="36" font-weight="700" fill="{L}">CRM</text>
  {''.join(f'<circle cx="-150" cy="{-40+k*60}" r="20" fill="{[A,T,AM][k]}"/>' + bar(-115,-50+k*60,200-(k%2)*50,14,S) + bar(110,-50+k*60,50,14,[A,T,AM][k]) for k in range(3))}
</g>
''')

# 9 · Reloj: reloj de arena grande y horas ganadas en una línea de tiempo
ESCENAS['reloj'] = ('#0C1A3C', (520, 450), f'''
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
ESCENAS['movil'] = ('#0E1B3A', (1150, 400), f'''
<path d="M80 720 H1520" stroke="{T}" stroke-width="6" opacity=".5"/>
{''.join(f'<rect x="{120+i*180}" y="716" width="90" height="8" rx="4" fill="{L}" opacity=".35"/>' for i in range(8))}
<path d="M220 600 C 420 300, 760 520, 980 260" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="12 14" opacity=".6"/>
{''.join(f'<g transform="translate({x} {y})"><path d="M0 0 C-36 -40 -36 -90 0 -90 C36 -90 36 -40 0 0 Z" fill="{c}"/><circle cx="0" cy="-58" r="12" fill="{D}"/></g>' for x, y, c in [(220,600,T),(600,420,AM),(980,260,A)])}
<g transform="translate(470 610)">
  <path d="M-230 100 V-60 C-230 -90 -210 -110 -180 -110 H90 L190 -10 H230 V100 Z" fill="{L}"/>
  <path d="M100 -95 L180 -20 H100 Z" fill="#BFDDFF"/>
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
ESCENAS['engranajes'] = ('#0A1633', (800, 450), f'''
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
ESCENAS['tareas'] = ('#0D1838', (1100, 450), f'''
{''.join(f'<g transform="translate({180+i*430} 140)"><rect width="390" height="640" rx="28" fill="{C}" stroke="{T}" stroke-width="3"/><text x="30" y="62" {FONT} font-size="38" font-weight="700" fill="{c}">{t}</text><rect x="30" y="84" width="330" height="4" rx="2" fill="{c}" opacity=".5"/></g>' for i, (t, c) in enumerate([('Pendiente', S), ('En marcha', AM), ('Hecho', A)]))}
{''.join(f'<g transform="translate({210+col*430} {250+k*130})"><rect width="330" height="108" rx="18" fill="{L}"/>' + bar(24,26,200-(k%2)*60,14,S) + bar(24,56,130,12,M) + (check(290, 54, 22) if col == 2 else f'<circle cx="290" cy="54" r="20" fill="none" stroke="{[S, AM][col]}" stroke-width="6"/>') + '</g>' for col, n in [(0, 3), (1, 2), (2, 4)] for k in range(n))}
<g transform="translate(830 520) rotate(-5)" opacity=".95"><rect width="330" height="108" rx="18" fill="{A}"/>{bar(24,26,200,14,D)}{bar(24,56,130,12,D,.6)}</g>
<path d="M800 470 C 880 430, 960 430, 1020 470" fill="none" stroke="{A}" stroke-width="5" stroke-dasharray="10 10"/>
{chispa(1500, 110, 1.2)}
''')


# 13 · Obra: plano, casco y grúa
ESCENAS['obra'] = ('#0B1736', (900, 450), f'''
<g stroke="{T}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9">
  <path d="M1250 800 V170 M1250 190 H700 M1250 190 L1330 260 H1250"/><path d="M1240 190 L1170 260 M1170 190 L1100 260 M1100 190 L1030 260"/>
</g>
<path d="M820 190 V330" stroke="{L}" stroke-width="5"/><rect x="770" y="330" width="100" height="70" rx="8" fill="{AM}"/>
<g transform="translate(560 560) rotate(-4)">
  <rect x="-330" y="-220" width="660" height="440" rx="20" fill="#E8F0FF"/>
  <g stroke="#3a6ea5" stroke-width="5" fill="none"><rect x="-270" y="-160" width="540" height="320"/><path d="M-270 0 H40 V160 M40 -160 V-40 M150 -40 H270 M-120 -160 V0"/></g>
  {''.join(f'<line x1="{-330+k*44}" y1="-220" x2="{-330+k*44}" y2="220" stroke="#3a6ea5" stroke-opacity=".12"/>' for k in range(16))}
</g>
<g transform="translate(1000 700)"><path d="M-120 40 C-120 -60 -60 -100 0 -100 C60 -100 120 -60 120 40 Z" fill="{AM}"/><rect x="-150" y="30" width="300" height="34" rx="17" fill="#E8742A"/><rect x="-14" y="-104" width="28" height="80" rx="10" fill="#E8742A"/></g>
{check(1420, 640, 44)}{chispa(200, 160, 1.2)}
''')

# 14 · Cohete: empezar con IA
ESCENAS['cohete'] = ('#091430', (800, 420), f'''
{''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{L}" opacity=".5"/>' for x, y, r in [(200,150,4),(380,300,3),(1300,160,5),(1450,380,3),(1100,120,3),(260,620,4),(1380,700,4)])}
<path d="M800 860 C 760 760, 700 720, 640 700 M800 860 C 840 760, 900 720, 960 700" stroke="{A}" stroke-width="5" fill="none" opacity=".4"/>
<g transform="translate(800 400) rotate(20)">
  <path d="M0 -300 C90 -220 120 -100 110 60 H-110 C-120 -100 -90 -220 0 -300 Z" fill="{L}"/>
  <circle cx="0" cy="-120" r="50" fill="{T}" stroke="{C}" stroke-width="12"/>
  <path d="M-110 -10 L-200 110 L-110 90 Z M110 -10 L200 110 L110 90 Z" fill="{T}"/>
  <path d="M-70 60 H70 L50 120 H-50 Z" fill="{S}"/>
  <path d="M-40 120 C-50 200 -10 260 0 320 C10 260 50 200 40 120 Z" fill="{AM}"/><path d="M-20 120 C-24 170 -6 210 0 250 C6 210 24 170 20 120 Z" fill="#ffe08a"/>
</g>
<g transform="translate(300 420)"><rect x="-130" y="-70" width="260" height="140" rx="24" fill="{C}" stroke="{A}" stroke-width="4"/><text x="0" y="16" text-anchor="middle" {FONT} font-size="50" font-weight="700" fill="{A}">Paso 1</text></g>
{chispa(1250, 300, 1.4)}
''')

# 15 · Web: navegador con página y cursor
ESCENAS['web'] = ('#0E1B3A', (800, 450), f'''
<g transform="translate(760 460)">
  <rect x="-520" y="-320" width="1040" height="640" rx="28" fill="{L}"/>
  <rect x="-520" y="-320" width="1040" height="70" rx="28" fill="#D3DDF0"/><rect x="-520" y="-270" width="1040" height="20" fill="#D3DDF0"/>
  {''.join(f'<circle cx="{-480+k*34}" cy="-285" r="10" fill="{c}"/>' for k, c in enumerate(['#e06c5a', AM, A]))}
  <rect x="-340" y="-302" width="520" height="34" rx="17" fill="{L}"/>{bar(-310,-291,220,12,S)}
  <rect x="-470" y="-210" width="560" height="260" rx="20" fill="{T}"/>
  <text x="-430" y="-120" {FONT} font-size="56" font-weight="700" fill="{L}">Tu empresa</text>{bar(-430,-80,360,16,L,.7)}
  <rect x="-430" y="-30" width="200" height="56" rx="28" fill="{A}"/>
  <rect x="130" y="-210" width="340" height="260" rx="20" fill="#D3DDF0"/><path d="M160 30 L260 -80 L330 -10 L380 -60 L450 30 Z" fill="{T}" opacity=".7"/><circle cx="400" cy="-140" r="28" fill="{AM}"/>
  {''.join(f'<rect x="{-470+k*320}" y="90" width="290" height="170" rx="18" fill="#E3EAF7"/><circle cx="{-420+k*320}" cy="140" r="26" fill="{[A, T, AM][k]}"/>{bar(-470+k*320+30,190,200,12,S)}{bar(-470+k*320+30,216,140,12,S,.6)}' for k in range(3))}
</g>
<path transform="translate(1180 620)" d="M0 0 L0 110 L30 80 L55 130 L75 120 L52 72 L95 70 Z" fill="{D}" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>
{chispa(1450, 160, 1.2)}
''')

# 16 · Almacén: estanterías con cajas y escáner de stock
ESCENAS['almacen'] = ('#0D1838', (700, 450), f'''
{''.join(f'<rect x="{x}" y="160" width="20" height="620" fill="{T}"/>' for x in (140, 640, 1140))}
{''.join(f'<rect x="140" y="{200+k*190}" width="1020" height="16" fill="{T}"/>' for k in range(4))}
{''.join(f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="8" fill="{c}"/><path d="M{w/2-20} 0 V{h*.35} H{w/2+20} V0" fill="#B0541F" opacity=".5"/></g>' for x, y, w, h, c in [(180,100,150,100,AM),(350,120,120,80,'#E8742A'),(480,90,140,110,AM),(680,110,170,90,'#E8742A'),(880,80,120,120,AM),(1020,120,110,80,'#E8742A'),(190,290,130,100,'#E8742A'),(340,270,170,120,AM),(700,300,140,90,AM),(860,280,150,110,'#E8742A'),(200,480,180,100,AM),(420,470,140,110,'#E8742A'),(720,470,190,110,AM),(950,490,150,90,AM)])}
<g transform="translate(1340 480) rotate(-12)">
  <rect x="-90" y="-170" width="180" height="300" rx="30" fill="{D}" stroke="{L}" stroke-width="10"/>
  <rect x="-62" y="-130" width="124" height="90" rx="10" fill="{T}"/>{''.join(f'<rect x="{-46+k*14}" y="-118" width="{6 if k%2 else 9}" height="66" fill="{L}"/>' for k in range(7))}
  <text x="0" y="30" text-anchor="middle" {FONT} font-size="44" font-weight="700" fill="{A}">x 24</text>{bar(-60,60,120,12,S)}
</g>
<path d="M1260 400 L1000 300" stroke="{A}" stroke-width="6" stroke-dasharray="4 10" opacity=".8"/>
{chispa(1460, 170, 1.2)}
''')

# 17 · Reunión: videollamada con varias personas
ESCENAS['reunion'] = ('#0A1633', (800, 430), f'''
<rect x="200" y="110" width="1200" height="620" rx="34" fill="{C}" stroke="{T}" stroke-width="4"/>
{''.join(f'<g transform="translate({240+(k%3)*380} {150+(k//3)*280})"><rect width="350" height="250" rx="20" fill="{bg}"/><g transform="translate(175 120)">{persona(0, 0, 1.05, cam, pelo)}</g>{bar(20,212,120,14,L,.8)}</g>' for k, (bg, cam, pelo) in enumerate([('#152442',T,'#5b3a26'),('#1A1F38',AM,'#2a2a2a'),('#18213A','#7a5ca8','#8a5a2b'),('#1A1F38','#3a6ea5','#D9652A'),('#152442',T,'#2a2a2a'),('#18213A',AM,'#5b3a26')]))}
<rect x="230" y="140" width="370" height="270" rx="24" fill="none" stroke="{A}" stroke-width="6"/>
<g transform="translate(800 790)">
  <rect x="-260" y="-46" width="520" height="92" rx="46" fill="#0F1A33" stroke="{T}" stroke-width="3"/>
  {''.join(f'<circle cx="{-180+k*120}" cy="0" r="30" fill="{c}"/>' for k, c in enumerate([L, L, A, '#e06c5a']))}
</g>
''')

# 18 · Documentos: carpetas y lupa que encuentra el papel
ESCENAS['documentos'] = ('#0B1736', (650, 470), f'''
{''.join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M-170 -120 H-60 L-30 -90 H170 V130 H-170 Z" fill="{c}"/><rect x="-150" y="-80" width="300" height="190" rx="10" fill="{L}"/>{bar(-120,-50,200,12,S)}{bar(-120,-20,240,12,S)}{bar(-120,10,160,12,S)}<path d="M-170 -40 H170 V130 H-170 Z" fill="{c}" opacity=".92"/></g>' for x, y, r, c in [(380,330,-8,'#3a6ea5'),(620,560,4,T),(380,690,-3,AM),(860,320,6,'#7a5ca8')])}
<g transform="translate(1180 470)">
  <rect x="-150" y="-200" width="300" height="400" rx="16" fill="{L}"/>
  {''.join(bar(-110,-150+k*48,220-(k%3)*50,14,S) for k in range(7))}
  <rect x="-120" y="-10" width="240" height="40" rx="8" fill="{A}" opacity=".45"/>
</g>
<g transform="translate(1110 440)"><circle r="120" fill="{A}" opacity=".12" stroke="{A}" stroke-width="18"/><path d="M85 85 L190 190" stroke="{A}" stroke-width="34" stroke-linecap="round"/></g>
{chispa(1450, 140, 1.2)}
''')

# 19 · Nóminas y equipo: fichas de empleados
ESCENAS['nominas'] = ('#0E1B3A', (800, 450), f'''
{''.join(f'<g transform="translate({270+k*350} {420+(k%2)*60})"><rect x="-150" y="-230" width="300" height="420" rx="26" fill="{L}"/><rect x="-40" y="-250" width="80" height="34" rx="12" fill="{S}"/><circle cx="0" cy="-110" r="74" fill="{bg}"/><g transform="translate(0 -110)" clip-path="url(#nm{k})">{persona(0, 0, .9, cam, pelo)}</g>{bar(-90,-10,180,16,D,.8)}{bar(-70,24,140,12,S)}<rect x="-110" y="80" width="220" height="70" rx="16" fill="{T}"/><text x="0" y="128" text-anchor="middle" {FONT} font-size="38" font-weight="700" fill="{L}">€ ✓</text></g>' for k, (bg, cam, pelo) in enumerate([('#D6E6FF',T,'#5b3a26'),('#f3e3c2',AM,'#2a2a2a'),('#d6dcef','#3a6ea5','#8a5a2b'),('#e3d8ef','#7a5ca8','#D9652A')]))}
<defs>{''.join(f'<clipPath id="nm{k}"><circle r="74"/></clipPath>' for k in range(4))}</defs>
{chispa(1480, 140, 1.2)}{chispa(120, 160, .9)}
''')

# 20 · Voz: micrófono, ondas y texto que sale
ESCENAS['voz'] = ('#091430', (520, 450), f'''
<g transform="translate(470 450)">
  <rect x="-80" y="-230" width="160" height="300" rx="80" fill="{L}"/>
  {''.join(f'<rect x="-50" y="{-170+k*36}" width="100" height="8" rx="4" fill="{S}" opacity=".6"/>' for k in range(6))}
  <path d="M-130 -10 C-130 110 130 110 130 -10" fill="none" stroke="{T}" stroke-width="18" stroke-linecap="round"/>
  <path d="M0 100 V200 M-70 200 H70" stroke="{T}" stroke-width="18" stroke-linecap="round"/>
</g>
{''.join(f'<rect x="{650+k*34}" y="{450-h/2}" width="18" height="{h}" rx="9" fill="{A}" opacity="{.5+(k%3)*.2}"/>' for k, h in enumerate([60,120,200,90,250,160,70,180,110,50]))}
<path d="M1000 450 H1060" stroke="{A}" stroke-width="6" stroke-linecap="round"/><path d="M1045 432 L1066 450 L1045 468" fill="none" stroke="{A}" stroke-width="6" stroke-linecap="round"/>
<g transform="translate(1270 450)"><rect x="-180" y="-220" width="360" height="440" rx="22" fill="{L}"/>{''.join(bar(-140,-170+k*52,280-(k%3)*70,14,S) for k in range(8))}{check(150, -200, 34)}</g>
''')

# 21 · Tienda: escaparate y carrito de venta online
ESCENAS['tienda'] = ('#0D1838', (600, 450), f'''
<g transform="translate(560 500)">
  <rect x="-360" y="-200" width="720" height="440" rx="10" fill="{L}"/>
  {''.join(f'<path d="M{-380+k*95} -200 h95 v60 a47.5 47.5 0 0 1 -95 0 Z" fill="{T if k%2 else A}"/>' for k in range(8))}
  <rect x="-300" y="-50" width="300" height="260" rx="8" fill="#D3DDF0"/>{''.join(f'<rect x="{-280+k*96}" y="{60-(k%2)*30}" width="70" height="{110+(k%2)*30}" rx="8" fill="{[AM, T, "#7a5ca8"][k]}"/>' for k in range(3))}
  <rect x="60" y="-50" width="240" height="290" rx="8" fill="{T}"/><circle cx="90" cy="100" r="10" fill="{L}"/>
</g>
<g transform="translate(1240 470)">
  <circle r="200" fill="{C}" stroke="{A}" stroke-width="4"/>
  <path d="M-130 -80 H-90 L-50 70 H90 L120 -40 H-75" fill="none" stroke="{L}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="-30" cy="115" r="18" fill="{L}"/><circle cx="70" cy="115" r="18" fill="{L}"/>
  <circle cx="120" cy="-120" r="44" fill="{A}"/><text x="120" y="-104" text-anchor="middle" {FONT} font-size="44" font-weight="700" fill="{D}">3</text>
</g>
{chispa(1460, 150, 1.2)}
''')

# 22 · Nube: datos sincronizados entre dispositivos
ESCENAS['nube'] = ('#0A1633', (800, 320), f'''
<g transform="translate(800 300)">
  <path d="M-260 120 C-360 120 -370 -10 -270 -30 C-270 -150 -110 -190 -50 -100 C0 -200 190 -180 200 -40 C320 -40 330 120 220 120 Z" fill="{L}"/>
  <path d="M-40 60 V-50 M-80 -10 L-40 -50 L0 -10" stroke="{T}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60 -40 V70 M20 30 L60 70 L100 30" stroke="{A}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g>
{''.join(f'<path d="M800 430 C {800+(x-800)*.3} 520, {x} 520, {x} {y-90}" fill="none" stroke="{A}" stroke-width="4" stroke-dasharray="10 10" opacity=".7"/>' for x, y in [(330,720),(800,760),(1270,720)])}
<g transform="translate(330 720)"><rect x="-170" y="-110" width="340" height="210" rx="16" fill="{D}" stroke="{L}" stroke-width="8"/><rect x="-200" y="100" width="400" height="22" rx="11" fill="{L}"/>{bar(-130,-70,200,14,T)}{bar(-130,-40,160,12,S)}</g>
<g transform="translate(800 760)"><rect x="-70" y="-130" width="140" height="240" rx="24" fill="{D}" stroke="{L}" stroke-width="8"/>{bar(-44,-90,88,12,T)}{bar(-44,-64,60,10,S)}</g>
<g transform="translate(1270 720)"><rect x="-120" y="-150" width="240" height="250" rx="20" fill="{D}" stroke="{L}" stroke-width="8"/>{bar(-84,-110,140,14,T)}{bar(-84,-80,110,12,S)}</g>
{chispa(1460, 160, 1.2)}{chispa(150, 200, 1)}
''')

# 23 · Firma: contrato firmado con bolígrafo
ESCENAS['firma'] = ('#0B1736', (760, 450), f'''
<g transform="translate(720 460) rotate(-3)">
  <rect x="-300" y="-360" width="600" height="720" rx="22" fill="{L}"/>
  <text x="-240" y="-270" {FONT} font-size="50" font-weight="700" fill="{T}">CONTRATO</text>
  {''.join(bar(-240,-210+k*44,480-(k%4)*90,12,S) for k in range(9))}
  <path d="M-240 230 C-200 160 -170 280 -120 210 S -40 170 0 230 S 80 250 120 200" fill="none" stroke="#3a6ea5" stroke-width="8" stroke-linecap="round"/>
  <rect x="-240" y="260" width="300" height="5" fill="{S}"/>
  <circle cx="190" cy="250" r="70" fill="none" stroke="{A}" stroke-width="10"/>{check(190, 250, 40)}
</g>
<g transform="translate(1090 560) rotate(40)">
  <rect x="-24" y="-260" width="48" height="300" rx="20" fill="{D}" stroke="{L}" stroke-width="6"/>
  <path d="M-24 40 L0 110 L24 40 Z" fill="{AM}"/><rect x="-24" y="-180" width="48" height="24" fill="{A}"/>
</g>
{chispa(1400, 220, 1.4)}{chispa(260, 700, 1)}
''')

# 24 · Mapa: ruta optimizada entre puntos
ESCENAS['mapa'] = ('#0E1B3A', (800, 450), f'''
<g transform="translate(800 470)">
  <path d="M-560 -300 L-190 -340 L190 -300 L560 -340 V300 L190 340 L-190 300 L-560 340 Z" fill="#E2E9F6"/>
  <path d="M-190 -340 V300 M190 -300 V340" stroke="#C4D0E6" stroke-width="4"/>
  <path d="M-560 60 C-300 0 -200 160 40 80 S 400 -60 560 0" stroke="#9fc4e6" stroke-width="40" fill="none" opacity=".8"/>
  {''.join(f'<path d="{d}" stroke="{L}" stroke-width="16" fill="none"/>' for d in ['M-560 -120 H560', 'M-300 -340 L-260 340', 'M300 -320 L240 340'])}
  <path d="M-420 220 C-300 120 -260 -80 -60 -120 S 200 40 380 -200" stroke="{T}" stroke-width="12" fill="none" stroke-dasharray="22 14" stroke-linecap="round"/>
</g>
{''.join(f'<g transform="translate({x} {y})"><path d="M0 0 C-44 -50 -44 -110 0 -110 C44 -110 44 -50 0 0 Z" fill="{c}"/><circle cx="0" cy="-70" r="16" fill="{L}"/></g>' for x, y, c in [(380,690,AM),(740,350,T),(1180,270,A)])}
{check(1260, 210, 30)}
''')

# 25 · Bombilla: idea y estrategia
ESCENAS['bombilla'] = ('#091430', (800, 400), f'''
{''.join(f'<path d="M800 380 L{800+int(330*__import__("math").cos(a))} {380+int(330*__import__("math").sin(a))}" stroke="{A}" stroke-width="8" stroke-linecap="round" opacity=".35"/>' for a in [i*0.5236+3.14159 for i in range(7)])}
<g transform="translate(800 400)">
  <circle cx="0" cy="-40" r="200" fill="{AM}" opacity=".18"/>
  <path d="M-150 -40 C-150 -140 -80 -220 0 -220 C80 -220 150 -140 150 -40 C150 40 90 80 80 150 H-80 C-90 80 -150 40 -150 -40 Z" fill="#ffe08a"/>
  <path d="M-40 150 V40 L0 0 L40 40 V150" fill="none" stroke="#E8742A" stroke-width="10"/>
  {''.join(f'<rect x="-84" y="{160+k*36}" width="168" height="26" rx="13" fill="{S if k%2 else L}"/>' for k in range(3))}
  <path d="M-40 270 H40 L20 300 H-20 Z" fill="{S}"/>
</g>
{''.join(f'<g transform="translate({x} {y})"><rect x="-120" y="-50" width="240" height="100" rx="22" fill="{C}" stroke="{c}" stroke-width="4"/>{bar(-90,-16,170,14,L)}{bar(-90,12,110,12,S)}</g>' for x, y, c in [(270,280,T),(260,620,A),(1330,280,A),(1340,620,T)])}
''')

# 26 · Robot: asistente de IA amable
ESCENAS['robot'] = ('#0D1838', (800, 460), f'''
<g transform="translate(800 470)">
  <path d="M0 -330 V-260" stroke="{L}" stroke-width="12"/><circle cx="0" cy="-340" r="24" fill="{A}"/>
  <rect x="-210" y="-260" width="420" height="300" rx="80" fill="{L}"/>
  <rect x="-170" y="-220" width="340" height="200" rx="60" fill="{D}"/>
  <circle cx="-70" cy="-130" r="30" fill="{A}"/><circle cx="70" cy="-130" r="30" fill="{A}"/>
  <path d="M-50 -70 C-20 -45 20 -45 50 -70" stroke="{A}" stroke-width="12" fill="none" stroke-linecap="round"/>
  <rect x="-240" y="-170" width="40" height="110" rx="20" fill="{T}"/><rect x="200" y="-170" width="40" height="110" rx="20" fill="{T}"/>
  <rect x="-170" y="60" width="340" height="250" rx="50" fill="{T}"/>
  <circle cx="0" cy="170" r="50" fill="{C}"/><text y="186" text-anchor="middle" {FONT} font-size="44" font-weight="700" fill="{A}">IA</text>
  <path d="M-170 110 C-260 140 -290 60 -300 -20" stroke="{T}" stroke-width="40" fill="none" stroke-linecap="round"/>
  <circle cx="-300" cy="-40" r="34" fill="{L}"/>
</g>
<g transform="translate(1270 280)"><rect x="-180" y="-80" width="360" height="160" rx="36" fill="{C}" stroke="{A}" stroke-width="4"/><path d="M-120 78 l-30 50 l70 -50 z" fill="{C}" stroke="{A}" stroke-width="4"/>{bar(-130,-36,260,16,L)}{bar(-130,0,200,14,S)}{bar(-130,32,140,14,S)}</g>
{chispa(300, 220, 1.3)}{chispa(1450, 650, 1)}
''')

# 27 · Embudo: los leads entran y salen clientes
ESCENAS['embudo'] = ('#0E1B3A', (800, 450), f'''
{''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="{c}"/>' for x, y, c in [(420,110,L),(560,80,AM),(700,120,L),(840,70,T),(980,110,L),(1120,80,AM),(1240,120,L),(620,170,T),(1060,160,L),(900,180,AM)])}
<g transform="translate(830 470)">
  <path d="M-440 -250 H440 L120 80 V280 L-120 330 V80 Z" fill="{T}" opacity=".9"/>
  <path d="M-440 -250 H440 L360 -170 H-360 Z" fill="{A}" opacity=".5"/>
  <path d="M-300 -110 H300 L230 -40 H-230 Z" fill="{L}" opacity=".2"/>
  <text y="10" text-anchor="middle" {FONT} font-size="52" font-weight="700" fill="{L}">IA</text>
</g>
<g transform="translate(830 850)">{''.join(check(-90+k*90, 0, 30) for k in range(3))}</g>
<g transform="translate(1340 520)"><rect x="-150" y="-80" width="300" height="160" rx="24" fill="{C}" stroke="{A}" stroke-width="4"/><text x="-110" y="20" {FONT} font-size="64" font-weight="700" fill="{A}">+3</text>{bar(10,-10,100,14,L)}{bar(10,20,70,12,S)}</g>
{chispa(250, 400, 1.2)}
''')

# 28 · Lupa: análisis de datos
ESCENAS['lupa'] = ('#0A1633', (700, 450), f'''
<g transform="translate(640 460)">
  <rect x="-460" y="-300" width="920" height="600" rx="26" fill="{L}"/>
  {''.join(f'<rect x="-420" y="{-260+r*74}" width="840" height="56" rx="10" fill="{"#E3EAF7" if r%2 else "#EEF2FA"}"/>' + ''.join(bar(-400+c*210,-240+r*74,150-(r+c)%3*30,14,S) for c in range(4)) for r in range(8))}
  <rect x="-420" y="-38" width="840" height="56" rx="10" fill="{A}" opacity=".45"/>
</g>
<g transform="translate(980 400)"><circle r="170" fill="{L}" opacity=".18" stroke="{T}" stroke-width="26"/><path d="M120 120 L260 260" stroke="{T}" stroke-width="46" stroke-linecap="round"/>
<path d="M-90 40 L-30 -20 L20 20 L90 -60" fill="none" stroke="{A}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>
{chispa(1460, 150, 1.2)}
''')

# 29 · Teléfono: llamadas atendidas
ESCENAS['telefono'] = ('#0B1736', (620, 450), f'''
<g transform="translate(600 470)">
  <circle r="250" fill="{T}"/>
  <path d="M-90 -140 C-120 -140 -150 -110 -140 -70 C-110 60 -40 130 80 150 C120 160 150 130 150 100 L150 60 C150 40 130 30 110 30 L60 40 C40 45 30 60 20 70 C-20 50 -50 20 -70 -20 C-60 -30 -45 -40 -40 -60 L-30 -110 C-30 -130 -40 -140 -60 -140 Z" fill="{L}"/>
  {''.join(f'<path d="M60 -{r} A{r} {r} 0 0 1 {r} -60" fill="none" stroke="{A}" stroke-width="16" stroke-linecap="round" transform="translate(40 -40)"/>' for r in (90, 150))}
</g>
<g transform="translate(1200 450)">
  {''.join(f'<g transform="translate(0 {(k-1)*170})"><rect x="-230" y="-66" width="460" height="132" rx="26" fill="{C}" stroke="{c}" stroke-width="4"/><circle cx="-160" cy="0" r="36" fill="{c}"/>{bar(-100,-26,220,16,L)}{bar(-100,10,150,12,S)}{(check(180, 0, 28) if k < 2 else f'<circle cx="180" cy="0" r="28" fill="none" stroke="{AM}" stroke-width="8"/>')}</g>' for k, c in enumerate([A, T, AM]))}
</g>
''')

# 30 · Redes: publicaciones y reacciones
ESCENAS['redes'] = ('#0E1B3A', (800, 450), f'''
{''.join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-170" y="-230" width="340" height="460" rx="26" fill="{L}"/><circle cx="-120" cy="-180" r="24" fill="{c}"/>{bar(-84,-190,140,14,S)}<rect x="-140" y="-130" width="280" height="230" rx="14" fill="{c}" opacity=".85"/><path d="M-140 60 L-60 -20 L0 30 L60 -40 L140 40 V100 H-140 Z" fill="{L}" opacity=".35"/>{bar(-140,130,240,14,S)}{bar(-140,160,170,12,S,.6)}</g>' for x, y, r, c in [(420,470,-8,T),(800,440,0,'#7a5ca8'),(1180,470,8,AM)])}
<g transform="translate(1060 200)"><circle r="56" fill="#e06c5a"/><path d="M0 26 C-40 -4 -36 -34 -16 -34 C-6 -34 0 -26 0 -20 C0 -26 6 -34 16 -34 C36 -34 40 -4 0 26 Z" fill="{L}"/></g>
<g transform="translate(560 190)"><rect x="-80" y="-44" width="160" height="88" rx="44" fill="{A}"/><text y="16" text-anchor="middle" {FONT} font-size="44" font-weight="700" fill="{D}">+48</text></g>
{chispa(1460, 170, 1.2)}{chispa(160, 720, 1)}
''')

def estrellas(seed):
    import random
    r = random.Random(seed * 7 + 3)
    out = ''
    for _ in range(26):
        x, y = r.randint(20, 1580), r.randint(20, 880)
        if r.random() < .25:
            out += chispa(x, y, r.uniform(.35, .7), r.choice([L, A, '#7CC3FF']))
        else:
            out += f'<circle cx="{x}" cy="{y}" r="{r.uniform(1.2, 3.2):.1f}" fill="{r.choice([L, '#7CC3FF'])}" opacity="{r.uniform(.35, .9):.2f}"/>'
    return out


ORDEN = ['presupuesto', 'factura', 'calendario', 'correo', 'chat', 'grafica', 'seguridad', 'clientes', 'reloj', 'movil', 'engranajes', 'tareas', 'obra', 'cohete', 'web', 'almacen', 'reunion', 'documentos', 'nominas', 'voz', 'tienda', 'nube', 'firma', 'mapa', 'bombilla', 'robot', 'embudo', 'lupa', 'telefono', 'redes']
for i, nombre in enumerate(ORDEN):
    fondo, (gx, gy), cuerpo = ESCENAS[nombre]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{fondo}"/><stop offset="1" stop-color="#05070D"/></linearGradient>
<radialGradient id="r" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2E9BFF" stop-opacity=".2"/><stop offset="1" stop-color="#2E9BFF" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#g)"/>
<g opacity=".06" stroke="#2E9BFF">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="900"/>' for x in range(0, 1601, 80))}{''.join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}"/>' for y in range(0, 901, 80))}</g>
<circle cx="{gx}" cy="{gy}" r="460" fill="url(#r)"/>
{estrellas(i)}
{cuerpo}
</svg>'''
    html = f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700&display=block" rel="stylesheet"><style>html,body{{margin:0;background:#05070D;overflow:hidden}}svg{{display:block}}</style></head><body>{svg}</body></html>'
    open(os.path.join(out, 'html', f'portada-{i+1:02d}-{nombre}.html'), 'w', encoding='utf-8').write(html)
print(len(ORDEN), 'portadas')
