from pathlib import Path
from math import sin,cos,pi,sqrt
import html

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
ASSETS.mkdir(exist_ok=True)
THEMES={
 'dark':dict(bg='#141516',fg='#f0f0e9',secondary='#a3a49e',quiet='#8c9089',line='#3a3d3b',art='#e0e3d8',paper='#171819'),
 'light':dict(bg='#f4f3ee',fg='#222320',secondary='#5c6059',quiet='#757970',line='#c9cbc2',art='#343b34',paper='#eeeee7')}
FONT="Arial, Helvetica, sans-serif"
MONO="'Courier New', monospace"
PANEL_WIDTH=800

def esc(s):return html.escape(str(s))
def text(x,y,s,size=14,fill='currentColor',family=FONT,weight=400,letter=0,anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" font-weight="{weight}" letter-spacing="{letter}" text-anchor="{anchor}">{esc(s)}</text>'
def line(x1,y1,x2,y2,color,opacity=1,w=1,dash=''):
 return f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{w}" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def root(w,h,title,desc,c):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{esc(title)}</title><desc id="desc">{esc(desc)}</desc><rect width="100%" height="100%" rx="2" fill="{c["bg"]}"/><style>@media(prefers-reduced-motion:reduce){{.packet{{display:none}}}}</style>'

def project3(p):
 # Orthographic view of the switching fabric, looking along a diagonal.
 x,y,z=p
 return (1.15*x+0.48*y,0.12*x-0.44*y+0.87*z)

def weave(c,cx,cy,scale):
 # 64 paths exchange their row and column indices through the core of a
 # mathematical switching fabric. This is a procedural sculpture, not live traffic.
 paths=[]
 for a in range(8):
  for b in range(8):
   A=(a-3.5)*0.43; B=(b-3.5)*0.43
   points=[]; depths=[]
   for j in range(91):
    t=j/90
    # Input and output ports have a square lattice cross section. A smooth
    # permutation rotates that cross section around the axis of the routes.
    s=t*t*(3-2*t)
    angle=pi*0.69*s
    pinch=1-0.30*sin(pi*t)**2
    y=pinch*(A*cos(angle)-B*sin(angle))
    z=pinch*(A*sin(angle)+B*cos(angle))
    # The entire fabric arches, while the outer strands bend independently.
    z+=0.50*sin(pi*t)-0.18*sin(2*pi*t)
    y+=0.48*sin(2*pi*t)
    x=-3.0+6*t
    u,v=project3((x,y,z)); points.append((cx+u*scale,cy+v*scale)); depths.append(-0.43*x+0.76*y+0.48*z)
   paths.append((sum(depths)/len(depths),a,b,points))
 paths.sort(key=lambda p:p[0])
 def d(ps):return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in ps)
 res=[]
 # Visible endpoints connect to sparse registration marks, without a box.
 for k,(_,a,b,ps) in enumerate(paths):
  lum=0.16+0.77*(k/63)**1.3
  path=d(ps)
  res.append(f'<path class="flow-route" pathLength="1" d="{path}" stroke="{c["art"]}" stroke-opacity="{lum:.3f}" stroke-width="{0.82 if k<40 else 1.08}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
  for x,y in (ps[0],ps[-1]):res.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{1.6 if k>40 else 1.1}" fill="{c["art"]}" opacity="{lum:.2f}"/>')
  if (a*8+b)%9==0 or (a,b)==(4,3):
   # Offset packets traverse each route at different times. Static dots are
   # provided independently so the art remains intact when animations stop.
   res.append(f'<circle class="packet" r="2.9" fill="{c["fg"]}"><animateMotion dur="{5.3+(a+b)*0.27:.2f}s" begin="-{0.8+0.46*(a*8+b):.2f}s" repeatCount="indefinite" path="{path}"/></circle>')
 return ''.join(res)

def hero(c,mobile=False):
 # The same artwork forms at the center, then docks in the identity column.
 # Every base state is the completed card, including when motion is reduced.
 w,h=(420,466) if mobile else (900,280)
 pace=.75 if mobile else 1
 duration=4.6*pace
 start=(210,204) if mobile else (450,140)
 end=(294,90) if mobile else (158,151)
 scale=23 if mobile else 28
 def reveal(markup,at):
  return f'<g class="profile-reveal" style="animation-delay:{at*pace:.3f}s">{markup}</g>'
 css=f'''<style>
 .flow-position{{transform-origin:0 0;animation:flow-dock {duration:.3f}s cubic-bezier(.65,0,.25,1) both}}
 .flow-shape{{transform-origin:0 0;animation:flow-arrive {duration:.3f}s cubic-bezier(.2,.8,.2,1) both}}
 .flow-route{{stroke-dasharray:1;stroke-dashoffset:0;animation:flow-draw {1.25*pace:.3f}s ease-out {.1*pace:.3f}s both}}
 .profile-frame{{stroke-dasharray:1;stroke-dashoffset:0;animation:frame-draw {.7*pace:.3f}s ease-in-out {2.65*pace:.3f}s both}}
 .profile-reveal{{opacity:1;animation:profile-show {.32*pace:.3f}s ease-out both}}
 @keyframes flow-dock{{0%,54.35%{{transform:translate({start[0]}px,{start[1]}px)}}78.26%,100%{{transform:translate({end[0]}px,{end[1]}px)}}}}
 @keyframes flow-arrive{{0%{{transform:scale(.25);opacity:0}}30.43%,54.35%{{transform:scale(1.5);opacity:1}}78.26%,100%{{transform:scale(1);opacity:1}}}}
 @keyframes flow-draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
 @keyframes frame-draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
 @keyframes profile-show{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:none}}}}
 @media(prefers-reduced-motion:reduce){{.flow-position,.flow-shape,.flow-route,.profile-frame,.profile-reveal{{animation:none!important}}}}
 </style>'''
 desc=('Joseph Alexander, backend engineering student in Kottayam, India. '
       'Building APIs, short links and booking systems. '
       'Stack: Python, FastAPI, PostgreSQL and Redis. '
       'Email: josephalexander283@gmail.com. LinkedIn: josephalexander10. '
       'The flow forms at the center, then moves into the compact profile card. '
       'The introduction plays once; small packets continue along the routes.')
 o=[root(w,h,'Joseph Alexander - backend engineering',desc,c),css,
    f'<defs><clipPath id="profile-window"><rect x="1" y="13" width="{w-2}" height="{h-14}" rx="8"/></clipPath></defs>',
    f'<rect class="profile-frame" pathLength="1" x="0.75" y="12" width="{w-1.5}" height="{h-12.75}" rx="9" fill="none" stroke="{c["line"]}" stroke-width="1.2"/>',
    reveal(f'<rect x="18" y="1" width="154" height="22" fill="{c["bg"]}"/>'+text(25,17,'Josephalexander06',13,c['secondary'],MONO),3.2),
    '<g clip-path="url(#profile-window)">',
    f'<g class="flow-position" transform="translate({end[0]} {end[1]})" style="transform:translate({end[0]}px,{end[1]}px)">',
    '<g class="flow-shape">',weave(c,0,0,scale),'</g></g></g>']
 if mobile:
  identity=(text(25,66,'Joseph',23,c['fg'],MONO)+
        text(25,96,'Alexander',23,c['fg'],MONO))
  o += [reveal(identity,3.45),
        reveal(text(25,137,'Kottayam, India',14,c['secondary'],MONO),3.55),
        reveal(line(25,166,395,166,c['line']),3.35)]
  rows=[text(25,198,'About',18,c['fg'],MONO),
        text(25,225,'Backend engineering student.',18,c['secondary'],MONO),
        text(25,250,'Building APIs, short links',18,c['secondary'],MONO),
        text(25,275,'and booking systems.',18,c['secondary'],MONO),
        line(25,293,395,293,c['line']),
        text(25,321,'Stack',18,c['fg'],MONO),
        text(25,348,'Python · FastAPI',18,c['secondary'],MONO),
        text(25,373,'PostgreSQL · Redis',18,c['secondary'],MONO),
        text(25,409,'Elsewhere',18,c['fg'],MONO),
        text(25,438,'LinkedIn · Email',18,c['secondary'],MONO)]
 else:
  o += [reveal(text(158,54,'Joseph Alexander',18,c['fg'],MONO,400,0,'middle'),3.45),
        reveal(text(158,253,'Kottayam, India',14,c['secondary'],MONO,400,0,'middle'),3.55),
        reveal(line(316,39,316,253,c['line']),3.35)]
  rows=[text(343,54,'About',15,c['fg'],MONO),
        text(343,81,'Backend engineering student.',15,c['secondary'],MONO),
        text(343,104,'Building APIs, short links and booking systems.',15,c['secondary'],MONO),
        line(343,121,872,121,c['line']),
        text(343,150,'Stack',15,c['fg'],MONO),
        text(343,176,'Python · FastAPI · PostgreSQL · Redis',15,c['secondary'],MONO),
        text(343,212,'Elsewhere',15,c['fg'],MONO),
        text(343,238,'LinkedIn · josephalexander283@gmail.com',15,c['secondary'],MONO)]
 o += [reveal(row,3.5+i*.06) for i,row in enumerate(rows)]
 return ''.join(o)+'</svg>'

def moving_dot(path,c,duration=4.8,delay=0):
 # Illustrative motion only; it does not represent live requests or availability.
 return f'<circle class="packet" r="2.5" fill="{c["fg"]}"><animateMotion dur="{duration}s" begin="-{delay}s" repeatCount="indefinite" path="{path}"/></circle>'

def source_link(c,x,y):
 return text(x-22,y,'VIEW CODE',11,c['secondary'],MONO,400,.9,'end')+f'<path d="M{x-10},{y-1}l10-10m-9 0h9v9" stroke="{c["secondary"]}" stroke-width="1.2" fill="none"/>'

def shortener_art(c,x,y):
 # A destination URL folds into a short alias. Read from the alias along the
 # lower return path to the documented HTTP 307 redirect response.
 o=[f'<g transform="translate({x} {y})">',
    text(0,10,'DESTINATION',10,c['secondary'],MONO,400,1),
    text(0,34,'example.org/events/community',13,c['art'],MONO),
    line(0,45,308,45,c['line']),
    text(236,97,'/a7Kp',25,c['fg'],MONO,400,-.7,'middle')]
 for i in range(9):
  start=12+i*26
  d=f'M{start} 49 C{start} 76 184 53 194 88'
  o.append(f'<path d="{d}" stroke="{c["art"]}" stroke-opacity="{.17+i*.065:.3f}" stroke-width=".9" fill="none"/>')
  if i in (2,7):o.append(moving_dot(d,c,4.4,1.2+i*.3))
 o += [f'<path d="M292 88H314V127H10V62" fill="none" stroke="{c["quiet"]}" stroke-width="1"/>',
       f'<path d="M6 68l4-6 4 6" fill="none" stroke="{c["quiet"]}" stroke-width="1"/>',
       text(162,118,'307 / REDIRECT',10,c['secondary'],MONO,400,.8,'middle'),
       moving_dot('M292 88H314V127H10V62',c,5.6,2.2),'</g>']
 return ''.join(o)

def venue_art(c,x,y):
 # An abstract schedule: three venue tracks, one outlined reservation.
 # These shapes are illustrations, not actual venue data or availability.
 o=[f'<g transform="translate({x} {y})">',
    text(0,10,'FIND A SPACE. MAKE IT HAPPEN.',10,c['secondary'],MONO,400,.6)]
 for i in range(8):
  o.append(line(10+i*42,27,10+i*42,119,c['line'],.6,1))
 for j in range(3):
  yy=43+j*30
  o.append(line(0,yy,316,yy,c['quiet'],.65,1))
  o.append(f'<circle cx="0" cy="{yy}" r="2.2" fill="{c["secondary"]}"/>')
 # Thin, offset blocks retain the profile's technical drawing style.
 for xx,yy,ww in [(22,32,74),(176,32,110),(38,92,106),(213,92,65)]:
  o.append(f'<rect x="{xx}" y="{yy}" width="{ww}" height="22" fill="{c["bg"]}" stroke="{c["quiet"]}" stroke-width=".8"/>')
  o.append(line(xx+7,yy+7,xx+ww-7,yy+7,c['line'],.7,1))
 o += [f'<rect x="118" y="60" width="102" height="26" fill="{c["bg"]}" stroke="{c["art"]}" stroke-width="1.2"/>',
       text(169,77,'RESERVE',11,c['fg'],MONO,400,.7,'middle'),
       f'<path d="M228 65l4 4 8-9" fill="none" stroke="{c["art"]}" stroke-width="1.2"/>',
       moving_dot('M0 73H116',c,5.4,1.1),
       text(314,137,'DISCOVER / REQUEST / BOOK',10,c['secondary'],MONO,400,.6,'end'),'</g>']
 return ''.join(o)

def project(c,kind,mobile=False):
 is_short=kind=='url-shortener'
 name='URL Shortener' if is_short else 'BookMyVenue'
 desc=('Short links, cached redirects and visit analytics. Built with FastAPI, PostgreSQL and Redis.'
       if is_short else 'Venue discovery and booking for local communities. A WeCode community project using FastAPI and PostgreSQL.')
 w,h=(480,346) if mobile else (900,230)
 o=[root(w,h,name,desc+' The accompanying illustration is conceptual.',c)]
 label='01 / SELECTED WORK' if is_short else '02 / COMMUNITY PROJECT'
 o += [text(26,28,label,11,c['secondary'],MONO,400,.75),line(26,40,w-26,40,c['line'])]
 if not is_short:o.append(text(w-27,28,'WECODE',11,c['secondary'],MONO,400,.9,'end'))
 if mobile:
  o += [text(26,84,name,34,c['fg'],FONT,700,-1.2)]
  if is_short:
   o += [text(27,112,'Short links. Cached redirects. Visit analytics.',16,c['secondary']),
         text(27,139,'FastAPI / PostgreSQL / Redis',13,c['secondary'],MONO)]
  else:
   o += [text(27,112,'Venue discovery and community bookings.',16,c['secondary']),
         text(27,139,'FastAPI / PostgreSQL',13,c['secondary'],MONO)]
  o += [(shortener_art if is_short else venue_art)(c,80,168),source_link(c,w-28,h-20)]
 else:
  o += [text(29,96,name,36,c['fg'],FONT,700,-1.3)]
  if is_short:
   o += [text(30,128,'Short links. Cached redirects. Visit analytics.',17,c['secondary']),
         text(30,169,'FastAPI / PostgreSQL / Redis',13,c['secondary'],MONO)]
  else:
   o += [text(30,128,'Venue discovery and community bookings.',17,c['secondary']),
         text(30,169,'FastAPI / PostgreSQL',13,c['secondary'],MONO)]
  o += [(shortener_art if is_short else venue_art)(c,535,56),source_link(c,w-29,h-20)]
 return ''.join(o)+'</svg>'

def picture(asset,alt,href):
 # GitHub rewrites theme media queries and can discard combined width rules.
 # Select the theme on the link, keeping each picture's width query independent.
 variants=[]
 for theme in ('light','dark'):
  variants.append(
   f'  <a href="{esc(href)}#gh-{theme}-mode-only">\n'
   '    <picture>\n'
   f'      <source media="(max-width: 600px)" srcset="assets/{asset}-{theme}-mobile.svg">\n'
   f'      <img width="{PANEL_WIDTH}" alt="{esc(alt)}" src="assets/{asset}-{theme}.svg">\n'
   '    </picture>\n'
   '  </a>')
 return '<p align="center">\n'+'\n'.join(variants)+'\n</p>'

def generate():
 for theme,c in THEMES.items():
  for mob in (False,True):
   suffix='-mobile' if mob else ''
   (ASSETS/f'profile-intro-{theme}{suffix}.svg').write_text(hero(c,mob))
   for kind in ('url-shortener','bookmyvenue'):
    (ASSETS/f'{kind}-{theme}{suffix}.svg').write_text(project(c,kind,mob))
 readme=picture('profile-intro','Joseph Alexander — Backend engineering student in Kottayam, India. Building APIs, short links and booking systems. Stack: Python, FastAPI, PostgreSQL and Redis. Email: josephalexander283@gmail.com. LinkedIn: josephalexander10. The flow opens in the center and settles into the profile card.','https://github.com/Josephalexander06')+'\n\n'
 for asset,repo,alt in (
  ('url-shortener','URL_Shorten','URL Shortener — short links, cached redirects and visit analytics. FastAPI, PostgreSQL and Redis. View source code.'),
  ('bookmyvenue','BookMyVenue','BookMyVenue — venue discovery and community bookings. WeCode community project. FastAPI and PostgreSQL. View source code.')
 ):
  readme+=picture(asset,alt,f'https://github.com/Josephalexander06/{repo}')+'\n\n'
 readme+='<p align="center"><a href="mailto:josephalexander283@gmail.com">Email</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/josephalexander10/">LinkedIn</a></p>\n'
 (ROOT/'README.md').write_text(readme)
 # This viewer uses the exact same image assets and links as the README.
 preview='''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Joseph Alexander — Switchyard</title><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0;background:#fff}main{max-width:__PANEL_WIDTH__px;margin:24px auto;padding:0 12px}picture,img{display:block;width:100%;height:auto}p{font:14px/1.6 Arial,sans-serif;color:#5c6059;text-align:center;margin:0 0 16px}p:last-child{margin:20px 0}p a{color:inherit;text-decoration:none}p a:hover{text-decoration:underline}a[href$="#gh-light-mode-only"]{display:block}a[href$="#gh-dark-mode-only"]{display:none}a:focus-visible{outline:2px solid #777;outline-offset:4px}@media(prefers-color-scheme:dark){body{background:#0d1117}p{color:#a3a49e}a[href$="#gh-light-mode-only"]{display:none}a[href$="#gh-dark-mode-only"]{display:block}}@media(max-width:600px){main{margin:10px auto}}</style></head><body><main>\n'''
 preview=preview.replace('__PANEL_WIDTH__',str(PANEL_WIDTH))
 (ROOT/'preview.html').write_text(preview+readme+'</main></body></html>\n')

if __name__=='__main__':
 generate()
