"""Standalone figure generator for HSR-MMAK-Bench V2 (2026-12-22 revision)."""
from pathlib import Path
import csv
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

p = Path(__file__).resolve().parent
out = p / 'images'
out.mkdir(exist_ok=True)

font = next(
    f
    for f in ['Microsoft YaHei', 'Noto Sans CJK SC', 'SimHei', 'PingFang SC']
    if f in {a.name for a in font_manager.fontManager.ttflist}
)

ink = '#173349'
slate = '#476D8F'
muted = '#577287'
accent = '#6B4C9A'
accent_soft = '#A999C7'
teal = '#2A8478'
steel = '#3B6E9C'
terracotta = '#B8533A'
amber = '#A9742A'

plt.rcParams.update(
    {
        'font.family': [font, 'DejaVu Sans'],
        'font.size': 10,
        'pdf.fonttype': 42,
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.unicode_minus': False,
        'text.color': ink,
        'axes.labelcolor': ink,
        'xtick.color': ink,
        'ytick.color': ink,
        'axes.edgecolor': '#97AABC',
    }
)

rows = list(csv.DictReader((p / 'scores.csv').open(encoding='utf-8-sig')))
closed = [r for r in rows if r['group'] == 'closed']
assert len(closed) == 59 and len(rows) == 65

score = lambda r: float(r['score'])
time_min = lambda r: min(60.0, float(r['seconds']) / 60.0)
base = json.loads((p / 'baseline.json').read_text(encoding='utf-8'))
q_vec = lambda r: np.array([float(r[f'Q{i:02d}']) for i in range(1, 22)])
assert all(abs(sum(q_vec(r)) - score(r)) < 1e-6 for r in rows)


def save(fig, name: str) -> None:
    for ext in ('pdf', 'png', 'jpg'):
        fig.savefig(
            out / f'{name}.{ext}',
            dpi=240,
            bbox_inches='tight',
            pad_inches=0.16,
            facecolor='white',
        )
    plt.close(fig)


def head(ax, title: str, note: str, y1: float = 1.15, y2: float = 1.06) -> None:
    ax.text(0, y1, title, transform=ax.transAxes, fontsize=16.5, weight='bold')
    ax.text(0, y2, note, transform=ax.transAxes, fontsize=9.8, color='#48657B')


# 1. Vendor Peak (standalone figure)
fig, ax = plt.subplots(figsize=(10.8, 6.0))
vendors = {
    'GPT': 'OpenAI',
    'Gemini': 'Google',
    'Claude': 'Anthropic',
    'HY': '腾讯',
    'Seed': '字节跳动',
    'Qwen': '阿里巴巴',
    'Kimi': '月之暗面',
    'DeepSeek': 'DeepSeek',
    'MiniMax': 'MiniMax',
    'MiMo': '小米',
}
best = [(v, max([r for r in closed if r['model'].startswith(k)], key=score)) for k, v in vendors.items()]
for j, (v, r) in enumerate(sorted(best, key=lambda a: (-score(a[1]), time_min(a[1])))):
    y = 9 - j
    focus = v == 'Anthropic'
    col = accent if focus else slate
    ax.barh(y, score(r), height=0.54, color=col)
    ax.text(-2, y + 0.08, v, ha='right', weight='bold', fontsize=11, color=accent if focus else ink)
    subtitle = r['model'] + ' ' + r['effort'].replace('not_user_selectable', '')
    ax.text(-2, y - 0.25, subtitle.strip(), ha='right', fontsize=8.2, color=muted)
    ax.text(score(r) + 1.1, y, f'{score(r):g}', va='center', weight='bold', color=col, fontsize=12,bbox=dict(facecolor='white',edgecolor='none',pad=0.6))
    extra = f'{time_min(r):.1f} min' if r['submitted'] == '21' else f"{time_min(r):.1f} min · {r['submitted']}/21"
    ax.text(score(r) + 5.2, y, extra, va='center', fontsize=9, color=accent if focus else ink,bbox=dict(facecolor='white',edgecolor='none',pad=0.6))
ax.set(xlim=(0, 113), yticks=[], xticks=range(0, 101, 20), xlabel='修订得分 / 100')
ax.grid(axis='x', alpha=0.13)
ax.axvline(72.8, color=amber, ls=':', lw=1.1,zorder=0)
ax.text(73.6, 0.2, '玩家均分 72.8', color=amber, fontsize=9)
head(
    ax,
    'HSR-MMAK-Bench V2   /   各厂商闭卷最高分',
    'Anthropic 由 Opus 5.5 xhigh 的 81 分升至 Opus 5.6 medium 的 93 分（+12）    ·    其余九家持平    /    2026.12.22',
    y1=1.12,
    y2=1.045,
)
save(fig, 'vendor-peak')

# 2. Connect adjacent effort levels, including reversals in elapsed time.
fig,(ax,zoom)=plt.subplots(1,2,figsize=(12.4,5.45),gridspec_kw={"width_ratios":[2.6,1],"wspace":.19})
ax.set(xlim=(0,59),ylim=(66,102),xticks=range(0,60,5),yticks=range(70,101,5),
       xlabel='全场用时（分钟）',ylabel='修订得分 / 100')
ax.grid(alpha=.14)
players=[r for r in rows if r['group']=='player']
avg=np.mean(list(map(score,players)))
ax.axhline(avg,ls=':',lw=1.6,c=amber)
ax.text(58,avg+0.8,f'玩家均分 {avg:g}（5 人）',ha='right',color=amber,fontsize=10)
series=[
 ('Claude Opus 5.6',accent,'o','-',5),
 ('Claude Opus 5.5',steel,'s','--',2),
 ('Gemini Helium',teal,'D','-',4),
 ('GPT-6.3 Astra',terracotta,'v','-',4),
 ('Kimi K3.2 Flash',ink,'^','-',3),
 ('Gemini 4 Neon','#779B42','P','--',4)]
order=['标准','极致','off','none','low','medium','high','extra','extra high','xhigh','max']
for model,col,marker,style,count in series:
    group=sorted((r for r in closed if r['model']==model),key=lambda r:order.index(r['effort'].lower()))
    assert len(group)==count and len({r['effort'] for r in group})==count
    focus=model=='Claude Opus 5.6'
    ax.plot(list(map(time_min,group)),list(map(score,group)),marker=marker,ls=style,
            lw=2.5 if focus else 1.6,ms=8 if focus else 6.5,color=col,label=model,
            zorder=5 if focus else 3,mec='white',mew=.75)
    if focus:
        ax.annotate('max  86',(time_min(group[-1]),86),xytext=(4,-17),textcoords='offset points',weight='bold',color=col)
        first=group[:4]
        zoom.plot(list(map(time_min,first)),list(map(score,first)),'o-',color=accent,lw=2.1,ms=8,mec='white')
        zoom.set(xlim=(3.58,5.16),ylim=(91.5,93.45),xticks=[3.8,4.1,4.4,4.7,5],yticks=[92,93],xlabel='全场用时（分钟）')
        zoom.grid(alpha=.15)
        zoom.text(.5,.94,'Opus 5.6  ·  前四档放大',ha='center',transform=zoom.transAxes,color=accent,weight='bold')
        for r,dy in zip(first,[-20,18,-20,18]):
            zoom.annotate(f"{r['effort']}  {score(r):g}",(time_min(r),score(r)),xytext=(0,dy),textcoords='offset points',va='center',ha='center',fontsize=10,weight='bold',color=col)
ax.legend(ncol=3,loc='upper center',bbox_to_anchor=(.72,-.16),frameon=False,fontsize=10)
head(ax,'HSR-MMAK-Bench V2   /   得分与全场用时',
     '6 个系列，22 场闭卷测试    ·    各系列按思考档位从低到高连线，紫色为 Claude Opus 5.6    /    2026.12.22')
save(fig,'effort-collapse')

# 3. 21-Question Saturation Heatmap (six groups)
fig, ax = plt.subplots(figsize=(11.2, 4.1))
groups = []
for title, select in [
    ('Claude Opus 5.5 · 2', lambda r: r['model']=='Claude Opus 5.5'),
    ('Claude Opus 5.6 · 5', lambda r: r['model']=='Claude Opus 5.6'),
    ('GPT-6.3 Astra · 4', lambda r: r['model']=='GPT-6.3 Astra'),
    ('Gemini 4 Neon · 4', lambda r: r['model']=='Gemini 4 Neon'),
    ('Kimi K3.2 Flash · 3', lambda r: r['model'] == 'Kimi K3.2 Flash'),
    ('玩家 · 5', lambda r: r['group'] == 'player'),
]:
    groups.append([title, np.mean([q_vec(r) for r in rows if select(r)], axis=0) / base['maxima']])

mat = np.array([g[1] for g in groups]) * 100
ax.imshow(
    mat,
    aspect='auto',
    vmin=0,
    vmax=100,
    cmap=LinearSegmentedColormap.from_list('heat', ['#F5E2D0', '#F3F6F4', '#94C9BE', '#0F6B62']),
)
ax.set_xticks(range(21), [f'Q{i:02d}' for i in range(1, 22)], fontsize=9)
ax.set_yticks(range(len(groups)), [g[0] for g in groups], fontsize=9.8)
for i in range(len(groups)):
    for j in range(21):
        ax.text(
            j,
            i,
            f'{mat[i, j]:.0f}',
            color='white' if mat[i, j] > 82 else ink,
            ha='center',
            va='center',
            fontsize=10.5,
            weight='bold' if i == 1 else 'normal',
        )
for j in range(20):
    ax.axvline(j + 0.5, c='white', lw=3 if j in (3, 9, 15) else 0.6)
for i in range(len(groups) - 1):
    ax.axhline(i + 0.5, c='white', lw=1.8 if i == 1 else 0.9)
for j, t in zip([1.5, 6.5, 12.5, 18], ['图片标注 / 34', '音乐 / 6', '图片综合 / 30', '视频综合 / 30']):
    ax.text(j, -0.78, t, ha='center', weight='bold', fontsize=9.8)
ax.tick_params(length=0, pad=6)
for s in ax.spines.values():
    s.set_visible(False)
ax.text(0, 1.30, 'HSR-MMAK-Bench V2   /   21 题逐题平均得分率（%）', transform=ax.transAxes, fontsize=15.5, weight='bold')
ax.text(0, 1.17, 'Q09 的得分率    /    Opus 5.6 为 0%，Astra 为 50%，Neon 为 100%    ·    组名后为场数    /    2026.12.22', transform=ax.transAxes, fontsize=9.5, color='#48657B')
save(fig, 'saturation-21q')

# 4. Astra Module Breakdown (preserved for Section 3)
fig, ax = plt.subplots(figsize=(10.4, 3.5))
for i, r in enumerate([r for r in rows if r['id'] in ['76', '159', '160', '162', '163']]):
    l = 0.0
    for field, col, title in zip(
        ['annotation', 'music', 'image', 'video'],
        ['#264653', terracotta, steel, teal],
        ['标注 (/34)', '音乐 (/6)', '图片综合 (/30)', '视频综合 (/30)'],
    ):
        n = float(r[field])
        ax.barh(4 - i, n, left=l, height=0.62, color=col, label=title if not i else None)
        ax.text(l + n / 2, 4 - i, f'{n:g}', ha='center', va='center', color='white', fontsize=9, weight='bold')
        l += n
    ax.text(-1.2, 4 - i, r['model'] + ' ' + r['effort'], ha='right', va='center')
    ax.text(101.2, 4 - i, f'{l:g}', weight='bold', va='center')
    t = round(float(r['seconds']))
    ax.text(106.2, 4 - i, f'{t // 60}分{t % 60:02d}秒', va='center', color='#48657B')
ax.set(xlim=(0, 122), yticks=[], xticks=[])
ax.axis('off')
ax.legend(ncol=4, loc='upper center', bbox_to_anchor=(0.48, -0.02), frameon=False)
head(
    ax,
    'Astra   /   同为 Max，新增的 4 分全部来自音乐',
    '闭卷单场    ·    右侧为总分与全场用时    /    HSR-MMAK-Bench V2    2026.12.12',
    y1=1.16,
    y2=1.07,
)
save(fig, 'astra-modules')

# 5. DeepSeek 1017 vs 1214 Module Breakdown
fig, ax = plt.subplots(figsize=(10.8, 4.6))
ds_ids = ['AI08', 'P0037-A0097', 'P0038-A0098', 'AI07', '168', '169', '170']
by_id = {r['id']: r for r in rows}
ds_list = [by_id[i] for i in ds_ids]
n_rows = len(ds_list)

for i, r in enumerate(ds_list):
    y = n_rows - 1 - i
    if i >= 4:
        y -= 0.35
    left = 0.0
    for field, col, title in zip(
        ['annotation', 'music', 'image', 'video'],
        ['#264653', terracotta, steel, teal],
        ['标注 (/34)', '音乐 (/6)', '图片综合 (/30)', '视频综合 (/30)'],
    ):
        val = float(r[field])
        ax.barh(y, val, left=left, height=0.60, color=col, label=title if i == 0 else None)
        if val >= 2.0:
            ax.text(left + val / 2, y, f'{val:g}', ha='center', va='center', color='white', fontsize=9, weight='bold')
        elif val > 0:
            ax.text(left + val / 2, y, f'{val:g}', ha='center', va='center', color='white', fontsize=7.5)
        left += val
    ver = '1214' if '1214' in r['model'] else '1017'
    eff = r['effort']
    label = f'DeepSeek 4.1 Flash {ver}  {eff}'
    ax.text(-1.2, y, label, ha='right', va='center', fontsize=9.8, weight='bold' if ver == '1214' else 'normal', color=ink)
    ax.text(left + 1.4, y, f'{left:g}', weight='bold', va='center', fontsize=10.5, color=ink)
    t = round(float(r['seconds']))
    ax.text(left + 6.0, y, f'{t // 60}分{t % 60:02d}秒', va='center', fontsize=9.2, color='#48657B')

ax.axhline(2.32, color='#CBD6DF', ls='--', lw=1)
ax.set(xlim=(0, 92), ylim=(-0.9, n_rows - 0.3), yticks=[], xticks=[])
ax.axis('off')
ax.legend(ncol=4, loc='upper center', bbox_to_anchor=(0.45, -0.02), frameon=False, fontsize=9.5)
head(
    ax,
    'DeepSeek v4.1 Flash   /   1017 → 1214 各档四模块对照',
    '闭卷单场    ·    1214 Low 达 69 分（14分51秒），拉平档位曲线；High 视频满分 30 但图片综合失分    /    2026.12.14',
    y1=1.13,
    y2=1.05,
)
save(fig, 'deepseek-modules')

# 6. All comparable settings for the predecessor and both matching 93-point runs.
fig,ax=plt.subplots(figsize=(12.2,8.25))
ax.set(xlim=(0,121),ylim=(-.65,17.35))
ax.axis('off')
head(ax,'HSR-MMAK-Bench V2   /   Claude Opus 5.6 与同分配置的四模块对照',
     '加框的三场均为 93 分，21 题逐题得分相同，均错 Q07、Q09、Q16    ·    用时分别为 4.1、9.8、26.6 分钟    /    2026.12.22',1.07,1.02)
for x,l in zip([1,26,44,59,73,87,100,114],['模型','思考档位','标注 / 34','音乐 / 6','图片 / 30','视频 / 30','总分','分钟']):
 ax.text(x,16.8,l,ha='left' if x<40 else 'center',va='center',fontsize=10,color=muted)
fields=['annotation','music','image','video','score','seconds']
avg={f:np.mean([float(r[f]) for r in players]) for f in fields}
matched=['183','162','177']
assert all(np.array_equal(q_vec(by_id[k]),q_vec(by_id['183'])) and score(by_id[k])==93 for k in matched)
from matplotlib.patches import Rectangle
for i,k in enumerate(['182','183','184','185','186','P0033-A0091','P0034-A0093','159','160','162','163','174','175','176','177','player']):
 y=15.8-i-.25*sum(i>=j for j in [5,7,11,15])
 r=avg if k=='player' else by_id[k]
 col=accent if i<5 else steel if i<7 else terracotta if i<11 else teal if i<15 else amber
 ax.axhspan(y-.45,y+.45,color=col,alpha=.12 if k in matched else .045,lw=0)
 if k in matched:ax.add_patch(Rectangle((.1,y-.45),120.7,.9,edgecolor=col,facecolor='none',lw=1.1))
 if i in [0,5,7,11,15]:ax.text(1,y,r.get('model','人类玩家 · 5'),va='center',color=col,weight='bold',fontsize=10)
 ax.text(26,y,r.get('effort','均值'),va='center',fontsize=10,weight='bold' if k in matched else 'normal')
 for x,f,m in zip([44,59,73,87,100,114],fields,[34,6,30,30,100,60]):
  v=float(r[f])/(60 if f=='seconds' else 1)
  if x<100:
   ax.plot([x-5,x+5],[y-.29]*2,c='#DFE5EA',lw=2.5)
   ax.plot([x-5,x-5+10*v/m],[y-.29]*2,c=col,lw=2.5)
  ax.text(x,y+.06 if x<100 else y,f'{v:.1f}' if x==114 else f'{v:g}',ha='center',va='center',fontsize=11,weight='bold' if x==100 or k in matched else 'normal',color=col if x==100 or k in matched else ink)
save(fig,'claude-modules')

