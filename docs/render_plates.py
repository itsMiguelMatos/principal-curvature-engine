from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.ticker import LogLocator
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
PAPER='#f5f1e7'; INK='#202b31'; MUTED='#637078'; BLUE='#235b73'; RED='#a34b35'; GOLD='#bd8a39'; LINE='#c5c5b9'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':LINE,'figure.facecolor':PAPER,'axes.facecolor':PAPER,'svg.fonttype':'path','svg.hashsalt':'geometry-study-v2'})
def csv(p): return np.genfromtxt(p,delimiter=',',names=True,dtype=None,encoding='utf8')
def vec(d,keys):return np.column_stack([d[k] for k in keys])
def plate(title,subtitle,number):
 f=plt.figure(figsize=(12,6.35),facecolor=PAPER);f.text(.055,.935,'GEOMETRY NOTEBOOK     /     MIGUEL MATOS',family='monospace',fontsize=10,color=MUTED);f.text(.95,.935,number,ha='right',family='monospace',fontsize=10,color=MUTED);f.text(.055,.845,title,fontsize=27,fontweight='medium',family='DejaVu Serif');f.text(.057,.797,subtitle,fontsize=10,color=MUTED);f.add_artist(plt.Line2D([.055,.945],[.775,.775],transform=f.transFigure,color=LINE,lw=.8));return f
def axes(f,rect):return f.add_axes(rect)
def project(points,az=-58,el=24):
 a,e=np.radians([az,el]);right=np.array([-np.sin(a),np.cos(a),0]);up=np.array([-np.cos(a)*np.sin(e),-np.sin(a)*np.sin(e),np.cos(e)]);return np.asarray(points)@np.stack([right,up],axis=1)
def clean(ax):ax.set_aspect('equal');ax.axis('off')
def draw_vec(ax,point,v,length,label,color,az=-58,el=24,offset=(0,0)):
 p,q=project([point,point+length*v],az,el);ax.annotate('',xy=q,xytext=p,arrowprops={'arrowstyle':'-|>','color':color,'lw':1.8,'shrinkA':0,'shrinkB':0});ax.text(*(q+np.array(offset)),label,color=color,fontsize=11,fontweight='bold')
def footer(f,text): f.text(.055,.035,text,fontsize=9,color=MUTED,family='monospace')
def save(f,name):
 f.savefig(root/'docs'/f'{name}.svg',facecolor=PAPER,metadata={'Date':None});plt.close(f)
def surface():
 d=csv(root/'examples/saddle/curvature.csv');n=int(np.sqrt(len(d)));p=vec(d,['x','y','z']).reshape(n,n,3);i=np.argmin(np.linalg.norm(p.reshape(-1,3),axis=1));r=d[i];q=p.reshape(-1,3)[i];d1=np.array([r[k] for k in ['d1x','d1y','d1z']]);d2=np.array([r[k] for k in ['d2x','d2y','d2z']]);normal=np.array([r[k] for k in ['nx','ny','nz']]);
 f=plate('Two directions, one surface.','A local section through the saddle at the origin. The axes are orthogonal in 3D, not in the drawing.','PCE / 01');a=axes(f,[.04,.15,.55,.60]);clean(a)
 for j in range(0,n,4):
  for line in [p[j],p[:,j]]: a.plot(*project(line).T,color=BLUE,alpha=.37,lw=.8)
 a.plot(*project(p[n//2]).T,color=RED,lw=2.4);a.plot(*project(p[:,n//2]).T,color=BLUE,lw=2.4)
 draw_vec(a,q,d1,1.45,'d₁',BLUE,offset=(.04,-.07));draw_vec(a,q,d2,1.45,'d₂',RED,offset=(.03,.04));draw_vec(a,q,normal,1.7,'n',INK,offset=(.04,.03));a.scatter(*project([q]).T,c=INK,s=17,zorder=8);a.autoscale();a.margins(.1)
 b=axes(f,[.65,.25,.285,.43]);ang=np.linspace(0,180,361);k=r['k1']*np.cos(np.deg2rad(ang))**2+r['k2']*np.sin(np.deg2rad(ang))**2;b.plot(ang,k,color=INK,lw=2);b.fill_between(ang,0,k,where=k>=0,color=BLUE,alpha=.15);b.fill_between(ang,0,k,where=k<=0,color=RED,alpha=.16);b.axhline(0,color=MUTED,lw=.7);b.set(xticks=[0,45,90,135,180],xticklabels=['0°','45°','90°','135°','180°'],yticks=[-1,0,1],xlabel='Angle from first principal direction',ylabel='Normal curvature');b.spines[['top','right']].set_visible(False);b.grid(axis='x',color=LINE,alpha=.45,lw=.6);f.text(.65,.716,'EULER SECTION',family='monospace',color=MUTED,fontsize=10);f.text(.65,.105,'+1 and −1 along the principal axes.\nZero at 45° and 135°.',fontsize=11);footer(f,'SOURCE: examples/saddle/curvature.csv   |   41 × 41 samples   |   signed normal curvature');save(f,'plate-01-saddle')
 d=csv(root/'examples/torus/curvature.csv');n=int(np.sqrt(len(d)));p=vec(d,['x','y','z']).reshape(n,n,3);k=d['K'].reshape(n,n);f=plate('Where a torus changes sign.','The same exported field shown as a projected surface and as a map in parameter space.','PCE / 02');a=axes(f,[.05,.16,.50,.56]);clean(a);cmap=LinearSegmentedColormap.from_list('curvature',[RED,PAPER,BLUE]);norm=TwoSlopeNorm(vmin=-.5,vcenter=0,vmax=.25);az=-55;el=38;verts=[];vals=[];depth=[];view=np.array([np.cos(np.radians(az))*np.cos(np.radians(el)),np.sin(np.radians(az))*np.cos(np.radians(el)),np.sin(np.radians(el))]);
 for i in range(n-1):
  for j in range(n-1):
   v=np.array([p[i,j],p[i+1,j],p[i+1,j+1],p[i,j+1]]);verts.append(project(v,az,el));vals.append(np.mean(k[i:i+2,j:j+2]));depth.append(v.mean(axis=0)@view)
 order=np.argsort(depth);coll=PolyCollection([verts[i] for i in order],facecolors=cmap(norm(np.array(vals)[order])),edgecolors=INK,linewidths=.12);a.add_collection(coll);a.autoscale();a.margins(.06)
 b=axes(f,[.61,.28,.31,.36]);u=d['u'].reshape(n,n);v=d['v'].reshape(n,n);m=b.pcolormesh(u,v,k,cmap=cmap,norm=norm,shading='auto');b.contour(u,v,k,levels=[0],colors=INK,linewidths=1.4);b.set(xlabel='u (azimuth)',ylabel='v (section angle)',xticks=[0,np.pi,2*np.pi],xticklabels=['0','π','2π'],yticks=[0,np.pi/2,np.pi,3*np.pi/2,2*np.pi],yticklabels=['0','π/2','π','3π/2','2π']);f.text(.61,.69,'PARAMETER DOMAIN',fontsize=10,family='monospace',color=MUTED);cb=f.colorbar(m,cax=axes(f,[.61,.16,.31,.026]),orientation='horizontal',ticks=[-.5,0,.25]);cb.set_label('Gaussian curvature K');footer(f,'SOURCE: examples/torus/curvature.csv   |   black lines: K = 0   |   R = 3, r = 1');save(f,'plate-02-torus')
 d=csv(root/'docs/finite-difference-study.csv');f=plate('A smaller step is not always better.','Numerical derivatives of a radius-2 sphere, evaluated at (u,v) = (0.4, 0.3).','PCE / 03');a=axes(f,[.105,.20,.62,.49]);a.loglog(d['step'],d['max_error'],'o-',lw=1.6,ms=5,color=BLUE);a.invert_xaxis();a.grid(which='major',alpha=.55,color=LINE);a.set(xlabel='Finite-difference step h (decreasing →)',ylabel='Maximum absolute principal-curvature error');a.spines[['top','right']].set_visible(False);i=np.argmin(d['max_error']);a.scatter(d['step'][i],d['max_error'][i],s=70,facecolors=PAPER,edgecolors=RED,zorder=5);f.text(.78,.60,'BEST SAMPLED STEP',family='monospace',color=MUTED,fontsize=10);f.text(.78,.53,f'{d["step"][i]:.0e}',fontsize=23,family='DejaVu Serif');f.text(.78,.45,f'Error {d["max_error"][i]:.2e}',color=RED,fontsize=11);f.text(.78,.33,'Truncation dominates\nat larger steps;\nsubtraction cancellation\ndominates at tiny steps.',fontsize=10,linespacing=1.5);footer(f,'SOURCE: docs/finite-difference-study.csv   |   13 actual Java evaluations');save(f,'plate-03-step')

surface()
