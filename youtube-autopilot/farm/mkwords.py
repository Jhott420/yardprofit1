import re,sys,json,subprocess
txt,mp3,out=sys.argv[1:4]; starts=[float(x) for x in sys.argv[4].split(',')]
sents=[s for s in re.split(r'(?<=[.?!:])\s+',open(txt).read().strip()) if s]
assert len(sents)==len(starts),(len(sents),len(starts))
log=subprocess.run(['ffmpeg','-i',mp3,'-af','silencedetect=n=-35dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
sil=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]
dur=float(re.findall(r'Duration: (\d+):(\d+):([\d.]+)',log)[0][2])
words=[]
for i,(s,t0) in enumerate(zip(sents,starts)):
    lim=starts[i+1] if i+1<len(starts) else dur
    ends=[x for x in sil if t0+0.3<x<=lim+0.05]
    t1=ends[0] if ends else lim-0.05
    toks=s.split(); w=[len(k)+2 for k in toks]; tot=sum(w); t=t0
    for k,wt in zip(toks,w):
        d=(t1-t0)*wt/tot; words.append({"text":k,"type":"word","start":round(t,3),"end":round(t+d,3)}); t+=d
json.dump(words,open(out,'w'))
print(len(words),'words; last end',words[-1]['end'],'dur',dur)
