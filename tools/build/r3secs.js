const PART=(n)=>SPRITE(n,1)+' Draw it at the SAME pixel size as the attached Halcyon: one art pixel here equals one art pixel on the ship. Scenery, not characters: the dark outline may be softer (dark violet instead of black).';
const WORLD='Colours: deep navy, violet, magenta, hot coral, orange, warm yellow and teal-blue. NO lime green anywhere.';
const HORROR=`They belong to ECHIDNA'S BROOD: grotesque, freakish ALIEN ABERRATIONS, the nightmares of something ancient that took flesh. Think 16-bit arcade body horror: raw, wrong, scary. Mismatched parts grafted together: exposed red muscle and sinew, bone spurs and ribs breaking through pale sickly skin, too many teeth, mouths and eyes in the wrong places, cysts and drool. They FLY on skin-membrane wings stretched over bones, or hang from swollen bladders: no fins, no tentacle skirts, nothing that looks like a sea animal.
Palette: pale sickly flesh, raw red muscle, ivory bone, yellowed teeth, deep violet-black shadows. Eyes, drool and spit glow LIME. Bold dark outline so they read against a pink and orange sky.
Arcade gore, not realistic: a little dark ichor is fine, no puddles of blood.
Avoid known monsters: NO ball with one central eye and eyestalks on top (no Beholder look). NO white eyeball with red veins trailing behind it (no Eye of Cthulhu look). NO octopus, NO jellyfish, NO fish.`;
const SECS=[
 {h:'Sky parts: planets and clouds',p:'Separate sprites. The game moves each one at its own slow speed.',items:[
  {id:'giant',att:'halcyonv3.png',t:'The giant ringed planet',anchor:1,chips:['about 120 px tall','alone on the image'],file:'planet_giant.png',style:PART(120),
   s:`SUBJECT: one huge ringed gas giant in a fantastic sunset sky, seen from the side, alone in the image.
Warm bands of orange, coral, cream and deep red, with swirling storms drawn as flat bands and dithering. Lit from the lower left by a setting sun, so its lower-left edge glows peach-yellow and its upper-right side falls into deep violet shadow. A thin tilted ring of pale gold and coral crossing in front of the planet and passing behind it.
The planet fills most of the image height. Nothing else in the image.
${WORLD}`},
  {id:'planets',att:'halcyonv3.png + planet_giant.png',t:'Smaller planets and moons',chips:['18 to 70 px','5 sprites'],file:'planets_small.png',style:PART(60),
   s:`SUBJECT: five separate small planets and moons in the same style and light as the attached giant planet, in one row with clear space between them:
1. A teal-blue planet with cloud swirls, about 70 px.
2. A small cream moon with a thin tilted coral ring, about 40 px.
3. An orange cratered moon, about 30 px.
4. A deep red moon, about 22 px.
5. A violet moon, about 18 px.
Each lit from the lower left: a peach-yellow lit edge, the rest falling into violet shadow.
${WORLD}`},
  {id:'clouds',att:'halcyonv3.png + planet_giant.png',t:'Sunset cloud streaks',chips:['6 streaks','100 to 220 px long'],file:'cloud_streaks.png',style:PART(14).replace('1-pixel dark outline around every sprite.','No outline.'),
   s:`SUBJECT: six separate long, thin, horizontal cloud streaks lit by a setting sun, each on its own row with clear space between them.
Flat stacked bands with ragged, wispy ends. From top to bottom: two deep violet streaks with magenta undersides, two hot magenta-pink streaks with orange undersides, two orange-coral streaks with yellow undersides.
Each streak between 100 and 220 px long and 5 to 16 px tall. The lit underside is the brightest band.
${WORLD}`}
 ]},
 {h:'Land parts',p:'Placed along the level in layers: far ranges, then cliffs, then the shore at the bottom.',items:[
  {id:'ranges',att:'halcyonv3.png + planet_giant.png',t:'Far mountain ranges',chips:['4 ranges','about 200 × 30 to 60 px'],file:'ranges_far.png',style:PART(50),
   s:`SUBJECT: four separate far-away mountain ranges seen against a sunset, each a wide horizontal silhouette with a flat bottom, stacked in rows with clear space between them.
Hazy violet and blue-violet, lighter near the top. The ridge line catches a thin hot pink-magenta rim light where the sun hits it. A few snowy peaks in pale lilac. Each range about 200 px wide; heights vary from 30 to 60 px.
${WORLD}`},
  {id:'cliffs',att:'halcyonv3.png + ranges_far.png',t:'Near cliffs and peaks',chips:['5 formations','60 to 140 px tall'],file:'cliffs_near.png',style:PART(110),
   s:`SUBJECT: five separate large rock formations that frame an alien sea at sunset, side view, each standing on a flat bottom, in one row with clear space between them:
1. A tall sharp peak, about 140 px.
2. A leaning cliff face, about 110 px.
3. A wide jagged ridge, about 70 px tall.
4. A twin spire, about 120 px.
5. A low rounded rock shelf, about 60 px.
Violet and indigo rock. The side facing the sun (left) has a bright hot pink-magenta and coral rim light; the shadow side is cool teal-blue. Sharp facets drawn in flat bands.
${WORLD}`},
  {id:'shore',att:'halcyonv3.png + cliffs_near.png',t:'Rocky shore (bottom of the screen)',chips:['about 240 × 70 px','tiles left to right'],file:'shore.png',style:LAYER(240,70).replace('drawn at about 240×70 pixels, then shown enlarged','drawn at the SAME pixel size as the attached Halcyon, about 240×70 pixels, then shown enlarged'),
   s:`SUBJECT: the near shore of an alien sea at sunset: a strip of dark rocky ground for the bottom of the screen.
Dark violet and indigo rock and pebbles; the top edge is a broken shoreline where small waves meet the rocks, with teal-blue glints. Warm orange and coral reflections of the sunset on wet stones. A few small dark boulders.
The strip fills the lower part of the image; above the shoreline everything is flat grey (#A0A0A0).
${WORLD}`},
  {id:'spires',att:'halcyonv3.png + cliffs_near.png',t:'Alien spires and ruins',chips:['5 props','20 to 70 px tall'],file:'spires.png',style:PART(50),
   s:`SUBJECT: five separate alien structures that stand on the shore, dark silhouettes against a sunset, in one row with clear space between them, all on the same baseline:
1. A thin tall needle spire, about 70 px.
2. An ancient weathered monolith, older than any city, covered in worn alien carvings that are not letters, about 50 px.
3. An arch of rock, about 40 px.
4. A small domed outpost with two warm amber windows, about 24 px.
5. A broken antenna mast with a blinking amber light, about 45 px.
Deep indigo and violet with a thin magenta rim light on the left side. Only the windows and the light are amber.
${WORLD}`}
 ]},
 {h:'The brood: cosmic horror',p:'Organic, Lovecraft-inspired, and they float or swim through space. Every sheet faces LEFT (they come at the player).',items:[
  {id:'wretch',att:'halcyonv3.png',t:'Wretch (swarm, replaces the Mite)',chips:['about 28 px tall','4 frames','faces left'],file:'wretch.png',style:SPRITE(28,1),
   s:`SUBJECT: the small swarm enemy, a WRETCH: a flying lump of raw flesh, side view, flying LEFT.
A fist-sized knot of pale sickly skin and red muscle with a wide human-like mouth full of crooked yellow teeth at the front (left), three mismatched lime eyes of different sizes above it, and a pair of bat-like wings of thin stretched skin over long finger bones on its back. A short twisted bony tail at the back.
Exactly FOUR frames in one row, same size, same centre line, clear space between them: a wing-beat cycle (wings up, level, down, level); the mouth snaps open in frames 2 and 4. ${FR}
${HORROR}`},
  {id:'shroud',att:'halcyonv3.png + wretch.png',t:'Shroud (weaver, replaces the Drifter)',chips:['about 40 px tall','4 frames','faces left'],file:'shroud.png',style:SPRITE2(40).replace('the Mite creature','the Wretch creature'),
   s:`SUBJECT: a SHROUD: a hovering aberration that drifts in slow waves, side view, moving LEFT.
SILHOUETTE FIRST: TALL and THIN, about twice as tall as it is wide, and see-through: you can see the background between the ribs. NOT a round ball, NO face, NO mouth. An open RIBCAGE of ivory bone standing upright, with no body around it. Inside the ribs hangs a cluster of lime eyes on wet red sinew. Torn sheets of pale skin stretch between the long rib bones and act as wings. A spine hangs below and ends in a hooked bone claw. Strings of dark ichor drip from the lowest ribs.
Exactly FOUR frames in one row, same size, same centre line, clear space between them: the skin wings slowly open and close (open wide, half, folded, half) while the eyes inside look in different directions. ${FR}
${HORROR}`},
  {id:'maw',att:'halcyonv3.png + wretch.png',t:'Maw (spitter, replaces the Spitter)',chips:['about 40 px tall','4 frames','faces left'],file:'maw.png',style:SPRITE2(40).replace('the Mite creature','the Wretch creature'),
   s:`SUBJECT: a MAW: a hovering aberration that is almost all mouth, side view, facing LEFT. SILHOUETTE FIRST: long and HORIZONTAL, pointing forward like a spearhead, clearly different from the round Wretch. It spits glowing lime bile.
A swollen head-sized mass of pale skin and red muscle held up by two small bony wings. The front (left) splits open into FOUR jaws like a flower, each lined with rows of yellowed teeth, with a long purple tongue inside and a lime glow deep in the throat. Small lime eyes cluster at the back of the head. Lime drool hangs from the jaws.
Exactly FOUR frames in one row, same size, same centre line, clear space between them: jaws closed, jaws opening, jaws wide open with a bright lime glow and bile in the throat, jaws closing. ${FR}
${HORROR}`},
  {id:'broodsac',att:'halcyonv3.png + wretch.png',t:'Brood Sac (tank, replaces the Grub)',chips:['about 56 px tall','4 frames','faces left'],file:'broodsac.png',style:SPRITE2(56).replace('the Mite creature','the Wretch creature'),
   s:`SUBJECT: a BROOD SAC: the big, slow tank of the brood, side view, drifting LEFT.
SILHOUETTE FIRST: about TWICE the size of the attached Wretch, wide and egg-shaped, clearly a different animal. NO big face at the front like the Wretch. A huge bloated sac of stretched, see-through pale skin with dark veins. Inside it, the curled shapes of unborn Wretches and glowing lime cysts are visible. Ribs of bone armour wrap around its top. Four long bony insect-like legs on the sides beat thin skin wings. Two small round toothy mouths on its UNDERSIDE and a small cluster of lime eyes low at the front (left). Dark ichor drips from its underside.
Exactly FOUR frames in one row, same size, same centre line, clear space between them: the wings beat (up, level, down, level) and the sac pulses (swells in frames 2 and 4) while the shapes inside shift. ${FR}
${HORROR}`}
 ]}
];