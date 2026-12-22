# Builds Higgsfield request JSONs for Forget (stickers + characters) and Orange brolls (+explained).
import json,sys
S='/tmp/claude-0/s/323708031816/scratchpad'
POUCH='b4b8b201-57bd-43de-8575-9ac0ec327b92'; GUMMY='56aa3f2b-8db1-46ee-9647-9a2f2369f018'
FG={'18':'de67cccb-4ffc-44cf-a7df-e063dcdde573','24':'9ec66329-6fc5-4ef1-86ac-77d7f2d74493','162':'731a3f48-c332-44b9-85e0-ac565d7786dd','222':'b850e014-20e9-4704-a3eb-14fa52f15790','252':'cc5cd842-4606-4cbc-a855-60d57e273ed6'}
OR={'hand':'92cc33d1-a54c-4688-ba02-bdd82ef6d3e2','face':'42b91278-ceae-40e7-9a23-b7a902c39d0b','anat':'9fa51006-591a-438b-bccb-1e4a9e5f6e1d','lemon':'91ec7fc2-c97c-4977-8a28-2c9103ce78e8','anat2':'d527eeeb-d975-4c11-a38d-effed71e48f4','robe':'4762c9ca-3fd2-4635-9b6a-98c9a317295c'}
LINDA=sys.argv[1] if len(sys.argv)>1 else None
def req(i,prompt,refs,uc):
    return {"index":i,"params":{"model":"gpt_image_2_6","quality":"high","resolution":"2k","aspect_ratio":"9:16","use_case":uc,"medias":[{"value":r,"role":"image_references"} for r in refs],"prompt":prompt}}
NOTXT=" No readable text, no letters, no numbers, no captions, no logos anywhere. Modest clothing."
POUCHTXT=" The ORA pouch must match the product reference exactly with the ORA name large and clearly readable; no other text anywhere. Modest clothing."
# ---------- characters ----------
UGC=" Realistic raw iPhone front-camera selfie still, arm's-length handheld framing from slightly below eye level, the phone itself is NOT visible, natural window light, real skin texture with pores and fine lines, slight lens softness, organic not glossy, vertical 9:16, head and shoulders, looking straight into the lens, mid-sentence natural expression."+NOTXT
chars=[req(1,"A real female doctor in her early 50s, warm and trustworthy, shoulder-length dark-blonde hair, light makeup, white coat over a navy blouse, stethoscope around neck, in her bright clinic office with a shelf and plant behind her."+UGC,[],"ugc"),
 req(2,"A real male doctor in his late 50s, kind and authoritative, short grey hair, trimmed grey beard, rimless glasses, white coat over a light-blue shirt, stethoscope around neck, sitting in his home study with bookshelves behind him."+UGC,[],"ugc"),
 req(3,"A real Black female doctor in her mid 40s, calm and confident, natural hair pulled back, small gold stud earrings, green scrubs under a white coat, in a hospital corridor with soft background blur."+UGC,[],"ugc"),
 req(4,"Character reference portrait: Linda, a 68-year-old woman, short silver bob, soft round face, kind eyes, pearl stud earrings, pale-blue cardigan over a white blouse, grey slacks, a thin gold wedding ring. Full body, standing, neutral pose, plain warm cream paper background. Realistic photo printed in vintage black-and-white like a 1950s photograph, cut out with a clean edge."+NOTXT,[FG['252']],"characters")]
# ---------- forget stickers ----------
ST=("Vertical 9:16 frame in the exact style of the first reference image: warm plain cream paper background with subtle paper texture and soft shadows, flat cut-paper craft illustrations in a limited palette of tomato red, burnt orange, mustard yellow and tan, combined with realistic vintage black-and-white photo cutouts of people, objects casting soft drop shadows, lots of clean empty cream space at the top and bottom for captions, subject centered at 40-55% of the frame height. ")
L=" Linda must match her character reference exactly (68, short silver bob, pale-blue cardigan, white blouse), shown as a black-and-white vintage photo cutout."
fg=[ # (subject, refs-key list, uses linda, uses pouch)
("Linda standing alone in the center, hands clasped, gentle tired smile.",['252'],1,0),
("Linda holding up both hands, knuckles swollen, small red cut-paper jagged pain bursts around her knuckles and both knees.",['24'],1,0),
("Linda straining to twist the lid of a glass jar, a red cut-paper pain burst at her wrist.",['252'],1,0),
("Linda climbing a cut-paper staircase one step at a time, gripping a paper handrail, red pain bursts at her knees.",['162'],1,0),
("Extreme close-up of an older woman's hand, a gold wedding ring stuck below a swollen knuckle, red cut-paper pain bursts.",['24'],0,0),
("The ORA pouch standing upright with a single red gummy in front and a cut-paper monthly wall calendar with blank squares beside it.",['222'],0,1),
("A cut-paper wall calendar with blank squares, the first square circled in red marker, one red gummy resting on it.",['162'],0,0),
("A single red gummy in the center with four cut-paper botanical stickers arranged around it: a halved orange with a peel curl, a butcher's broom sprig with red berries, a chunk of pine bark with a pine cone, round green centella leaves.",['222'],0,0),
("A cut-paper orange peel curl next to a red cut-paper blood vessel tube with small yellow leaks, a tan paper bandage sealing the leaks.",['18'],0,0),
("A butcher's broom sprig with red berries next to a mustard cut-paper drain pipe with yellow droplets flowing out of it, little motion lines.",['18'],0,0),
("Chunks of reddish pine bark and a pine cone next to a red cut-paper vessel tube that widens open, little arrows pushing outward.",['18'],0,0),
("Round green centella leaves next to a cut-paper knee joint illustration wrapped in a tightening tan mesh.",['222'],0,0),
("A cut-paper crescent moon over a cut-paper knee joint illustration with only a little yellow gunk inside, a red calendar square circled.",['162'],0,0),
("Linda asleep peacefully in a cut-paper bed under a quilt, a round paper alarm clock with no numerals on the nightstand, a paper moon above.",['252'],1,0),
("A cut-paper knee joint with yellow gunk droplets flowing out of it along curved red arrows.",['222'],0,0),
("Linda sitting on the edge of her bed in the morning, fingers wrapped easily around a steaming coffee mug, smiling.",['252'],1,0),
("Two cut-paper hands side by side: the left with puffy red knuckles, the right slim and smooth, a mustard arrow from left to right.",['24'],0,0),
("Linda buttoning her own blouse without looking, relaxed smile.",['252'],1,0),
("Linda opening a pickle jar with ease, lid off, proud smile, her husband (black-and-white vintage photo cutout of a 70-year-old man in a sweater) reaching in too late, laughing.",['252'],1,0),
("Linda walking down a cut-paper staircase one foot after the other, hands free, no handrail, confident.",['162'],1,0),
("Linda kneeling in a cut-paper garden bed with flowers, then rising, one hand on her knee, smiling.",['252'],1,0),
("Close-up of an older woman's hand with a gold wedding ring sliding smoothly onto a slim knuckle, small mustard sparkle stickers.",['24'],0,0),
("Linda walking hand in hand with two grandchildren (black-and-white vintage photo cutouts, a boy and a girl about 7), cut-paper trees and a park path behind.",['252'],1,0),
("Linda and the two grandchildren at a fork in a cut-paper park path, Linda cheerfully pointing down the longer winding path.",['252'],1,0),
("A clean healthy cut-paper knee joint with a soft golden glow, small mustard sparkle stickers, no gunk.",['222'],0,0),
("Two ORA pouches standing side by side tied together with a red cut-paper gift ribbon and bow, red gummies scattered in front.",['222'],0,1),
("The ORA pouch next to a cut-paper calendar with blank squares and a round red paper seal rosette with no writing.",['222'],0,1),
("The ORA pouch large and centered as the hero, a few red gummies at its base, cut-paper mustard sunburst behind it.",['222'],0,1)]
fgreqs=[]
for i,(sub,rk,lin,pch) in enumerate(fg,1):
    if lin and not LINDA: continue
    refs=[FG[k] for k in rk]+([LINDA] if lin else [])+([POUCH,GUMMY] if pch else [])
    fgreqs.append(req(i,ST+"Subject: "+sub+(L if lin else "")+(POUCHTXT if pch else NOTXT),refs,"illustration"))
# ---------- orange brolls ----------
IP=" Super realistic raw iPhone video still, organic handheld phone footage, natural home lighting, real skin texture, slight noise, true colors, not glossy, not stock-photo, vertical 9:16."
MIC=" Real scientific microscopy image, ultra detailed, dark background, vivid biological colors, shallow depth of field, looks like real lab footage, vertical 9:16."
A3=" Photoreal 3D medical animation still, translucent glowing body, dark background, like a high-end medical explainer, vertical 9:16."
o=[ # code, subject, style, refs
("H1","An older woman's hand with swollen knuckles holding a fresh bright orange peel right next to her knuckles, kitchen counter, morning light.",IP,['hand']),
("H2","A woman in her 60s at a kitchen counter peeling a bright orange, looking at the peel curiously, sunlight.",IP,['robe']),
("01","Extreme macro of fresh orange peel surface, glistening oil glands, dewy, bright.",IP,['lemon']),
("02","A hand tossing a curl of orange peel into a kitchen compost bin next to a breakfast plate.",IP,['hand']),
("03","Fluorescence microscopy of orange peel cells, honeycomb cell walls with glowing golden crystals inside.",MIC,[]),
("04","An older man on a couch frowning, rubbing his sore knee with both hands.",IP,['face']),
("05","Translucent human torso, stomach and intestines visible, small orange particles passing straight through without being absorbed.",A3,['anat']),
("06","Microscopy of intestinal villi, a few orange particles bouncing off the villi surface.",MIC,[]),
("07","An older woman at a breakfast table eating orange slices, then rubbing her stiff wrist.",IP,['robe']),
("08","A man in his 60s holding up a whole orange, looking at it skeptically, eyebrow raised.",IP,['face']),
("09","A woman in her 60s shrugging and closing a thick textbook on a table, page text blurred unreadable.",IP,['robe']),
("10","Hands opening the ORA pouch on a kitchen counter, red gummies visible inside.",IP,['hand']),
("11","A woman in her 60s smiling, opening and closing her hands easily, kitchen.",IP,['robe']),
("12","A pile of orange peels on a cutting board next to a single red gummy, side by side comparison.",IP,['lemon']),
("13","A hand taking one red gummy out of the ORA pouch.",IP,['hand']),
("14","Polarized light microscopy of collagen fibers in cartilage, wavy bright strands, with a fresh orange slice macro softly overlaid in the corner.",MIC,[]),
("15","Microscopy of a lymphatic vessel with yellow debris particles flowing out along the vessel.",MIC,[]),
("16","Translucent human body with glowing particles in the bloodstream failing to reach the dim knee joint.",A3,['anat2']),
("17","Translucent leg, knee joint lighting up warm gold as glowing particles arrive and gather there.",A3,['anat2']),
("18","Microscopy of inflamed red synovial tissue calming, redness fading to healthy pink.",MIC,[]),
("19","Microscopy of white immune cells engulfing yellow debris in joint fluid, cleaning it up.",MIC,[]),
("20","Microscopy of smooth healthy cartilage with round chondrocyte cells in neat rows.",MIC,[]),
("21","A dried shriveled orange peel on a counter next to the ORA pouch standing upright.",IP,['lemon']),
("22","Black-and-white candid of an older woman wincing as she pushes herself up from an armchair.",IP,['face']),
("23","An older man grimacing, gripping his knee halfway up a staircase at home.",IP,['face']),
("24","A woman in her 60s in her living room smiling warmly, holding the ORA pouch up near her face, selfie-style framing with no phone visible.",IP,['robe'])]
e=[
("EH1","Overhead on a wooden board: hands peeling an orange in one long unbroken spiral curl, peel lifting off.",IP,['hand']),
("EH2","An older woman's hand hovering a piece of orange peel over her bare knee, puzzled face partly in frame, living room.",IP,['face']),
("EH3","Extreme macro zoom into orange peel turning into glowing golden molecular structures.",MIC,[]),
("E01","Microscopy view inside a joint capsule, dim and mysterious, cartilage surface and fluid.",MIC,[]),
("E02","Microscopy of synovial fluid full of tiny cartilage fragments and yellow debris particles.",MIC,[]),
("E03","Translucent sleeping human body at night with the lymphatic network glowing green, nodes lit.",A3,['anat']),
("E04","Microscopy of a leaky capillary wall with gaps between cells, yellow fluid seeping out.",MIC,[]),
("E05","Microscopy of a joint space slowly filling with thick yellow sludge.",MIC,[]),
("E06","An older woman sitting up stiffly in bed in the morning, rubbing her stiff fingers.",IP,['robe']),
("E07","Close-up of swollen knuckles on an older hand resting on a knee, natural light.",IP,['hand']),
("E08","Microscopy of capillary wall gaps sealing shut as glowing golden molecules attach to them.",MIC,[]),
("E09","Microscopy of a lymphatic vessel draining yellow debris away from the joint, clear fluid left behind.",MIC,[]),
("E10","Microscopy of lymphatic valves opening and closing, fluid pumping through.",MIC,[])]
def oreqs(lst,base):
    out=[]
    for i,(c,sub,sty,rk) in enumerate(lst):
        pch='ORA pouch' in sub
        out.append((c,req(base+i,sub+sty+(POUCHTXT if pch else NOTXT),[OR[k] for k in rk]+([POUCH,GUMMY] if pch else []),'product' if pch else 'other')))
    return out
O=oreqs(o,100); E=oreqs(e,200)
json.dump({'chars':chars,'fg':fgreqs,'O':[r for _,r in O],'E':[r for _,r in E],'Ocodes':{r['index']:c for c,r in O+E}},open(S+'/new_reqs.json','w'))
print(len(chars),len(fgreqs),len(O),len(E))
