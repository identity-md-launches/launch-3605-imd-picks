"""Original 9:16 graphics for the 30 s cut and 15 s teaser."""

from __future__ import annotations

import math
from pathlib import Path
from generate_frames import logo, txt, GREEN, WHITE, MUTED

ROOT = Path("test/scratch/frames-vertical")


def base():
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">',
         '<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">'
         '<stop stop-color="#050b16"/><stop offset="1" stop-color="#113349"/>'
         '</linearGradient><radialGradient id="g"><stop stop-color="#39e0ad" stop-opacity=".25"/>'
         '<stop offset="1" stop-color="#39e0ad" stop-opacity="0"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#b)"/>',
         '<circle cx="680" cy="840" r="730" fill="url(#g)"/>',
         '<g stroke="#6e9fc0" stroke-opacity=".065">']
    p += [f'<path d="M{x} 0V1920"/>' for x in range(0,1081,120)]
    p += [f'<path d="M0 {y}H1080"/>' for y in range(0,1921,120)]
    p += ['</g>']
    return p


def write(name, frame, p):
    d=ROOT/name
    d.mkdir(parents=True,exist_ok=True)
    (d/f"{frame:04d}.svg").write_text("".join(p)+"</svg>")


def swarm():
    labels=["FORM","INJURIES","MATCHUPS","HISTORY","ODDS","RISK","SOURCES","REVIEW"]
    for frame in range(50):
        t=frame/10
        p=base()
        p += [logo(72,75,102),txt(198,151,"IMD PICKS",58,GREEN,800),
              txt(77,380,"THE IMD",95,WHITE,800),txt(77,495,"SWARM",122,WHITE,800),
              txt(80,575,"Independent perspectives.",37,MUTED),
              txt(80,628,"One connected analysis.",37,MUTED)]
        cx,cy=540,1090
        pos=[]
        for i in range(8):
            ang=2*math.pi*i/8+.05*math.sin(t+i)
            r=305+10*math.sin(t*2+i)
            x=cx+r*math.cos(ang); y=cy+r*math.sin(ang)
            pos.append((x,y))
        for i,(x,y) in enumerate(pos):
            p.append(f'<path d="M{cx} {cy} L{x:.1f} {y:.1f}" stroke="#39e0ad" stroke-opacity=".35" stroke-width="3"/>')
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="#39e0ad" opacity=".8"/>')
            p.append(txt(x,y-38,labels[i],23,WHITE,700,'text-anchor="middle"'))
        p += [f'<circle cx="{cx}" cy="{cy}" r="100" fill="#123248" stroke="#39e0ad" stroke-width="4"/>',
              txt(cx,cy+18,"IMD",65,WHITE,800,'text-anchor="middle"'),
              txt(540,1680,"RESEARCH  /  CHALLENGE  /  REVIEW",31,GREEN,700,'text-anchor="middle"'),
              txt(540,1770,"No prediction is guaranteed.",27,MUTED,500,'text-anchor="middle"')]
        write("swarm",frame,p)


def pricing():
    tiers=[("1–4 EVENTS","1 IMD"),("5–9 EVENTS","1.5 IMD"),("10–14 EVENTS","2 IMD")]
    for frame in range(50):
        t=frame/10
        p=base()
        p += [logo(72,75,102),txt(198,151,"IMD PICKS",58,GREEN,800),
              txt(78,345,"CLEAR PRICING.",89,WHITE,800),
              txt(80,415,"One Swarm analysis.",38,MUTED)]
        for i,(label,price) in enumerate(tiers):
            y=530+i*350+max(0,(i*1.1-t))*40
            opacity=max(.15,min(1,(t-i*.7+1)*1.3))
            p += [f'<g opacity="{opacity:.2f}"><rect x="76" y="{y:.1f}" width="928" height="300" rx="33" fill="#142a3a" stroke="#39e0ad" stroke-opacity=".5" stroke-width="3"/>',
                  txt(118,y+99,label,47,WHITE,700),txt(118,y+228,price,86,GREEN,800),'</g>']
        p += [txt(79,1700,"Up to 14 events. Multiple sports.",34,WHITE,700),
              txt(79,1765,"Ethereum gas is additional.",29,MUTED)]
        write("pricing",frame,p)


def report():
    for frame in range(50):
        p=base()
        p += [logo(72,75,102),txt(198,151,"IMD PICKS",58,GREEN,800),
              txt(75,310,"GENUINE REPORT",76,WHITE,800),
              txt(77,369,"Archived example • 02 Dec 2026",31,MUTED),
              '<rect x="74" y="455" width="932" height="1215" rx="32" fill="#101f31" stroke="#31546a" stroke-width="3"/>',
              txt(115,540,"PITTSBURGH AT ST. LOUIS",35,GREEN,800),
              txt(115,610,"Primary: St. Louis moneyline",37,WHITE,700),
              '<circle cx="540" cy="900" r="210" fill="none" stroke="#254753" stroke-width="31"/>',
              '<path d="M540 690 A210 210 0 1 1 416 1069" fill="none" stroke="#39e0ad" stroke-width="31" stroke-linecap="round"/>',
              txt(540,915,"60%",125,WHITE,800,'text-anchor="middle"'),
              txt(540,990,"estimated probability",31,MUTED,500,'text-anchor="middle"'),
              txt(116,1250,"MODERATE confidence",45,GREEN,800),
              txt(116,1320,"MODERATE–HIGH overall risk",35,WHITE,600),
              txt(116,1430,"Alternatives • form • sources",32,MUTED),
              txt(116,1500,"Reasoning and counter-evidence",31,MUTED),
              txt(77,1775,"Real research. No certainty claim.",31,WHITE,700),
              txt(77,1834,"Archived research; not a live wager.",27,MUTED)]
        write("report",frame,p)


def endcard():
    for frame in range(40):
        p=base()
        p += [logo(426,260,228),
              txt(540,660,"IMD PICKS",98,WHITE,800,'text-anchor="middle"'),
              txt(540,777,"BEYOND",77,GREEN,800,'text-anchor="middle"'),
              txt(540,870,"THE ODDS.",77,GREEN,800,'text-anchor="middle"'),
              txt(540,990,"POWERED BY THE SWARM.",35,WHITE,700,'text-anchor="middle"'),
              txt(540,1050,"STARTING AT 1 IMD.",35,WHITE,700,'text-anchor="middle"'),
              txt(540,1210,"IMDPICKS.COM",55,GREEN,800,'text-anchor="middle"'),
              txt(540,1310,"Experience the Swarm.",36,WHITE,600,'text-anchor="middle"'),
              txt(540,1768,"Predictions are informational.",32,MUTED,500,'text-anchor="middle"'),
              txt(540,1810,"Results are not guaranteed.",32,MUTED,500,'text-anchor="middle"'),
              txt(540,1852,"Bet responsibly.",32,MUTED,500,'text-anchor="middle"')]
        write("endcard",frame,p)


if __name__=="__main__":
    swarm();pricing();report();endcard()
    print("vertical SVG frames generated")
