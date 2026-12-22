import json,csv
ids={}
for l in open("CHARACTER_JOBS.txt"):
    if l.startswith("#") or not l.strip(): continue
    k,v=l.split(); ids[k]=v
desc={"NARR":"the retired roofer (stocky 63-year-old, short grey hair, grey stubble, faded navy work jacket, grey henley, tan work trousers)",
"WALTER":"Walter (79, slim, white moustache, tweed flat cap, oatmeal cardigan)","LINDA":"Linda (61, short silver-blonde bob, coral cardigan)",
"DIL":"the pharmacist (34, brown ponytail, white pharmacist coat)","FRANK":"Frank (72, bald, glasses, plaid shirt, aluminum walker)","DOC":"the doctor (52, short grey-streaked hair, glasses, white coat, stethoscope)"}
after={49,50,51,52,53,54,59,61,62}
base=("Vertical 9:16 frame in the exact vintage paper-collage style of the first reference image: warm aged cream paper texture overall, a black-and-white checkerboard floor in strong perspective receding to the horizon, "
"behind it a faded sunny city park backdrop (big leafy oak trees, green lawn) like an old postcard, pale blue sky with cut-out paper clouds, torn paper edges at the top and bottom with a few small vintage scrap stickers in the corners (an old postage stamp, a ticket stub, a tiny chess pawn). "
"Subject: {v}. The subject is a realistic photo cutout with a thin white sticker border, about 40-50% of the frame height, centered in the middle of the frame, with empty space above and below for captions. Warm faded 1970s film colors, soft grain, sharp realistic detail.")
rows=list(csv.reader(open("FRAME_PLAN.tsv"),delimiter="\t",quoting=csv.QUOTE_NONE))[1:]
reqs=[]
for f,refs,line,vis in rows:
    n=int(f); keys=refs.split(",")
    p=base.format(v=vis)
    people=[k for k in keys if k in desc]
    if people:
        p+=" People must match their character reference images exactly (same face, hair, body and clothes): "+"; ".join(desc[k] for k in people)+"."
        if "NARR" in people and n in after: p+=" This is a year later: the roofer looks healthier and relaxed, less puffy, a warm smile, easy posture."
        elif "NARR" in people: p+=" The roofer looks tired and stiff (before)."
    if "POUCH" in keys: p+=" The pouch must match the product reference exactly with the ORA name large and clearly readable. No other text anywhere."
    else: p+=" No readable text, no letters, no numbers, no captions, no logos anywhere."
    p+=" Modest clothing."
    reqs.append({"index":n,"params":{"model":"gpt_image_2_6","quality":"high","resolution":"2k","aspect_ratio":"9:16","use_case":"illustration","medias":[{"value":ids[k],"role":"image_references"} for k in keys],"prompt":p}})
S="/tmp/claude-0/s/323708031816/scratchpad/"
for b in range(0,len(reqs),12): json.dump(reqs[b:b+12],open(f"{S}ba_req{b//12}.json","w"))
print(len(reqs))
