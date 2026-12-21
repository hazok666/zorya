s=open('zorya_art_round2.html').read()
def R(a,b):
    global s
    assert a in s,a[:70];s=s.replace(a,b)
R("<title>ZORYA art round 2</title>","<title>ZORYA art round 3</title>")
R("ZORYA <span>art round 2</span>","ZORYA <span>art round 3</span>")
R("0 / 8 done","0 / 12 done")
i=s.index('<meta name="claude:search" content="');j=s.index('">',i)+2
s=s[:i]+'<meta name="claude:search" content="A prompt document for generating the third round of pixel-art assets for ZORYA, a retro side-scrolling space shooter: a fantastic sunset world built as a kit of separate parts (a giant ringed planet, small planets and moons, cloud streaks, far mountain ranges, near cliffs, a rocky shore, alien spires) and a flying redesign of the alien brood (wasp, jelly-moth, hornet, armoured beetle). Each card has a ready-made prompt with a copy button and a done checkbox. Dark arcade-styled checklist page.">'+s[j:]
R("<li><b>1. Start with the Halcyon v3.</b> It's the new anchor: every other prompt uses it as the style reference.</li>",
  "<li><b>1. Attach the Halcyon v3</b> (halcyonv3.png) on every card as the style anchor. The brood cards also attach the new Mite once you have it.</li>")
i=s.index('<section class="wrap">\n  <div class="rules">');j=s.index('</section>',i)+10
s=s[:i]+open('/tmp/r3rules.html').read()+s[j:]
R("Sizes are in game pixels: the game screen is now 640 × 360, the Halcyon is about 54 × 30.","Sizes are in game pixels: the game screen is 640 × 360, the Halcyon is about 54 × 30. Every part is drawn at the same pixel size as the Halcyon.")
i=s.index("const SECS=[");j=s.index("];",i)+2
s=s[:i]+open('/tmp/r3secs.js').read()+s[j:]
R("const KEY='zor_art_r2';","const KEY='zor_art_r3';")
open('zorya_art_round3.html','w').write(s)
print('ok')
