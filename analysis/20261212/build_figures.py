from pathlib import Path
from statistics import mean
import csv,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import font_manager
p=Path(__file__).resolve().parent
out=p/'images'
out.mkdir(exist_ok=True)
font=next(f for f in ['Microsoft YaHei','Noto Sans CJK SC','SimHei','PingFang SC'] if f in {a.name for a in font_manager.fontManager.ttflist})
ink='#173349'
green='#087D70'
red='#CF4B2C'
blue='#2D62B1'
plt.rcParams.update({'font.family':[font,'DejaVu Sans'],'font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.unicode_minus':False,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':'#97AABC'})
rows=list(csv.DictReader((p/'scores.csv').open(encoding='utf-8-sig')))
closed=[r for r in rows if r['group']=='closed']
assert len(closed)==44 and len(rows)==50
score=lambda r:float(r['score'])
time=lambda r:min(60,float(r['seconds'])/60)
base=json.loads((p/'baseline.json').read_text())
q=lambda r:np.array([float(r['Q%02d'%i]) for i in range(1,22)])
assert all(sum(q(r))==score(r) for r in rows)
def save(name):
 for ext in ['pdf','png','jpg']:
  fig.savefig(out/(name+'.'+ext),dpi=240,bbox_inches='tight',pad_inches=.16,facecolor='white')
 plt.close(fig)
def head(title,note):
 ax.text(0,1.16,title,transform=ax.transAxes,fontsize=17,weight='bold')
 ax.text(0,1.07,note,transform=ax.transAxes,fontsize=10,color='#48657B')
fig,ax=plt.subplots(figsize=(11,5.2))
ax.axhspan(88,100,color='#EAF6F2')
ax.axhline(72.8,ls=':',c='#A96E27')
ax.text(59.8,74,'玩家均分 72.8',ha='right',color='#95632B',fontsize=9)
ax.grid(alpha=.14)
ax.set(xlim=(0,62),ylim=(9,107),xlabel='全场用时（分钟）',ylabel='修订得分 / 100')
series={'GPT-6.3 Astra':red,'GPT-6.2 Astra':ink,'Gemini 4 Hydrogen':green,'Gemini 4 Neon':blue,'DeepSeek v4.1 Flash 1017':'#7454A3'}
order=['off','low','medium','high','extra','xhigh','max']
for model,col in series.items():
 a=sorted([r for r in closed if r['model']==model],key=lambda r:order.index(r['effort'].lower()))
 ax.plot(list(map(time,a)),list(map(score,a)),color=col,marker='o',ms=5,label=model.replace(' 1017',''),lw=1.6,zorder=4)
for r in closed:
 if r['model'] not in series:ax.scatter(time(r),score(r),color='#708699',marker='D' if r['submitted']!='21' else 'o',s=26)
for group,col,marker,label in [('player','#D99728','s','玩家最高 97.5'),('open','#9A365C','*','开卷 #138 · 100')]:
 r=max((r for r in rows if r['group']==group),key=score)
 ax.scatter(time(r),score(r),marker=marker,color=col,s=95,zorder=6)
 ax.text(time(r)+.9,score(r)+2,label,fontsize=9,color=col)
ax.text(6.9,102,'High 99',color=red,ha='center',weight='bold')
ax.legend(ncol=3,loc='lower center',bbox_to_anchor=(.5,-.36),frameon=False,fontsize=9)
head('HSR-MMAK-Bench V2   /   得分与全场用时','44 个闭卷配置    ·    彩线按思考档位连接五个系列，菱形代表未答满，超过时限按 60 分钟绘制    /    2026.12.12')
save('effort-collapse')
fig,ax=plt.subplots(figsize=(11,3.15))
groups=[['10 月首轮 · 18',base['oct28_rates']]]
for title,select in [('GPT-6.2 · 5',lambda r:r['model'].startswith('GPT-6.2') and r in closed),('Gemini 4 · 8',lambda r:r['model'].startswith('Gemini')),('GPT-6.3 · 4',lambda r:r['model'].startswith('GPT-6.3')),('玩家 · 5',lambda r:r['group']=='player')]:
 groups.append([title,np.mean([q(r) for r in rows if select(r)],axis=0)/base['maxima']])
mat=np.array([g[1] for g in groups])*100
assert list((mat==100).sum(1))[2:4]==[13,15]
ax.imshow(mat,aspect='auto',vmin=0,vmax=100,cmap=LinearSegmentedColormap.from_list('heat',['#F8E0CC','#F3F6F4','#93CCC0','#08675F']))
ax.set_xticks(range(21),['Q%02d'%i for i in range(1,22)],fontsize=9)
ax.set_yticks(range(5),[g[0] for g in groups])
for i in range(5):
 for j in range(21):ax.text(j,i,'%.0f'%mat[i,j],color='white' if mat[i,j]>82 else ink,ha='center',va='center',fontsize=9)
for j in range(20):ax.axvline(j+.5,c='white',lw=3 if j in (3,9,15) else .6)
for i in range(4):ax.axhline(i+.5,c='white')
for j,t in zip([1.5,6.5,12.5,18],['图片标注 / 34','音乐 / 6','图片综合 / 30','视频综合 / 30']):ax.text(j,-.8,t,ha='center',weight='bold')
ax.tick_params(length=0,pad=6)
for s in ax.spines.values():s.set_visible(False)
save('saturation-21q')
fig,ax=plt.subplots(figsize=(10.5,6))
vendors={'GPT':'OpenAI','Gemini':'Google','Claude':'Anthropic','HY':'腾讯','Seed':'字节跳动','Qwen':'通义千问','Kimi':'Kimi','DeepSeek':'DeepSeek','MiniMax':'MiniMax','MiMo':'小米'}
best=[(v,max([r for r in closed if r['model'].startswith(k)],key=score)) for k,v in vendors.items()]
for j,(v,r) in enumerate(sorted(best,key=lambda a:-score(a[1]))):
 y=9-j
 col=[red,green][j] if j<2 else '#476D8F'
 ax.barh(y,score(r),height=.53,color=col)
 ax.text(-2,y+.08,v,ha='right',weight='bold',fontsize=11)
 ax.text(-2,y-.25,r['model'].replace(' 1017','')+' '+r['effort'].replace('not_user_selectable',''),ha='right',fontsize=8,color='#577287')
 ax.text(score(r)+1,y,'%g'%score(r),va='center',weight='bold',color=col,fontsize=12)
 ax.text(score(r)+5,y,'%.1f min'%time(r) if r['submitted']=='21' else '已交 '+r['submitted']+'/21',va='center',fontsize=9)
ax.set(xlim=(0,115),yticks=[],xticks=range(0,101,20),xlabel='修订得分 / 100')
ax.grid(axis='x',alpha=.13)
ax.axvline(72.8,color='#9B7133',ls=':',lw=1)
head('HSR-MMAK-Bench V2   /   各厂商闭卷最高分','44 个配置，每家取最高一场    ·    虚线为玩家均分 72.8，玩家最高 97.5    /    2026.12.12')
save('vendor-peak')
fig,ax=plt.subplots(figsize=(10,3.5))
for i,r in enumerate([r for r in rows if r['id'] in ['76','159','160','162','163']]):
 l=0
 for k,(field,col,title) in enumerate(zip(['annotation','music','image','video'],[ink,red,blue,green],['标注','音乐','图片综合','视频综合'])):
  n=float(r[field]);ax.barh(4-i,n,left=l,height=.62,color=col,label=title if not i else None)
  ax.text(l+n/2,4-i,'%g'%n,ha='center',va='center',color='white',fontsize=9)
  l+=n
 ax.text(-1,4-i,r['model']+' '+r['effort'],ha='right',va='center')
 ax.text(101,4-i,'%g'%l,weight='bold',va='center')
 t=round(float(r['seconds']));ax.text(106,4-i,'%d:%02d'%(t//60,t%60),va='center')
ax.set(xlim=(0,115),yticks=[],xticks=[])
ax.axis('off')
ax.legend(ncol=4,loc='upper center',bbox_to_anchor=(.5,-.02),frameon=False)
head('Astra   /   同为 Max，新增的 4 分全部来自音乐','闭卷单场    ·    右侧为总分与全场用时（分:秒）    /    HSR-MMAK-Bench V2    2026.12.12')
save('astra-modules')
