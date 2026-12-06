import re,sys,subprocess,json
txt,mp3,outf=sys.argv[1:4]
o=subprocess.run(['ffmpeg','-hide_banner','-i',mp3,'-af','silencedetect=n=-35dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
sil=list(zip(ss,se+[1e9]*(len(ss)-len(se))))
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3]))
big=[0.0]+[e for s,e in sil if e-s>=0.3 and e<dur]
t=open(txt).read().replace('\n',' ')
sents=[s for s in re.split(r'(?<=[.?!:])\s+',t) if s.strip()]
tot=sum(len(s) for s in sents); c=0; starts=[]
for s in sents:
  est=c/tot*dur; starts.append(min(big,key=lambda e:abs(e-est))); c+=len(s)
# make monotonic
for i in range(1,len(starts)):
  if starts[i]<starts[i-1]: starts[i]=starts[i-1]
words=[]
def speech(a,b):
  segs=[];cur=a
  for s,e in sil:
    if e<=a or s>=b: continue
    if s>cur: segs.append((cur,min(s,b)))
    cur=max(cur,e)
  if cur<b: segs.append((cur,b))
  return segs or [(a,b)]
i=0
while i<len(sents):
  j=i
  while j+1<len(sents) and starts[j+1]==starts[i]: j+=1   # merge sentences sharing a start
  a=starts[i]; b=starts[j+1] if j+1<len(sents) else dur
  ws=' '.join(sents[i:j+1]).split()
  segs=speech(a,b); L=sum(e-s for s,e in segs); wt=[len(w)+1 for w in ws]; W=sum(wt)
  pos=0.0
  def at(x):
    for s,e in segs:
      if x<=e-s: return s+x
      x-=e-s
    return segs[-1][1]
  for w,k in zip(ws,wt):
    st=at(pos/W*L); pos+=k; en=at(pos/W*L-0.001)
    words.append({'text':w,'type':'word','start':round(st,3),'end':round(en,3)})
  i=j+1
json.dump(words,open(outf,'w')); print(len(words),'words',file=sys.stderr)
