from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':960,'height':540});e=[]
    pg.on('pageerror',lambda x:e.append(str(x)));pg.goto('file:///home/claude/zorya-repo/index.html');pg.wait_for_timeout(900);pg.evaluate('()=>startStory()')
    n=0
    for i,dur in enumerate([7.6,6.0,6.2,6.6]):
        for f in range(int(dur*15)):
            t=f/15
            pg.evaluate('([i,t])=>{__zor.M.page=i;__zor.M.mt=t;__zor.M.t=t}',[i,t]);pg.wait_for_timeout(35);pg.screenshot(path=f'/tmp/ember/fr2/{n:04d}.jpg',type='jpeg',quality=90);n+=1
    print(n,e);b.close()
