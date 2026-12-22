# Chained sticker clips: clip N = start frame N -> end frame N+1 (kling3_0 pro, sound off for VO)
import csv,json
jobs={int(l.split()[0]):l.split()[1] for l in open('FRAME_JOBS.txt') if l.strip() and l[0].isdigit()}
plan={int(r[0]):r for r in csv.reader(open('FRAME_PLAN.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r and r[0].isdigit()}
TR=["the camera does a quick snappy push-in and the scene cuts cleanly into the next collage",
    "the black-and-white checkerboard floor tiles flip over one by one like cards, revealing the next collage scene",
    "the cut-out stickers pop off and the next scene's paper cutouts slide in from the side with a stop-motion bounce"]
reqs=[]
for n in range(1,62):
    vis=plan[n][3]
    p=(f"Vintage paper-collage stop-motion animation on aged cream paper, checkerboard floor, postcard park backdrop. "
       f"For the first 4 seconds: {vis} — the subject moves naturally with one or two gentle animations (breathing, blinking, small hand or head motion), "
       f"paper clouds drift slowly, tiny handmade stop-motion jitter, soft paper shadows. "
       f"In the final second {TR[n%3]}, landing exactly on the end frame. "
       "Natural realistic motion, faces and hands stay consistent, no morphing, no new text, no captions, ORA name on any pouch stays sharp and readable. Static camera except the transition.")
    reqs.append({"index":n,"params":{"model":"kling3_0","mode":"pro","sound":"off","aspect_ratio":"9:16","duration":5,"prompt":p,
      "medias":[{"value":jobs[n],"role":"start_image"},{"value":jobs[n+1],"role":"end_image"}]}})
json.dump(reqs,open('video_requests.json','w'))
print(len(reqs))
