from pathlib import Path
import math, csv, sys, html
root=Path(sys.argv[1]); docs=root/'docs'
def svg_start(title):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 330" role="img"><title>{title}</title><rect width="960" height="330" fill="#f8f9fa"/><g font-family="Arial, sans-serif" fill="#24323c">']
def txt(x,y,t,size=16,fill='#24323c',weight='normal'):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{html.escape(t)}</text>'
def line(x,y,X,Y,col='#8d9ba3',w=1,dash=''):
 return f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{col}" stroke-width="{w}" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def arrow(x,y,X,Y,col):
 a=math.atan2(Y-y,X-x); return line(x,y,X,Y,col,2.5)+line(X,Y,X-10*math.cos(a-.5),Y-10*math.sin(a-.5),col,2.5)+line(X,Y,X-10*math.cos(a+.5),Y-10*math.sin(a+.5),col,2.5)
def panel(x,w): return f'<rect x="{x}" y="18" width="{w}" height="294" rx="3" fill="white" stroke="#c8cfd3"/>'
def circle(x,y,r=3,col='#24323c'):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
blue='#236d95'; red='#a34b35'
if root.name=='principal-curvature-engine':
 a=svg_start('Skewed parameter axes versus physical principal directions at the saddle origin');a += [panel(18,450),panel(488,454),txt(36,49,'01   Input parameter basis',19,weight='bold'),txt(506,49,'02   Principal basis returned by Java',19,weight='bold')]
 for ox,oy,step in [(121,244,43),(639,218,86)]:
  for i in range(-2,6):
   x=ox+i*step; y=oy-i*step
   if ox-65 <= x <= ox+190: a.append(line(x,75,x,260,'#e4e8eb'))
   if 75 <= y <= 260: a.append(line(ox-65,y,ox+190,y,'#e4e8eb'))
 a += [arrow(121,244,164,244,blue),arrow(121,244,207,115,red),circle(121,244),txt(170,239,'Xu = (1, 0, 0)',14,blue),txt(217,112,'Xv = (2, 3, 0)',14,red),txt(36,290,'Xu · Xv = 2  |  not perpendicular',16),arrow(639,218,725,218,blue),arrow(639,218,639,132,red),circle(639,218),txt(730,222,'d1  (+1)',15,blue),txt(649,125,'d2  (−1)',15,red),line(655,218,655,202,blue,1.3),line(655,202,639,202,blue,1.3),txt(506,290,'d1 · d2 = 0  |  physical tangent plane',16)]
else:
 # Plan view of the inflection based on exported center points and B vectors.
 rows=list(csv.DictReader((root/'examples/inflection/frames.csv').open()));a=svg_start('Transported frame across an inflection');a += [panel(18,450),panel(488,454),txt(36,49,'01   Curvature changes sign',19,weight='bold'),txt(506,49,'02   The transported axis stays continuous',19,weight='bold')]
 for ox in [240,712]:
  oy=168;s=45
  a += [line(ox-185,oy,ox+185,oy,'#dce2e6'),line(ox,oy-108,ox,oy+108,'#dce2e6',1,'4 4')]
  pts=[(ox+s*float(r['x']),oy-s*float(r['y'])) for r in rows]
  a.append('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'" fill="none" stroke="#24323c" stroke-width="2"/>')
  for i in [15,35,43,57,65,85]:
   r=rows[i];x,y=pts[i];tx,ty=float(r['tx']),float(r['ty']);bx,by=float(r['bx']),float(r['by']);
   if ox==240:
    sign=1 if float(r['x'])>0 else -1;dx,dy=-ty*sign,tx*sign;col=red
   else:dx,dy=bx,by;col=blue
   a += [arrow(x,y,x+25*dx,y-25*dy,col),circle(x,y,2.5)]
  a.append(circle(*pts[50],4,red))
 a += [txt(36,290,'Frenet normal is undefined at the center.',15),txt(506,290,'B axes from frames.csv; N is out of plane.',15)]
a.append('</g></svg>');(docs/'implementation-detail.svg').write_text(''.join(a))
