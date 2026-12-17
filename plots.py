"""Run after model.py with matplotlib and numpy."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch
from model import V,R
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'axes.titleweight':'bold','axes.titlesize':11,'axes.axisbelow':True})
blue,red,green='#065990','#c34b15','#007564'
p=1/(2*R-V); k=1.8
def save(n):
 plt.savefig('image%d.png'%n,dpi=320)
 plt.close()
def lines(ax,x,y,loc):
 for eta,c,s in zip([0,.5,1],loc,['-','--','-.']):ax.plot(x,y(eta),s,color=c,label=r'$\eta='+str(eta)+'$')
fig,(a,b)=plt.subplots(1,2,figsize=(8.5,713/320))
fig.subplots_adjust(left=.072,right=.983,bottom=.218,top=.88,wspace=.24)
x=np.linspace(1,3,201)
lines(a,x,lambda e:.3*x**(e-1),[blue,red,green])
a.set(xlim=(1,3),ylim=(.09,.38),ylabel='Audit probability',xlabel='AI productivity multiplier, $A$')
a.set_title('A   Uniform coverage at universal $V$',loc='left')
a.axhline(p,ls=':',c='0.3')
a.text(2.17,p+.009,'$p^* ≈ 0.247$')
a.legend(ncol=3,loc='upper right',frameon=False,handlelength=1.5,columnspacing=.9,fontsize=9,borderpad=0)
x=np.linspace(0,5,301)
b.plot(x,8/(2*R-V*2**(-x)),c=blue,lw=1.9)
b.axhline(4/R,c='.3',ls=':')
b.axhline(k,c=red,ls='--')
b.set(xlim=(0,5),ylim=(1.65,2),ylabel='Audits per researcher',xlabel='Audit progressivity, $γ$')
b.set_title('B   Minimum capacity at pooling',loc='left')
b.scatter([np.log2(k*V/(2*k*R-8))],[k],c=red,zorder=4)
b.text(1.23,1.822,'$γ^* ≈ 1.0807$');b.text(3.5,1.822,'$k = 1.80$',color=red)
for ax in (a,b):ax.grid(alpha=.12)
save(1)
fig,axes=plt.subplots(1,3,figsize=(2887/320,1196/320))
fig.subplots_adjust(left=.068,right=.99,bottom=.274,top=.875,wspace=.12)
teal,brown='#227875','#bc7350'
for ax,g,title in zip(axes,[0,2,4],['A   Uniform','B   Moderate','C   Strong']):
 data=np.loadtxt('grid%d.csv'%g,delimiter=',')
 assert np.all(data)
 ax.imshow(data,extent=(0,1,0,1),origin='lower',interpolation='nearest',cmap=mpl.colors.ListedColormap([brown,teal]),vmin=-1,vmax=1,aspect='auto')
 ax.set_title(title+'  ($γ = %d$)\n'%g+('%g'%(100*(data==1).mean()))+'% reach $V$')
 ax.set_xticks([0,.5,1],['0','0.5','1']);ax.set_yticks([0,.5,1],['0','0.5','1'] if not g else [])
 for sp in ax.spines.values():sp.set_visible(True);sp.set_color('.25')
axes[0].set_ylabel('High productivity, $x_H$')
t=.9/p-3
axes[0].plot([0,t],[t/2,0],'w--',lw=1.8)
axes[1].set_xlabel('Low productivity, $x_L$',labelpad=10)
_,x,y=np.loadtxt('path.csv',delimiter=',').T
ax=axes[1];yellow='#ffe28a'
ax.plot(x,y,c=yellow,lw=2.5);ax.scatter([.5],[.5],s=36,c='#142e48',edgecolor='white',zorder=5)
for j in [30,500]:
 ax.annotate('',(x[j+6],y[j+6]),(x[j],y[j]),arrowprops=dict(arrowstyle='-|>',mutation_scale=14,lw=1.8,color=yellow,shrinkA=0,shrinkB=0))
fig.legend(handles=[Patch(color=teal,label='Universal high verification'),Patch(color=brown,label='Universal low verification')],ncol=2,loc='lower center',frameon=False)
save(2)
fig,(a,b)=plt.subplots(1,2,figsize=(2677/320,784/320))
fig.subplots_adjust(left=.083,right=.985,bottom=.23,top=.83,wspace=.33)
navy='#133950'
q=np.linspace(.4,1,501);h=(8.96085*q-5.65041)/2.39292
a.fill_between(q,h,2,color='#d7eeea');a.fill_between(q,-2,h,color='#f6e2d6');a.plot(q,h,c=navy,lw=2)
a.scatter([5.65041/8.96085,1],[0,h[-1]],c=navy,s=20,clip_on=False)
a.set(xlim=(.4,1),ylim=(0,2),ylabel='Harm per error, $H$',xlabel='Relative value of valid papers, $q$')
a.set_title('A   Which outcome is preferable?',loc='left',color=navy)
a.text(.44,1.47,'High verification',c=green,weight='bold');a.text(.80,.21,'Low verification',c=red,fontsize=9)
for pos,xy,t in [((.48,.3),(.63057,0),'0.6306'),((.83,1.65),(1,h[-1]),'1.3834')]:a.annotate(t,xy,pos,color=navy,arrowprops={'arrowstyle':'-','color':navy})
x=np.linspace(1,2,201);lines(b,x,lambda e:(3.3+.01044*x**(e-1))/(2.7-.30708*x**(e-1)),[green,red,navy])
b.set(xlim=(1,2),ylim=(1.28,1.415),ylabel='Break-even harm, $H^*$',xlabel='AI productivity multiplier, $A$')
b.set_title('B   How does growth affect H*?',loc='left',color=navy)
b.set_xticks(np.linspace(1,2,5))
for e,Y,c in [(0,1.312,green),(.5,1.35,red),(1,1.39,navy)]:b.text(1.98,Y,'$η = %s$'%e,c=c,ha='right')
save(3)
