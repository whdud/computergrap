import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch
plt.rcParams.update({'font.family':'WenQuanYi Zen Hei','svg.fonttype':'path','axes.unicode_minus':False,'font.size':6.5,'axes.linewidth':0.6})
def save(fig,name): fig.savefig(name,format='svg',bbox_inches='tight',pad_inches=0.02); plt.close(fig)

# outcode map
fig,ax=plt.subplots(figsize=(1.9,1.5)); ax.set_xlim(0,3); ax.set_ylim(0,3); ax.axis('off')
codes=[['1001','1000','1010'],['0001','0000','0010'],['0101','0100','0110']]
for r in range(3):
    for c in range(3):
        fc='#d8d8d8' if (r,c)==(1,1) else 'white'
        ax.add_patch(Rectangle((c,2-r),1,1,fc=fc,ec='k',lw=0.6)); ax.text(c+.5,2-r+.5,codes[r][c],ha='center',va='center',fontsize=7,weight='bold' if (r,c)==(1,1) else 'normal')
ax.text(1.5,3.12,'T=1 (y>ymax)',ha='center',fontsize=5.5); ax.text(1.5,-0.2,'B=1 (y<ymin)',ha='center',fontsize=5.5)
ax.text(-0.05,1.5,'L=1\n(x<xmin)',ha='right',va='center',fontsize=5.5); ax.text(3.05,1.5,'R=1\n(x>xmax)',ha='left',va='center',fontsize=5.5)
save(fig,'outcode.svg')

# bresenham midpoint
fig,ax=plt.subplots(figsize=(1.9,1.25)); ax.set_xlim(-.4,3.4); ax.set_ylim(-.5,1.7); ax.axis('off')
for x in range(4):
    for y in range(2): ax.plot(x,y,'o',color='#bbb',ms=3)
ax.plot([0,3],[0,1],'k-',lw=1)
ax.plot(0,0,'ko',ms=4); ax.plot(1,0,'o',color='#444',ms=4); ax.plot(1,1,'o',color='#444',ms=4); ax.plot(1,.5,'s',color='w',mec='k',ms=4)
ax.text(1.12,1.0,'A(NE)',fontsize=6); ax.text(1.12,-.3,'B(E)',fontsize=6); ax.text(1.12,.45,'M',fontsize=6)
ax.text(2.0,-.35,'M이 선 위(f<0)→E,\nM이 선 아래(f>0)→NE',fontsize=5.3,va='top')
save(fig,'mid.svg')

# vertex types
fig,axs=plt.subplots(1,3,figsize=(1.9,.8))
def sc(a,title):
    a.set_xlim(-1,1); a.set_ylim(-1,1); a.axis('off'); a.set_title(title,fontsize=6,pad=1)
a=axs[0]; sc(a,'V: 2번'); a.plot([-.8,0,.8],[.9,0,.9],'k-',lw=1.2); a.plot([-1,1],[0,0],'r--',lw=.8); a.plot(0,0,'ko',ms=3)
a=axs[1]; sc(a,'∧: 0번'); a.plot([-.8,0,.8],[-.9,0,-.9],'k-',lw=1.2); a.plot([-1,1],[0,0],'r--',lw=.8); a.plot(0,0,'ko',ms=3)
a=axs[2]; sc(a,'이음: 1번'); a.plot([-.6,0,.6],[-.9,0,.9],'k-',lw=1.2); a.plot([-1,1],[0,0],'r--',lw=.8); a.plot(0,0,'ko',ms=3)
save(fig,'vertex.svg')

# texture mapping
fig,axs=plt.subplots(1,2,figsize=(1.9,1.0))
a=axs[0]; a.set_xlim(-.15,1.15); a.set_ylim(-.15,1.15); a.set_aspect('equal'); a.axis('off'); a.set_title('텍스처 (s,t)',fontsize=6,pad=1)
for (x,y,c) in [(0,0,'#ccc'),(.5,0,'#eee'),(.5,.5,'#ccc'),(0,.5,'#eee')]: a.add_patch(Rectangle((x,y),.5,.5,fc=c,ec='k',lw=.5))
a.plot(.5,.5,'k*',ms=6); a.text(.52,.53,'(0.5,0.5)',fontsize=5); a.text(-.12,-.12,'(0,0)',fontsize=5); a.text(.78,1.03,'(1,1)',fontsize=5)
b=axs[1]; b.set_xlim(-1.15,1.15); b.set_ylim(-1.15,1.15); b.set_aspect('equal'); b.axis('off'); b.set_title('월드 (-10~10)',fontsize=6,pad=1)
b.add_patch(Rectangle((-1,-1),2,2,fc='#eee',ec='k',lw=.5)); b.plot(0,0,'k*',ms=6); b.text(.05,.05,'(0,0,0)',fontsize=5); b.text(-1.1,-1.35,'(-10,-10)',fontsize=5)
save(fig,'tex.svg')

# cylinder + sphere
fig,axs=plt.subplots(1,2,figsize=(1.9,1.05))
a=axs[0]; a.set_xlim(-1.4,1.4); a.set_ylim(-1.4,1.4); a.set_aspect('equal'); a.axis('off'); a.set_title('원통(위에서)',fontsize=6,pad=1)
a.add_patch(Circle((0,0),1,fill=False,lw=.8)); a.plot([-1.3,1.3],[0,0],'k-',lw=.4); a.plot([0,0],[-1.3,1.3],'k-',lw=.4)
th=np.linspace(0,np.pi/3,30); a.plot(.5*np.cos(th),.5*np.sin(th),'k-',lw=.8); a.plot([0,np.cos(np.pi/3)],[0,np.sin(np.pi/3)],'k-',lw=.8); a.plot(np.cos(np.pi/3),np.sin(np.pi/3),'ko',ms=3)
a.text(.55,.1,'u',fontsize=6); a.text(1.1,-.2,'x',fontsize=5); a.text(.05,1.15,'y',fontsize=5)
b=axs[1]; b.set_xlim(-1.4,1.4); b.set_ylim(-1.4,1.4); b.set_aspect('equal'); b.axis('off'); b.set_title('구(옆에서)',fontsize=6,pad=1)
b.add_patch(Circle((0,0),1,fill=False,lw=.8)); b.plot([0,0],[-1.3,1.3],'k-',lw=.4); b.plot([-1.3,1.3],[0,0],'k-',lw=.4)
P=(np.sin(np.pi/3),np.cos(np.pi/3)); b.plot([0,P[0]],[0,P[1]],'k-',lw=.8); b.plot(*P,'ko',ms=3)
th=np.linspace(np.pi/2-np.pi/3+np.pi/2-np.pi/2, np.pi/2, 2)
t2=np.linspace(np.pi/2,np.pi/2-np.pi/3,30); b.plot(.45*np.cos(t2),.45*np.sin(t2),'k-',lw=.8)
b.text(.12,.6,'v',fontsize=6); b.text(.05,1.15,'z',fontsize=5); b.text(1.1,-.2,'xy',fontsize=5)
save(fig,'cylsph.svg')

# bspline basis
def g2(t):
    t=np.asarray(t,float); return np.where((t>=0)&(t<1),.5*t**2,np.where((t>=1)&(t<2),.75-(t-1.5)**2,np.where((t>=2)&(t<=3),.5*(3-t)**2,0)))
def g3(t):
    t=np.asarray(t,float)
    return np.where((t>=0)&(t<1),t**3/6,np.where((t>=1)&(t<2),(3*(2-t)**3-6*(2-t)**2+4)/6,np.where((t>=2)&(t<3),(3*(t-2)**3-6*(t-2)**2+4)/6,np.where((t>=3)&(t<=4),(4-t)**3/6,0))))
fig,axs=plt.subplots(1,2,figsize=(1.95,.95))
t=np.linspace(0,9,600); a=axs[0]
for k in range(7): a.plot(t,g2(t-k),lw=.6,color=plt.cm.gray(.15+.1*k))
a.axvspan(2,7,color='#ddd',alpha=.6); a.set_ylim(0,.8); a.set_title('2차 g(t-k), t∈[2,7]',fontsize=5.5,pad=1); a.tick_params(labelsize=4.5,length=1.5)
b=axs[1]; t=np.linspace(0,4,200); b.plot(t,g3(t),'k-',lw=.8)
for x,y,l in [(1,1/6,'1/6'),(2,4/6,'4/6'),(3,1/6,'1/6')]: b.plot(x,y,'ko',ms=2.5); b.text(x+.05,y+.04,l,fontsize=5)
b.set_title('3차 g(t), support [0,4]',fontsize=5.5,pad=1); b.tick_params(labelsize=4.5,length=1.5); b.set_ylim(0,.8)
save(fig,'bspline.svg')

# phong vectors
fig,ax=plt.subplots(figsize=(1.9,1.1)); ax.set_xlim(-1.5,1.5); ax.set_ylim(-.1,1.5); ax.set_aspect('equal'); ax.axis('off')
ax.plot([-1.4,1.4],[0,0],'k-',lw=1)
def arr(p,q,l,off=(0,0)):
    ax.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='->',lw=.8)); ax.text(q[0]+off[0],q[1]+off[1],l,fontsize=6.5,weight='bold')
th=np.radians(40)
arr((0,0),(0,1.2),'N',(.04,.02)); arr((0,0),(-1.2*np.sin(th),1.2*np.cos(th)),'L',(-.2,.0)); arr((0,0),(1.2*np.sin(th),1.2*np.cos(th)),'R',(.03,.0))
ph=np.radians(20); a=np.radians(40)+ph
arr((0,0),(1.1*np.sin(a),1.1*np.cos(a)),'V',(.03,0))
t1=np.linspace(np.pi/2-th,np.pi/2,20); ax.plot(.5*np.cos(np.pi-t1),.5*np.sin(np.pi-t1),'k-',lw=.5)
ax.text(-.38,.58,'θ',fontsize=6); ax.text(.45,.58,'φ',fontsize=6)
save(fig,'phong.svg')

# bezier quadratic
fig,ax=plt.subplots(figsize=(1.95,1.0)); ax.set_xlim(-.3,5.5); ax.set_ylim(-1.5,2.5); ax.axis('off')
P=np.array([[0,-1],[1,2],[5,-1]]); ax.plot(P[:,0],P[:,1],'--',color='#777',lw=.7)
u=np.linspace(0,1,100); ax.plot(2*u+3*u**2,-1+6*u-6*u**2,'k-',lw=1.2)
for p,l in zip(P,['P0','P1','P2']): ax.plot(*p,'ko',ms=3); ax.text(p[0]+.1,p[1]+.1,l,fontsize=6)
a=(.5,.5); b=(3,.5); c=(1.75,.5)
ax.plot([a[0],b[0]],[a[1],b[1]],'-',color='#444',lw=.6); 
for p,l in [(a,'a'),(b,'b'),(c,'c')]: ax.plot(*p,'s',color='w',mec='k',ms=3); ax.text(p[0]-.1,p[1]+.18,l,fontsize=6)
ax.text(0.2,-1.45,'u=0.5: a=중점(P0P1), b=중점(P1P2), c=중점(ab)',fontsize=5.2)
save(fig,'bez.svg')
print('ok')
