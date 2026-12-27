from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('response',lambda r:e.append(r.url) if r.status>=400 else None)
    g.goto('https://skiba-sun.github.io/site-journey/?z=9');c=g.locator('.char').nth(3);c.click();c.locator('button').nth(1).click();g.evaluate("halfShown=true;S.goal='improve';go('s6')")
    for i,u in((0,'form'),(1,'book')):
        with g.expect_popup() as p: g.locator('#stage .choice').nth(i).click()
        p.value.wait_for_load_state('domcontentloaded');print(p.value.url[:80],p.value.title())
    print(e);b.close()
