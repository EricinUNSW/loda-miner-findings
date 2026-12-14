"""python3 checks/verify_deep.py /path/to/built/miner"""
import sys,math,json
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
from backend import Worker,Evaluation
cfg=json.loads((root/'config.json').read_text())
snap=(root/cfg['snapshot']).resolve()
if json.loads((snap/'manifest.json').read_text())['program_revision']!='f1b383b2344ab03ae8f79f41289360a6bd4394bd':
    raise ValueError('Snapshot revision differs')
w=Worker(dict(cfg,max_steps=2000000,timeout_seconds=12),snap)
def fact(n):
 d=2
 while d*d<=n:
  while n%d==0:yield d;n//=d
  d+=1
 if n>1:yield n
def prime(n):return n>1 and next(fact(n))==n
def cot(n):
 a=n
 for p in set(fact(n)):a-=a//p
 d=n-a
 return d>0 and d&(d-1)==0
P=[i for i in range(2,12000) if prime(i)]
def truth(i,n):
 f=list(fact(n)) if n else []
 if i==24:return math.prod(f)//math.prod(set(f))//(2**max(0,f.count(2)-1))
 if i==29:return math.prod((P.index(p)+1)**(f.count(p)-1) for p in set(f))
 if i==18:return int(sum(n//p for p in f)%3==0)
 if i==2:return sum(int(str(k)[::-1]) for k in range(1,n+1) if n%k==0)
 if i==7:return n//math.gcd(n,256)

try:
 for i,uid,size in [(7,'A276234',1024),(24,'A336651',4096),(29,'A290106',1024),
                    (18,'A359430',512),(2,'A069192',256),(25,'A032665',256),(30,'A053577',256)]:
    off=0 if i==18 else 1
    vals=([k for k in range(1,5000) if (prime(int('2'+str(k))) if i==25 else cot(k))][:size]
           if i in (25,30) else [truth(i,n) for n in range(off,off+size)])
    if len(vals)!=size:raise ValueError(uid)
    for label in ['baseline','miner','review']:
        if (i==7 and label=='miner') or (i==2 and label=='review'):continue
        folder=snap/'oeis'/uid[1:4] if label=='baseline' else Path(__file__).resolve().parents[1]/'programs'/label
        code=(folder/(uid+'.asm')).read_text()
        n=64 if label=='baseline' else size
        for j in range(0,n,32):
            z=w.evaluate(code,off+j,32)
            if not isinstance(z,Evaluation) or z.values!=tuple(vals[j:j+32]):
                raise ValueError(uid,label,off+j,z)
        print(uid,label,n,w.evaluate(code,off,64).steps,flush=True)
finally:
 w.close()
