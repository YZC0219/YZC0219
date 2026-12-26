"""Original animated conversation and typing SVGs, with light/dark themes."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]


def conversation(dark):
    bg = '#0b1523' if dark else '#f6f8fc'
    border = '#2b4358' if dark else '#d8e3ed'
    ink = '#edf4ff' if dark else '#182d42'
    muted = '#9bb0c8' if dark else '#61758b'
    bubble = '#152b3b' if dark else '#e8f0f6'
    accent = '#6be4c1' if dark else '#087e72'
    outgoing = '#293956' if dark else '#e6edff'
    rows = [
        (32, 84, 290, '嗨，我是 YZC0219 👋', .2, False),
        (32, 146, 440, '我读的是数据科学与大数据技术。', 1.55, False),
        (654, 208, 214, '最近在做什么？', 2.9, True),
        (32, 270, 561, '能迹 EnergyTrace——工业能源智能决策平台', 4.2, False),
        (32, 332, 609, '有个车间的能耗涨了近三成，我想弄清楚为什么。', 5.7, False),
    ]
    styles = []
    groups = []
    # Leave the full conversation visible even before the first animation frame.
    for i, (x, y, width, value, onset, right) in enumerate(rows):
        color = outgoing if right else bubble
        tail = f'M{x+width-14} {y+39}l14 13v-18' if right else f'M{x+14} {y+39}l-14 13v-18'
        styles.append(f'.m{i}{{animation:highlight 16s {onset}s ease-in-out infinite}}')
        groups.append(f'<g class="m{i}"><path d="{tail}" fill="{color}"/><rect x="{x}" y="{y}" width="{width}" height="49" rx="17" fill="{color}"/><text x="{x+21}" y="{y+32}" fill="{ink}" font-size="23">{escape(value)}</text></g>')
    styles.append('@keyframes highlight{0%,10%,100%{transform:translateY(0)}5%{transform:translateY(-3px)}}')
    styles.append('@media (prefers-reduced-motion:reduce){[class^="m"]{animation:none}}')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="437" viewBox="0 0 900 437" role="img" aria-labelledby="title desc">
<title id="title">Hi, I'm YZC0219</title><desc id="desc">I study data science and build EnergyTrace. Why did one workshop use almost 30% more energy in a month?</desc>
<style>{''.join(styles)}</style><rect x=".5" y=".5" width="899" height="436" rx="20" fill="{bg}" stroke="{border}"/>
<g font-family="Segoe UI,Arial,Microsoft YaHei,sans-serif"><circle cx="48" cy="39" r="16" fill="{accent}"/><text x="40" y="46" fill="{bg}" font-size="20" font-weight="600">Y</text><text x="76" y="36" fill="{ink}" font-size="17" font-weight="600">YZC0219</text><text x="76" y="55" fill="{muted}" font-size="11">LET'S TALK DATA</text><circle cx="731" cy="36" r="4" fill="{accent}"/><text x="745" y="40" fill="{muted}" font-size="12">Learning in public</text>
{''.join(groups)}<path d="M32 398H868" stroke="{border}"/><text x="32" y="422" fill="{accent}" font-size="11" letter-spacing="2">ENERGYTRACE / W05</text><text x="681" y="422" fill="{muted}" font-size="11">SIMULATED DATA</text></g></svg>'''


def typing(dark):
    ink = '#6be4c1' if dark else '#087e72'
    phrases = ['I STUDY DATA SCIENCE.', 'I BUILD ENERGYTRACE.', 'ENERGY USE ROSE 29.44%.', 'HOW MUCH DID OUTPUT CHANGE?']
    styles, clips, lines = [], [], []
    for i, phrase in enumerate(phrases):
        start, end = i*25, i*25+24
        if i == 0:
            rule = '0%,24%{opacity:1}25%,100%{opacity:0}'
        elif i == 3:
            rule = '0%,74%{opacity:0}75%,99%{opacity:1}100%{opacity:0}'
        else:
            rule = f'0%,{start-1}%{{opacity:0}}{start}%,{end}%{{opacity:1}}{end+1}%,100%{{opacity:0}}'
        styles.append(f'@keyframes l{i}{{{rule}}}.l{i}{{opacity:0;animation:l{i} 16s linear infinite}}')
        width = len(phrase)*15.7
        x = (900-width)/2
        clips.append(f'<clipPath id="c{i}"><rect x="{x}" y="0" width="0" height="65"><animate attributeName="width" values="0;0;{width};{width};0;0" keyTimes="0;.02;.16;.21;.249;1" begin="{i*4}s" dur="16s" repeatCount="indefinite"/></rect></clipPath>')
        lines.append(f'<g class="l{i}"><text clip-path="url(#c{i})" x="{x}" y="40" font-size="26" fill="{ink}" font-family="Consolas,DejaVu Sans Mono,monospace">{escape(phrase)}</text><rect x="{x}" y="18" width="2" height="27" fill="{ink}"><animate attributeName="x" values="{x};{x};{x+width};{x+width};{x};{x}" keyTimes="0;.02;.16;.21;.249;1" begin="{i*4}s" dur="16s" repeatCount="indefinite"/></rect></g>')
    styles.append('@media (prefers-reduced-motion:reduce){[class^="l"]{display:none;animation:none}.still{display:inline}}')
    lines.append(f'<text class="still" display="none" text-anchor="middle" x="450" y="40" font-size="26" fill="{ink}" font-family="Consolas,DejaVu Sans Mono,monospace">ENERGYTRACE / INDUSTRIAL ENERGY DECISION SUPPORT</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="65" viewBox="0 0 900 65" role="img" aria-label="I study data science and build EnergyTrace. Energy use rose 29.44%. How much did output change?"><defs>{"".join(clips)}</defs><style>{"".join(styles)}</style>{"".join(lines)}</svg>'


def main():
    for theme, dark in [('dark', True), ('light', False)]:
        (ROOT / f'assets/chat-{theme}.svg').write_text(conversation(dark), encoding='utf-8')
        (ROOT / f'assets/typing-{theme}.svg').write_text(typing(dark), encoding='utf-8')
    print('Created original animated conversation and typing assets, both themes')


if __name__ == '__main__':
    main()
