import json,sys,math
P='https://videos.pexels.com/video-files/'
# code: (path, usable length in s)
C=dict(H1=('32536717/13875633_1920_1080_24fps',11),H3=('4196251/4196251-hd_1920_1080_24fps',11),H4=('8553241/8553241-hd_1920_1080_30fps',10),
F1=('13666555/13666555-hd_1920_1080_30fps',11),F2=('13669098/13669098-hd_1920_1080_30fps',21),T1=('31866922/13574357_1920_1080_25fps',11),
R1=('4919967/4919967-hd_2048_1080_25fps',10),C2=('35011738/14832031_1920_1080_30fps',15),C3=('12269988/12269988-hd_1920_1080_30fps',71),
M1=('8479058/8479058-hd_1920_1080_25fps',11),M3=('6266262/6266262-hd_1920_1080_25fps',10),M4=('5466777/5466777-hd_1920_1080_25fps',10),
Y1=('27856090/12244503_1920_1080_30fps',8),Y2=('27856164/12244524_1920_1080_30fps',9),Y3=('30658365/13119836_1920_1080_30fps',11),
N1=('32530400/13872690_1920_1080_30fps',19),N2=('17471974/17471974-hd_1920_1080_30fps',13),N3=('27535375/12162261_1920_1080_30fps',11),
N4=('37957191/16105990_1920_1080_30fps',33),N5=('34289803/14526886_1920_1080_25fps',30),N6=('4196229/4196229-hd_1920_1080_24fps',33),
N7=('20523603/20523603-hd_1920_1080_25fps',35),N8=('11265861/11265861-hd_1920_1080_25fps',14),N9=('37496657/15885375_1920_1080_60fps',8),
B1=('37432153/15853770_1920_1080_25fps',8),B2=('37447697/15860177_1920_1080_60fps',15),B3=('40652552/17368032_1920_1080_24fps',7),B4=('7199576/7199576-hd_1920_1080_25fps',9),
S1=('39238831/16698708_1920_1080_25fps',102),S2=('39221952/16690553_1920_1080_25fps',13),S3=('39238830/16698700_1920_1080_25fps',77),S4=('4121743/4121743-hd_1920_1080_25fps',28),
K1=('17899033/17899033-hd_1920_1080_24fps',10),K2=('40549459/17325736_1920_1080_60fps',22),K3=('7183495/7183495-hd_2048_1080_24fps',13),
P1=('13693035/13693035-hd_1920_1080_25fps',37),P2=('13693034/13693034-hd_1920_1080_25fps',44),P3=('40136309/17138488_1920_1080_30fps',11),
G1=('14456616/14456616-hd_1920_1080_24fps',60),G2=('31795457/13545222_1920_1080_24fps',14),G3=('1231765/1231765-hd_1920_1080_30fps',8),G4=('3209830/3209830-hd_1920_1080_25fps',11),
Q1=('39703635/16926877_1920_1080_50fps',12),Q2=('34381836/14565434_1920_1080_60fps',20),A1=('30645146/13116326_1920_1080_60fps',17))
POOL=dict(cattle='H1 N5 C3 N7 F2 H3 N8 C2 H4 F1 N9 R1'.split(),feedlot='N1 N4 N2 N6 N3 F2'.split(),money='M1 M3 M4'.split(),
butcher='B2 B1 B4 B3'.split(),store='S1 S3 S4 S2'.split(),truck='K2 K1 K3'.split(),grill='G1 G2 G4 G3'.split(),
pigs='P1 P2 P3'.split(),chicken='Q2 Q1'.split(),hay='A1 Y3 Y1 Y2'.split(),tractor='T1 N4'.split())
spec=json.load(open(sys.argv[1])); end=spec['end']; segs=spec['segs']
pi={k:0 for k in POOL}; cur={k:0.0 for k in C}; scenes=[]; ov=[]; used=set()
for i,(t,pool,lab) in enumerate(segs):
  t2=segs[i+1][0] if i+1<len(segs) else end; d=t2-t; n=max(1,math.ceil(d/4.6)); sd=round(d/n,2)
  for j in range(n):
    c=POOL[pool][pi[pool]%len(POOL[pool])]; pi[pool]+=1
    path,L=C[c]; dur=sd
    if dur>L-0.3: dur=L-0.3
    st=cur[c]
    if st+dur>L-0.3: st=0.0
    cur[c]=st+dur; used.add(c)
    sc={'type':'video','source':P+path+'.mp4','duration':round(sd,2)}
    if st: sc['startFromSeconds']=round(st,2)
    scenes.append(sc)
  if lab:
    fs=72 if len(lab)<=30 else 58
    ov.append({'kind':'text','text':lab,'start':t,'duration':round(min(d,6),2),'position':{'x':0.08,'y':0.07,'width':0.84,'height':0.14},'style':{'color':'#FFD23F','fontWeight':900,'fontSize':fs,'strokeColor':'#000000','strokeWidth':6,'textAlign':'center'}})
for t,txt in spec['cards']:
  ov.append({'kind':'text','text':txt,'start':t,'duration':3,'position':{'x':0.12,'y':0.36,'width':0.76,'height':0.18},'style':{'color':'#FFFFFF','background':'rgba(14,29,11,0.85)','fontWeight':900,'fontSize':64,'textAlign':'center'}})
bad=[s for s in scenes if s['duration']>C[[k for k in C if C[k][0] in s['source']][0]][1]-0.2]
print(len(scenes),len(ov),round(sum(s['duration'] for s in scenes),2),'tooLong',len(bad),sorted(used),file=sys.stderr)
json.dump({'scenes':scenes,'overlays':ov},open(sys.argv[2],'w'))
