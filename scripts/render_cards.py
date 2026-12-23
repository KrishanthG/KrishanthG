#!/usr/bin/env python3
"""Render an editorial engineering-dossier GitHub profile using only Python stdlib."""
from pathlib import Path
import json, html, hashlib, os
ROOT=Path(__file__).resolve().parents[1]
P=json.loads((ROOT/'data/profile.json').read_text())
C=json.loads((ROOT/'data/contributions.json').read_text())
POR=json.loads((ROOT/'data/portrait.json').read_text())
OUT=ROOT/'cards'; OUT.mkdir(exist_ok=True)
THEMES={
 'light':{'bg':'#F3EFE5','panel':'#EAE4D7','ink':'#171612','muted':'#716B60','rule':'#CFC7B8','red':'#D84B32','gold':'#B68A35','white':'#FFFDF7'},
 'dark':{'bg':'#11110F','panel':'#1B1A17','ink':'#F3EFE5','muted':'#AAA293','rule':'#3A3831','red':'#F06449','gold':'#D7B45A','white':'#FFFDF7'} }
def esc(s): return html.escape(str(s),quote=True)
def write(name,body):
    (OUT/name).write_text(body,encoding='utf-8')
def svgdoc(w,h,t,body,extra=''):
    c=THEMES[t]
    css=f'''<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Oswald:wght@500;600;700&family=DM+Serif+Display:ital@1&display=swap');
    text{{fill:{c['ink']};font-family:Arial,Helvetica,sans-serif}}
    .mono{{font-family:'Courier New',monospace;letter-spacing:2px}}
    .display{{font-family:Impact,'Arial Narrow',Arial,sans-serif;font-weight:900;letter-spacing:-1.5px}}
    .serif{{font-family:Georgia,serif;font-style:italic}}
    .muted{{fill:{c['muted']}}} .red{{fill:{c['red']}}} .gold{{fill:{c['gold']}}} .rule{{stroke:{c['rule']}}}
    .scan{{animation:scan 7s linear infinite}} .pulse{{animation:pulse 2.4s ease-in-out infinite}}
    .orbit{{transform-origin:925px 258px;animation:orbit 24s linear infinite}}
    .glow{{filter:drop-shadow(0 0 5px {c['red']})}}
    @keyframes scan{{0%{{transform:translateY(0);opacity:0}}12%{{opacity:.8}}80%{{opacity:.8}}100%{{transform:translateY(360px);opacity:0}}}}
    @keyframes pulse{{50%{{opacity:.3}}}} @keyframes orbit{{to{{transform:rotate(360deg)}}}}
    @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
    </style>'''
    css=css.replace('&','&amp;')
    defs=f'''<defs><pattern id="microgrid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{c['rule']}" stroke-width=".65" opacity=".48"/></pattern><linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{c['red']}"/><stop offset=".5" stop-color="{c['gold']}"/><stop offset="1" stop-color="{c['red']}"/></linearGradient></defs>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{css}{defs}{extra}{body}</svg>'

def portrait(t):
    c=THEMES[t]; x0,y0,pw,ph=710,80,430,360; cols,rows=POR['cols'],POR['rows']; step=min((pw-20)/(cols+.5),(ph-10)/rows); ox=x0+(pw-step*(cols+.5))/2; oy=y0+ph-step*rows
    dots=[]
    for i,j,l in POR['cells']:
        darkness=max(0,min(1,(235-l)/190)); r=step*(.08+.43*darkness)
        if r>step*.095:
            x=ox+(i+(1 if j%2 else .5))*step; y=oy+(j+.5)*step
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>')
    return f'''<rect x="690" y="58" width="470" height="410" rx="14" fill="{c["panel"]}" stroke="{c["rule"]}"/><rect x="690" y="58" width="470" height="410" rx="14" fill="url(#microgrid)" opacity=".42"/><circle cx="925" cy="258" r="190" fill="none" stroke="{c["red"]}" stroke-width="1.4" opacity=".6" stroke-dasharray="3 9" class="orbit"/><g fill="{c["ink"]}">{''.join(dots)}</g><rect class="scan" x="700" y="72" width="450" height="2" fill="url(#edge)"/><text x="714" y="91" class="mono muted" font-size="11">SUBJECT / {esc(P["file_no"])}</text><circle cx="1125" cy="90" r="5" fill="{c["red"]}" class="pulse"/><g transform="rotate(-8 1064 423)"><rect x="970" y="395" width="166" height="48" rx="4" fill="{c["panel"]}" stroke="{c["red"]}" stroke-width="3"/><text x="1053" y="428" text-anchor="middle" class="display red" font-size="29">VERIFIED</text></g>'''

def hero(t):
    c=THEMES[t]; name=P['name'].split(); first,last=name[0], ' '.join(name[1:])
    body=f'''<rect width="1200" height="520" rx="16" fill="{c['bg']}"/><rect width="1200" height="520" rx="16" fill="url(#microgrid)" opacity=".20"/><rect x="1" y="1" width="1198" height="518" rx="16" fill="none" stroke="{c['rule']}"/><path d="M38 62H1162" stroke="url(#edge)" stroke-width="2"/><text x="38" y="43" class="mono muted" font-size="13">ENGINEERING DOSSIER / {esc(P['file_no'])} / {esc(P['location'])}</text><text x="1160" y="43" text-anchor="end" class="mono" font-size="12">{esc(P['status'])} <tspan class="red pulse">●</tspan></text><text x="38" y="196" class="display" font-size="94">{esc(first)}</text><text x="38" y="306" class="display red" font-size="100">{esc(last)}</text><text x="42" y="360" class="serif" font-size="26">{esc(P['tagline'][0])}</text><text x="42" y="393" class="serif" font-size="26">{esc(P['tagline'][1])}</text><text x="42" y="443" class="mono muted" font-size="13">{esc(P['role'])}</text><text x="42" y="474" class="mono muted" font-size="12">PYTHON / AI &amp; ML / FULL STACK / TAMIL NLP</text>{portrait(t)}<line x1="38" y1="490" x2="1162" y2="490" class="rule"/><text x="38" y="510" class="mono muted" font-size="10">01 RESEARCH</text><text x="330" y="510" class="mono muted" font-size="10">02 ENGINEER</text><text x="650" y="510" class="mono muted" font-size="10">03 VALIDATE</text><text x="1000" y="510" class="mono muted" font-size="10">04 SHIP</text>'''
    return svgdoc(1200,520,t,body)

def wrap_words(text, max_chars=58, max_lines=3):
    words=str(text).split(); lines=[]; current=''
    for word in words:
        candidate=(current+' '+word).strip()
        if len(candidate)>max_chars and current:
            lines.append(current); current=word
        else: current=candidate
    if current: lines.append(current)
    return lines[:max_lines]

def project_card(p,t):
    c=THEMES[t]; ac=c['red'] if p['accent']=='orange' else c['gold'] if p['accent']=='gold' else c['ink']
    desc_svg=''.join(f'<text x="38" y="166" dy="{i*27}" font-size="18" class="muted">{esc(line)}</text>' for i,line in enumerate(wrap_words(p['desc'])))
    body=f'''<rect width="560" height="300" rx="16" fill="{c['bg']}" stroke="{c['rule']}" stroke-width="1.5"/><rect width="560" height="300" rx="16" fill="url(#microgrid)" opacity=".18"/><rect x="0" y="0" width="9" height="300" rx="4" fill="{ac}"/><path d="M28 54H532" stroke="{c['rule']}"/><text x="38" y="36" class="mono muted" font-size="13">PROJECT / {esc(p['slug'].upper())}</text><text x="522" y="36" text-anchor="end" class="mono" font-size="12">{esc(p['status'])} <tspan fill="{ac}" class="pulse">●</tspan></text><text x="38" y="116" class="display" font-size="48">{esc(p['name'])}</text>{desc_svg}<path d="M38 244H522" stroke="{c['rule']}"/><text x="38" y="274" class="mono muted" font-size="12">{esc(p['stack'].upper())}</text><g class="glow"><path d="M492 274h30m-10 -10l10 10 -10 10" stroke="{ac}" fill="none" stroke-width="2.5"/></g><rect x="520" y="0" width="40" height="4" fill="url(#edge)"/>'''
    return svgdoc(560,300,t,body)
def activity(t):
 c=THEMES[t]; days=C.get('days',{}); total=C.get('total',0)
 # contribution heatmap grid; weeks x days, with deterministic intensity from available data
 dates=sorted(days); vals=[days[d] for d in dates][-371:]; maxv=max(vals or [1]); cells=[]
 vals=[0]*(371-len(vals))+vals
 for idx in range(371):
  v=vals[idx]
  level=0 if v==0 else min(4,1+int(v/maxv*3))
  col=idx//7; row=idx%7; colors=[c['panel'],c['rule'],c['gold'],c['red'],c['red']]
  cells.append(f'<rect x="{100+col*14}" y="{120+row*14}" width="10" height="10" rx="2" fill="{colors[level]}"/>')
 body=f"""<rect width="1200" height="250" rx="14" fill="{c['bg']}" stroke="{c['rule']}"/><text x="32" y="42" class="mono muted" font-size="13">CONTRIBUTION TRACE / LAST 12 MONTHS</text><text x="1160" y="48" text-anchor="end" class="display" font-size="36">{(f'{total:,} CONTRIBUTIONS' if total else 'RUN WORKFLOW TO LOAD LIVE DATA')} <tspan class="muted" font-size="14"></tspan></text>{''.join(cells)}<text x="32" y="235" class="mono muted" font-size="10">LIVE DATA · UPDATED BY GITHUB ACTIONS · PROFILE: KRISHANTHG</text>"""
 return svgdoc(1200,250,t,body)
def kit(t):
 c=THEMES[t]; rows=[]
 for i,(label,items) in enumerate(P['kit']):
  y=95+i*56
  rows.append(f'<text x="35" y="{y}" class="mono red" font-size="12">{esc(label)}</text><text x="250" y="{y}" font-size="16">{esc("   ·   ".join(items))}</text><line x1="35" y1="{y+18}" x2="1165" y2="{y+18}" stroke="{c["rule"]}"/>')
 body=f'<rect width="1200" height="390" rx="14" fill="{c["bg"]}" stroke="{c["rule"]}"/><text x="35" y="45" class="mono muted" font-size="13">TECHNICAL FIELD NOTES / TOOLKIT</text>'+''.join(rows)
 return svgdoc(1200,390,t,body)
def record(t):
 c=THEMES[t]; rows=[]
 for i,(kind,title,sub) in enumerate(P['record']):
  y=85+i*68
  rows.append(f'<text x="35" y="{y}" class="mono red" font-size="11">{esc(kind)}</text><text x="210" y="{y}" class="display" font-size="22">{esc(title)}</text><text x="690" y="{y}" font-size="15">{esc(sub[0])}</text><text x="1155" y="{y}" text-anchor="end" class="mono muted" font-size="10">{esc(sub[1])}</text><line x1="35" y1="{y+20}" x2="1165" y2="{y+20}" stroke="{c["rule"]}"/>')
 body=f'<rect width="1200" height="430" rx="14" fill="{c["bg"]}" stroke="{c["rule"]}"/><text x="35" y="42" class="mono muted" font-size="13">ACADEMIC &amp; PROFESSIONAL RECORD</text>'+''.join(rows)
 return svgdoc(1200,430,t,body)
def link_card(item,t):
 c=THEMES[t]; body=f'<rect width="280" height="88" rx="10" fill="{c["bg"]}" stroke="{c["rule"]}"/><text x="22" y="38" class="mono red" font-size="12">CONNECT / 0{P["links"].index(item)+1}</text><text x="22" y="65" class="display" font-size="22">{esc(item["label"])}</text><path d="M245 58h18m-7 -7l7 7 -7 7" stroke="{c["ink"]}" fill="none" stroke-width="2"/>'
 return svgdoc(280,88,t,body)
def write_pair(name,fn):
 for theme in ('light','dark'): write(f'{name}-{theme}.svg',fn(theme))
for n,fn in [('hero',hero),('activity',activity),('kit',kit),('record',record)]: write_pair(n,fn)
for p in P['projects']:
 for theme in ('light','dark'): write(f"project-{p['slug']}-{theme}.svg",project_card(p,theme))
for l in P['links']:
 for theme in ('light','dark'): write(f"link-{l['slug']}-{theme}.svg",link_card(l,theme))
# Version query strings prevent stale GitHub image cache.
def version(file): return hashlib.sha1((ROOT/'cards'/file).read_bytes()).hexdigest()[:8]
def picture(name,alt,width='100%'):
 return f'<picture><source media="(prefers-color-scheme: dark)" srcset="./cards/{name}-dark.svg?v={version(name+"-dark.svg")}"><img src="./cards/{name}-light.svg?v={version(name+"-light.svg")}" width="{width}" alt="{esc(alt)}"></picture>'
lines=['<!-- Generated by scripts/render_cards.py. Edit data/profile.json, then run the renderer. -->','',picture('hero',P['seo']['title']+'. '+ ' '.join(P['tagline'])),'','<div align="center">']
for l in P['links']:
 n='link-'+l['slug']; lines.append(f'<a href="{esc(l["url"])}">'+picture(n,l['label']+' — Krishanth G','24%')+'</a>')
lines+=['</div>','','<sub>SELECTED PROJECTS / AI ENGINEERING · PYTHON DEVELOPMENT · INDIC NLP · OPEN SOURCE</sub>','']
for start in range(0,len(P['projects']),2):
 lines.append('<div align="center">')
 for p in P['projects'][start:start+2]:
  n='project-'+p['slug']; lines.append(f'<a href="{esc(p["url"])}">'+picture(n,p['alt'],'49%')+'</a>')
 lines.append('</div>')
lines+=['',picture('activity',(f"GitHub contribution activity for Krishanth G: {C.get('total',0)} contributions in the last year." if C.get('total') else 'GitHub contribution activity card; live contribution data is loaded by GitHub Actions.')),'',picture('kit','Technical toolkit: AI and machine learning, backend, frontend, data and development tools.'),'',picture('record','Krishanth G academic and professional record: Navsar Engineering, IIT Madras, M.N.M. Jain Engineering College, Central Polytechnic College and Stanford Code in Place.'),'', '<div align="center">','',f'**{P["seo"]["title"]}**','',P['seo']['description'],'','**Topics:** Python development · Artificial intelligence · Machine learning · Retrieval-augmented generation (RAG) · Tamil natural language processing · MuRIL · Full-stack development · Open-source software.','','[Portfolio](https://krishanthg.github.io/) · [GitHub repositories](https://github.com/KrishanthG?tab=repositories) · [LinkedIn](https://www.linkedin.com/in/krishanth-g/) · [SanitizAI on PyPI](https://pypi.org/project/sanitizai/)','','*Build with intent. Verify with evidence. Ship with purpose.*','','</div>']
(ROOT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Rendered',len(list(OUT.glob('*.svg'))),'SVGs and README.md')
