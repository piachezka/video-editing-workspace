import json,re,difflib,csv,sys
W=json.load(open(sys.argv[1])); lines=[l.rstrip('\n') for l in open(sys.argv[2]) if l.strip()]
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
wt=[n(w[0]) for w in W]
st=[];owner=[]
for i,l in enumerate(lines):
    for t in l.split(): st.append(n(t)); owner.append(i)
sm=difflib.SequenceMatcher(None,st,wt,autojunk=False)
s2w={}
for a,b,size in sm.get_matching_blocks():
    for k in range(size): s2w[a+k]=b+k
starts=[];ends=[]
for i in range(len(lines)):
    idx=[s2w[k] for k in range(len(st)) if owner[k]==i and k in s2w]
    starts.append(W[min(idx)][1] if idx else None); ends.append(W[max(idx)][2] if idx else None)
json.dump({"starts":starts,"ends":ends},open(sys.argv[3],"w"))
for i,(a,b) in enumerate(zip(starts,ends)): print(i+1,a,b)
