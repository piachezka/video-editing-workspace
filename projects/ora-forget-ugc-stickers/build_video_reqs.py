# Forget: chained sticker clips (clip N = frame N -> N+1, sound off for VO) + Doc B talking heads (sound on)
import json,re
S='/tmp/claude-0/s/323708031816/scratchpad'
d=json.load(open(S+'/new_reqs.json'))
jobs={int(l.split()[0]):l.split()[1] for l in open('FRAME_JOBS.txt') if l[0].isdigit()}
subj={}
for x in d['fg']:
    p=x['params']['prompt']; s=p.split('Subject: ',1)[1]
    s=re.split(r' Linda must match| No readable| The pouch',s)[0]
    subj[x['index']]=s.strip()
TR=["the cut-paper pieces slide off to the side and the next scene's paper cutouts slide in with a stop-motion bounce",
    "the camera does a quick snappy push-in and cuts cleanly into the next collage",
    "the cream paper page peels and flips like a book page, revealing the next collage scene"]
reqs=[]
for n in range(1,28):
    p=(f"Flat cut-paper collage stop-motion on cream paper. First 4s: {subj[n]} — gentle natural motion (breathing, blinking, small gestures), "
       f"paper shapes wiggle slightly with stop-motion jitter. In the final second {TR[n%3]}, landing exactly on the end frame. "
       "Consistent faces and hands, no morphing, no text, ORA name stays readable. Static camera except the transition.")
    reqs.append({"index":n,"params":{"model":"kling3_0","mode":"pro","sound":"off","aspect_ratio":"9:16","duration":5,"prompt":p,
      "medias":[{"value":jobs[n],"role":"start_image"},{"value":jobs[n+1],"role":"end_image"}]}})
json.dump(reqs,open('video_requests.json','w'))
DOC='4e2c023e-f75c-488b-aa9c-d5b8d9e03f3c'
V=("Voice: warm, calm, confident American male doctor in his late 50s, slightly deep, clear and unhurried, trustworthy. ")
TH=[("Forget everything you know about arthritis.",5),
("There's a secret culprit behind joint pain that nobody talks about, and it's not your age.",7),
("It's your lymphatic system.",5),
("Every day, your joints produce gunk: worn-out bits of cartilage, waste, and the stuff that makes them swell.",8),
("Your lymphatic system is supposed to haul all of it out, every single night.",6),
("But with age, the tiny vessels around your joints start to leak.",5),
("They pour sludge into the joint faster than your lymph can clear it, and it piles up.",7),
("That's the stiffness you wake up with. That's the swelling in your knuckles.",6),
("And that's why it's worst in the morning, before you've even used your hands.",6),
("Your pills and your creams go after the pain. Nothing goes after the gunk.",6)]
th=[]
for i,(line,dur) in enumerate(TH,1):
    p=(f"Realistic raw iPhone front-camera selfie video, handheld at arm's length with subtle natural hand shake, phone not visible. "
       f"The doctor talks directly to the camera with natural lip sync, blinking, small head nods and an occasional hand gesture. "
       f"He says in English: \"{line}\" {V}No background music, no captions, no text.")
    th.append({"index":100+i,"params":{"model":"kling3_0","mode":"pro","sound":"on","aspect_ratio":"9:16","duration":dur,"prompt":p,
      "medias":[{"value":DOC,"role":"start_image"}]}})
json.dump(th,open('th_requests.json','w'))
json.dump(reqs[:12],open(S+'/fg_v1.json','w'));json.dump(reqs[12:24],open(S+'/fg_v2.json','w'));json.dump(reqs[24:]+th[:9],open(S+'/fg_v3.json','w'));json.dump(th[9:],open(S+'/fg_v4.json','w'))
print(len(reqs),len(th))
