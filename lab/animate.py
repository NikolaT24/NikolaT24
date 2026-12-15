"""Generate two self-contained SVGs. Run `python3 lab/animate.py assets` from the root."""

import csv
from math import cos, pi
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
# Same example as NikolaT24/Interactive-Bezier-Curve-Visualizer @ 5b36223.
CONTROL = ((80, 380), (200, 60), (570, 60), (720, 380))


def panel(title, description, height, ink, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}"
 viewBox="0 0 960 {height}" role="img" aria-labelledby="title description">
<title id="title">{title}</title>
<desc id="description">{description}</desc>
<style>
text {{ font-family: Arial, "Liberation Sans", sans-serif; fill:{ink} }}
.num, .num text {{ font-family: "DejaVu Sans Mono", monospace; font-weight: bold }}
.motion {{ display: none }}
@media (prefers-reduced-motion: no-preference) {{
  .motion {{ display: inline }}
  .still {{ display: none }}
}}
</style>
{content}
</svg>
'''


def retail(rows):
    """Signed differences in hits at each measured list size, without interpolating data."""
    xs = [130 + 83 * i for i in range(len(rows))]
    diffs = [boost - freq for n, freq, boost in rows]
    top, bottom, zero = 69, 272, 152
    unit = min((zero - top - 27) / max(1, max(diffs)),
               (bottom - zero - 28) / max(1, -min(diffs)))
    unit = min(5, unit)
    mint, coral = '#007364', '#BB4323'
    desc = 'Extra repeat buyers found by boosting compared with invoice frequency. '
    desc += ', '.join(f'{n} customers: {d:+}' for (n, _, _), d in zip(rows, diffs))
    art = ['''<rect x="1" y="1" width="958" height="380" rx="18" fill="#FAF8F3"
 stroke="#DAD8D0" stroke-width="2"/>
<text x="30" y="44" font-size="29" font-weight="bold">Who finds more repeat buyers?</text>
<g font-size="21" font-weight="bold">
 <path d="M624 36h16M632 28v16" stroke="#007364" stroke-width="4"/>
 <text x="650" y="43">Boosting</text>
 <path d="M782 36h16" stroke="#BB4323" stroke-width="4"/>
 <text x="808" y="43">Frequency</text>
</g>
<path d="M30 63H930 M30 273H930" stroke="#DAD8D0"/>
<text x="30" y="160" font-size="21" class="num">0</text>
<text x="24" y="302" font-size="18" font-weight="bold">List size</text>''']
    # Start at the 20% budget. Stop only at measured budgets, then turn around.
    order = [*range(3, 10), *range(8, 0, -1), 0, 1, 2]
    duration = f'{1.6 * len(order):.1f}s'
    path = ';'.join(f'{xs[i]} 0' for i in order)
    art.append(f'''<rect class="still" x="{xs[3]-35}" y="68" width="70" height="247" rx="12" fill="#E8E4DA"/>
<g class="motion">
 <rect x="-35" y="68" width="70" height="247" rx="12" fill="#E8E4DA" transform="translate({xs[3]} 0)">
  <animateTransform attributeName="transform" type="translate" dur="{duration}"
   calcMode="discrete" repeatCount="indefinite" values="{path}"/>
 </rect>
</g>
<path d="M62 {zero}H930" stroke="#777875" stroke-width="1.5"/>''')
    for x, (n, _, _), delta in zip(xs, rows, diffs):
        color = mint if delta > 0 else coral if delta < 0 else '#55515D'
        y = zero - unit * delta
        label_y = y - 11 if delta > 0 else y + 25
        line = f'M{x} {zero}V{y:.2f}'
        art.append(f'''<g text-anchor="middle" class="sample">
 <path d="{line}" stroke="{color}" stroke-width="30"/>
 <text x="{x}" y="{label_y:.2f}" class="num" style="fill:{color}" font-size="23">{delta:+}</text>
 <text x="{x}" y="303" class="num" font-size="20">{n:,}</text>
</g>''')
    art.append('''<path d="M1 323H959V363Q959 381 941 381H19Q1 381 1 363Z" fill="#202539"/>
<g font-size="22" style="fill:white">
 <text x="30" y="360" style="fill:#FFF">Customers</text>
 <text x="336" y="360" style="fill:#90E9D1">Boosting</text>
 <text x="643" y="360" style="fill:#FFB8A0">Frequency</text>
</g>''')
    def counts(n, freq, boost):
        return f'''<g class="num" font-size="25">
 <text x="170" y="361" style="fill:white">{n:,}</text>
 <text x="466" y="361" style="fill:#90E9D1">{boost}</text>
 <text x="794" y="361" style="fill:#FFB8A0">{freq}</text>
</g>'''

    art.append(f'<g class="still">{counts(*rows[3])}</g><g class="motion">')
    for i, row in enumerate(rows):
        show = ';'.join('1' if i == sample else '0' for sample in order)
        art.append(f'''<g opacity="{int(i == 3)}">
 <animate attributeName="opacity" calcMode="discrete"
  dur="{duration}" values="{show}" repeatCount="indefinite"/>
 {counts(*row)}
</g>''')
    art.append('</g>')
    return panel('Repeat purchases at ten list sizes', desc, 382, '#1F2436', '\n'.join(art))


def levels(t):
    """Each step reduces n points to n-1 by taking the same fraction of each edge."""
    row = CONTROL
    yield row
    while len(row) > 1:
        row = tuple((x + t * (u - x), y + t * (v - y))
                    for (x, y), (u, v) in zip(row, row[1:]))
        yield row


def position(p):
    x, y = p
    return f'{360 + (x-80)*0.84:.2f},{36 + (y-60)*0.84:.2f}'


def animate(attribute, values):
    return (f'<animate attributeName="{attribute}" dur="10s" '
            f'repeatCount="indefinite" values="{";".join(values)}"/>')


def construction(frames):
    """A fixed halfway drawing is the fallback for clients without animation."""
    still = tuple(levels(0.5))
    art = []
    for i, color in enumerate(('#A5ADC8', '#8FBDFF', '#67E8CB', '#FFCC65')):
        if i < 3:
            coords = ' '.join(map(position, still[i]))
            trail = ''
            if i and frames:
                trail = animate('points', [' '.join(map(position, f[i])) for f in frames])
            attrs = 'stroke-dasharray="6 7" opacity=".8"' if not i else ''
            art.append(f'<polyline points="{coords}" fill="none" stroke="{color}" '
                       f'stroke-width="2.4" {attrs}>{trail}</polyline>')
        for j, point in enumerate(still[i]):
            x, y = position(point).split(',')
            motion = ''
            if i and frames:
                ps = [position(f[i][j]).split(',') for f in frames]
                motion = animate('cx', [p[0] for p in ps]) + animate('cy', [p[1] for p in ps])
            size = (6, 6, 8, 11)[i]
            art.append(f'<circle cx="{x}" cy="{y}" r="{size}" fill="{color}" '
                       f'stroke="#12182D" stroke-width="3">{motion}</circle>')
    return '\n'.join(art)


def bezier():
    # Ease the turn at both ends. Coordinates are sampled in parameter space,
    # so the lines, points and curve use one shared clock, including on reversal.
    frames = [tuple(levels((1 - cos(pi * k / 60)) / 2)) for k in range(121)]
    p, a, b, q = map(position, CONTROL)
    art = f'''<defs>
 <pattern id="grid" width="19" height="19" patternUnits="userSpaceOnUse">
  <circle cx="3" cy="3" r="1.05" fill="#454C68"/>
 </pattern>
 <linearGradient id="curve">
  <stop stop-color="#6572DA"/><stop offset=".5" stop-color="#F5E7BA"/><stop offset="1" stop-color="#6572DA"/>
 </linearGradient>
</defs>
<rect width="960" height="344" rx="18" fill="#12182D"/>
<rect x="315" y="12" width="633" height="320" rx="13" fill="url(#grid)"/>
<text x="30" y="55" font-size="32" font-weight="bold">Bézier curves</text>
<text x="31" y="89" font-size="22" style="fill:#BBC4DE">de Casteljau’s algorithm</text>
<path d="M31 116H275" stroke="#464D69"/>
<g font-size="22">
 <circle cx="40" cy="152" r="6" fill="#A5ADC8"/><text x="64" y="160">4 control points</text>
 <circle cx="40" cy="196" r="6" fill="#8FBDFF"/><text x="64" y="204">3 points on edges</text>
 <circle cx="40" cy="240" r="8" fill="#67E8CB"/><text x="64" y="248">2 on the next pair</text>
 <circle cx="40" cy="284" r="10" fill="#FFCC65"/><text x="64" y="292">1 point on the curve</text>
</g>
<path d="M{p} C{a} {b} {q}" stroke="url(#curve)" stroke-width="5" fill="none"/>
<g class="still">{construction([])}</g>
<g class="motion">{construction(frames)}</g>'''
    return panel('Constructing a cubic Bézier curve',
                 'Interpolate each pair of neighbors at the same fraction. Four controls '
                 'become three points, then two, then one. Halfway, the point is (388.75, 140).',
                 344, '#F4F4FF', art)


def charts():
    with (HERE / 'retail.csv').open(encoding='utf-8', newline='') as source:
        rows = [tuple(map(int, row)) for row in list(csv.reader(source))[1:]]
    if len(rows) != 10 or any(not (0 <= f <= n and 0 <= b <= n) for n, f, b in rows):
        raise ValueError('Expected ten valid list sizes and repeat-buyer counts')
    return {'repeat-buyers.svg': retail(rows), 'bezier.svg': bezier()}


def render(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name, svg in charts().items():
        ET.fromstring(svg)
        (folder / name).write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    render(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'assets')
