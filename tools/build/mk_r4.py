# art round 4: layers for an animated intro panel
import html,pathlib
STYLE="16-bit arcade pixel art in the SNES / Sega Genesis style, crisp hard pixel edges, limited palette, dithered shading, detailed and painterly but clearly pixels. "
KEY=" Perfectly flat pure green background (#00FF00), no gradient, no stars, no shadow, no glow spilling into the background, no text, no border."
C=[("intro_limb","1. The limb","Wide image, 3:1 or wider. I bend it along a path, so it must be straight.",
 STYLE+"One single enormous tentacle-like limb of an unknown cosmic being, lying perfectly straight and horizontal across the whole image. The thick cut end touches the left edge, and it tapers evenly to a fine point near the right edge. Only the limb, no body, no head. Deep violet-black hide with ridges, cracks, scars and barnacle-like growths, two rows of uneven pale red suckers along the underside, a thin burning orange rim light along the top edge. Ancient, heavy and unsettling, not cute, not a sea animal, no gore."+KEY),
 ("intro_moon","2. The blood moon","Square image.",
 STYLE+"A large blood-red moon seen straight on, a perfect circle filling about 80 percent of the image. Deep crimson to burnt orange, dark maria patches, craters, a bright amber lit edge on the right and a shadowed left side."+KEY),
 ("intro_clouds","3. Cloud bank","Wide image, 3:1. I drift two copies at different speeds.",
 STYLE+"A long horizontal bank of towering billowing night clouds, filling the lower two thirds from the left edge to the right edge, the bottom edge solid. Deep plum and near-black bodies with warm orange rim light on the upper curves. Sky above is empty."+KEY)]
SAME="Match the attached intro_moon.png and intro_clouds_1.png exactly: the same pixel size, the same chunky hard-edged pixel technique and dithering, the same palette of near-black, deep plum, crimson and burning orange, lit from one side by a strong warm rim light. "
C+=[("intro2_ship","4. Scene 2: Halcyon flies into the deep","Wide image, 16:9. Attach halcyonv3.png, intro_moon.png, intro_clouds_1.png. Make two, with different engine flames.",
 STYLE+SAME+"The spaceship from halcyonv3.png, same design, seen from behind and slightly above in three-quarter view, flying away from the viewer into the distance, banking gently. Two bright engine flames. Only the ship and its flames, large, centred."+KEY),
 ("intro2_wrecks","5. Scene 2: the dead fleet","Wide image, 16:9. Attach halcyonv3.png, intro_moon.png.",
 STYLE+SAME+"Three wrecked sister ships of the one in halcyonv3.png, broken apart and drifting dead, at different sizes and angles, well separated from each other: torn hulls, snapped wings, no engine light, dark with a thin orange rim light."+KEY),
 ("intro3_gaze","6. Scene 3: the dream takes flesh","Wide image, 16:9. Attach gaze_design.png, intro_moon.png, intro_clouds_1.png.",
 STYLE+SAME+"The many-eyed creature from gaze_design.png, same design, repainted as a huge menacing shape seen in three-quarter view facing left and looming forward. Fill every empty eye socket with a wide open eye with a bright red glowing iris. Mostly in shadow, edges burning orange. Do not draw any laser beams."+KEY),
 ("intro3_world","7. Scene 3: the burning world","Square image. Attach intro_moon.png.",
 STYLE+SAME+"A planet seen whole, a perfect circle, cracking apart and burning: glowing lava fissures, a few broken chunks and embers just off one side."+KEY),
 ("intro4_ship","8. Scene 4: Halcyon attacks","Wide image, 16:9. Attach halcyonv3.png, intro_moon.png. Make two, with different engine flames.",
 STYLE+SAME+"The spaceship from halcyonv3.png, same design, in a dramatic low three-quarter front view, charging towards the right and slightly towards the viewer, engines at full burn with long flames."+KEY)]
cards=''.join(f'<article id="{i}"><h2>{t}</h2><p class="hint">{h} Save as <b>{i}.png</b></p><pre>{html.escape(p)}</pre><div class="row"><button type="button">Copy prompt</button><label><input type="checkbox"> Done</label></div></article>' for i,t,h,p in C)
page='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ZORYA art round 4</title>
<style>:root{color-scheme:dark}body{margin:0;background:#0d0b1e;color:#ecebff;font:16px/1.55 system-ui,sans-serif}main{max-width:760px;margin:0 auto;padding:22px 18px}
h1{color:#2ad4c8;margin:0 0 6px}h2{margin:0;font-size:20px;color:#ff9a3c}article{background:#17143a;border:1px solid #2c2760;border-radius:12px;padding:16px;margin:16px 0}article.done{opacity:.5}
pre{white-space:pre-wrap;background:#0d0b1e;border-radius:8px;padding:12px;font:14px/1.5 ui-monospace,monospace}.hint{color:#8f8bbd;margin:4px 0 8px}
.row{display:flex;justify-content:space-between;align-items:center}button{background:#2ad4c8;color:#0d0b1e;border:0;border-radius:8px;padding:10px 16px;font:700 15px system-ui}label{padding:8px}</style></head><body><main>
<h1>ZORYA art round 4</h1><p>Layers for the animated intro. Cards 1 to 3 are done. For cards 4 to 8, attach the files named on each card. Never attach reference or stock pictures. Then drop the files in the chat.</p>
'''+cards+'''</main><script>
const K='zor_art_r4';let st={};try{st=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
document.querySelectorAll('article').forEach(a=>{const c=a.querySelector('input'),b=a.querySelector('button'),p=a.querySelector('pre');
c.checked=!!st[a.id];a.classList.toggle('done',c.checked);
c.onchange=()=>{st[a.id]=c.checked;a.classList.toggle('done',c.checked);try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}};
b.onclick=()=>{const sel=()=>{const r=document.createRange();r.selectNodeContents(p);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected, now copy'};
navigator.clipboard?navigator.clipboard.writeText(p.textContent).then(()=>b.textContent='Copied',sel):sel()}})
</script></body></html>'''
pathlib.Path(__file__).with_name('art_round4_page.html').write_text(page);print('ok')
