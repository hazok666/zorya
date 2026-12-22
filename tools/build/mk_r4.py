# art round 4: intro layer cards, built on the exact round 3 page layout
import json,pathlib,re
B=pathlib.Path(__file__).parent
s=(B/'art_round3_page.html').read_text()
def R(a,b):
    global s
    assert a in s,a[:70];s=s.replace(a,b)
def block(start,end,new,keep_end=False):
    global s
    i=s.index(start);j=s.index(end,i)+(0 if keep_end else len(end));s=s[:i]+new+s[j:]
STYLE="16-bit arcade pixel art in the SNES / Sega Genesis style, crisp hard pixel edges, limited palette, dithered shading, detailed and painterly but clearly pixels."
KEY="Perfectly flat pure green background (#00FF00), no gradient, no stars, no shadow, no glow spilling into the background, no text, no border."
SAME="Match the attached intro_moon.png and intro_clouds_1.png exactly: the same pixel size, the same chunky hard-edged pixel technique and dithering, the same palette of near-black, deep plum, crimson and burning orange, lit from one side by a strong warm rim light."
BASE=STYLE+"\n"+KEY; MATCH=STYLE+"\n"+SAME+"\n"+KEY
def card(i,t,att,chips,file,style,sub,**k): return dict(id=i,att=att,t=t,chips=chips,file=file,style=style,s="SUBJECT: "+sub,**k)
secs=[
 {'h':'Scene 1: the limb and the moon','p':'Done and in the game.','items':[
  card('intro_limb','The limb','halcyonv3.png',['wide, 3:1 or wider','lies straight'],'intro_limb.png',BASE,"One single enormous tentacle-like limb of an unknown cosmic being, lying perfectly straight and horizontal across the whole image. The thick cut end touches the left edge, and it tapers evenly to a fine point near the right edge. Only the limb, no body, no head. Deep violet-black hide with ridges, cracks, scars and barnacle-like growths, two rows of uneven pale red suckers along the underside, a thin burning orange rim light along the top edge. Ancient, heavy and unsettling, not cute, not a sea animal, no gore."),
  card('intro_moon','The blood moon','halcyonv3.png',['square image'],'intro_moon.png',BASE,"A large blood-red moon seen straight on, a perfect circle filling about 80 percent of the image. Deep crimson to burnt orange, dark maria patches, craters, a bright amber lit edge on the right and a shadowed left side."),
  card('intro_clouds','Cloud bank','halcyonv3.png',['wide, 3:1','2 versions'],'intro_clouds_1.png',BASE,"A long horizontal bank of towering billowing night clouds, filling the lower two thirds from the left edge to the right edge, the bottom edge solid. Deep plum and near-black bodies with warm orange rim light on the upper curves. Sky above is empty.")]},
 {'h':'Scene 2: the watch','p':'Halcyon flies into the deep, past the dead fleet.','items':[
  card('intro2_ship','Halcyon flies into the deep','halcyonv3.png + intro_moon.png + intro_clouds_1.png',['wide, 16:9','2 versions, different flames'],'intro2_ship_1.png',MATCH,"The spaceship from halcyonv3.png, same design, seen from behind and slightly above in three-quarter view, flying away from the viewer into the distance, banking gently. Two bright engine flames. Only the ship and its flames, large, centred.",anchor=1),
  card('intro2_wrecks','The dead fleet','halcyonv3.png + intro_moon.png',['wide, 16:9','3 wrecks'],'intro2_wrecks.png',MATCH,"Three wrecked sister ships of the one in halcyonv3.png, broken apart and drifting dead, at different sizes and angles, well separated from each other: torn hulls, snapped wings, no engine light, dark with a thin orange rim light.")]},
 {'h':'Scene 3: the dream takes flesh','p':'The creature looms. The game adds the lasers.','items':[
  card('intro3_gaze','The creature','gaze_design.png + intro_moon.png + intro_clouds_1.png',['wide, 16:9','eyes open'],'intro3_gaze.png',MATCH,"The many-eyed creature from gaze_design.png, same design, repainted as a huge menacing shape seen in three-quarter view facing left and looming forward. Fill every empty eye socket with a wide open eye with a bright red glowing iris. Mostly in shadow, edges burning orange. Do not draw any laser beams."),
  card('intro3_world','The burning world','intro_moon.png',['square image'],'intro3_world.png',MATCH,"A planet seen whole, a perfect circle, cracking apart and burning: glowing lava fissures, a few broken chunks and embers just off one side.")]},
 {'h':'Scene 4: the mission','p':'Halcyon charges.','items':[
  card('intro4_ship','Halcyon attacks','halcyonv3.png + intro_moon.png',['wide, 16:9','2 versions, different flames'],'intro4_ship_1.png',MATCH,"The spaceship from halcyonv3.png, same design, in a dramatic low three-quarter front view, charging towards the right and slightly towards the viewer, engines at full burn with long flames.")]}]
R("<title>ZORYA art round 3</title>","<title>ZORYA art round 4</title>")
R("ZORYA <span>art round 3</span>","ZORYA <span>art round 4</span>")
R("0 / 11 done","0 / 8 done")
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Prompt cards for the painted layers of the animated ZORYA intro: limb, blood moon, clouds, Halcyon, wrecked fleet, many-eyed creature and burning planet.">',s)
block('<ul class="how">','</ul>','''<ul class="how">
    <li><b>1. Attach the images named on each card</b> (orange line). Never attach reference or stock pictures.</li>
    <li><b>2. Copy the prompt</b> and generate.</li>
    <li><b>3. Name each file</b> as shown on its card and drop them in the chat. I cut, key and palette-reduce them.</li>
  </ul>''')
block('<div class="rules">\n','\n  </div>\n','''<div class="rules">
    <div class="rule"><h3>One look</h3><p>All four scenes are <b>painted the same way</b> as the moon and the clouds. Attach those two where a card names them.</p></div>
    <div class="rule"><h3>Layers, not paintings</h3><p>Each card is <b>one thing on flat green</b>. The game puts them together and moves them.</p></div>
    <div class="rule"><h3>Lasers are code</h3><p>Do not generate beams. The game fires them from the <b>centre of each eye</b>.</p></div>
  </div>
''')
block('const SECS=[','\nconst KEY=','const SECS='+json.dumps(secs,indent=1)+';\n',True) if False else None
i=s.index('const SECS=[');j=s.index('\n];',i)+3
s=s[:i]+'const SECS='+json.dumps(secs,indent=1)+';'+s[j:]
R("const KEY='zor_art_r3';","const KEY='zor_art_r4';")
s,n=re.subn(r'\s*<div class="look">.*?</ul>\s*</div>','',s,flags=re.S);assert n==1
s,n=re.subn(r'\s*<p class="skip">.*?</p>','',s,flags=re.S);assert n==1
s,n=re.subn(r'Sizes are in game pixels:[^<]*','Files go straight into the chat. I cut out the green and scale each layer to the game.',s);assert n==1
(B/'art_round4_page.html').write_text(s);print('ok',len(s))
