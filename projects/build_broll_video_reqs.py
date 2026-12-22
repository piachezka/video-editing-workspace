# Orange brolls + explained: one image-to-video clip per approved frame, kling3_0 pro, sound off (VO ad)
import json,re
S='/tmp/claude-0/s/323708031816/scratchpad'
d=json.load(open(S+'/new_reqs.json')); codes=d['Ocodes']
ids={}
for l in open('NEW_JOBS.txt'):
    p=l.split()
    if p and p[0].isdigit() and int(p[0])>=100: ids[p[0]]=p[1]   # later regen lines override
def motion(prompt):
    s=re.split(r'\. (Super realistic|Real scientific|Photoreal|Black-and-white|Raw iPhone|Realistic)',prompt)[0]
    if 'microscop' in prompt.lower(): style="Real lab microscopy footage: slow organic drift and gentle focus breathing, cells and particles move naturally."
    elif '3D' in prompt or 'translucent' in prompt.lower() or 'medical animation' in prompt.lower(): style="Photoreal 3D medical animation: slow smooth camera push-in, glowing particles flow naturally."
    else: style="Super realistic raw iPhone handheld footage with subtle natural hand shake, real people move naturally, organic not glossy."
    return f"{s}. {style} Everything moves naturally, no morphing, no extra hands or fingers, no text, no captions, ORA name on any pouch stays sharp and readable."
out={'O':[],'E':[]}
for x in d['O']+d['E']:
    k=str(x['index']); key='O' if x['index']<200 else 'E'
    out[key].append({"index":x['index'],"params":{"model":"kling3_0","mode":"pro","sound":"off","aspect_ratio":"9:16","duration":5,
        "prompt":motion(x['params']['prompt']),"medias":[{"value":ids[k],"role":"start_image"}]}})
json.dump(out['O'],open('ora-orange-brolls/video_requests.json','w'))
json.dump(out['E'],open('ora-orange-explained-brolls/video_requests.json','w'))
allr=out['O']+out['E']
for i in range(0,len(allr),12): json.dump(allr[i:i+12],open(f'{S}/ob{i//12}.json','w'))
print(len(out['O']),len(out['E']))
