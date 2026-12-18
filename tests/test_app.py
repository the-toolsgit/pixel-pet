"""Checks for Pixel Pet. Run from anywhere:

    pip install playwright pillow && playwright install chromium
    python3 tests/test_app.py            # all checks, about 3 minutes
    python3 tests/test_app.py poses      # only those whose name contains "poses"

Pictures go to tests/out/ (not in git). LOOK AT THEM: most bugs in this app are visible, not thrown.
The app's own names (s, me, cat, pal, run, act, pass ...) are global in the page, so a test can use them in evaluate().
"""
import http.server, os, sys, threading, functools, inspect
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "tests", "out"); os.makedirs(OUT, exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT)); threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_port}/"
PETS = ["cat", "dog", "horse", "bear", "bunny", "cow"]
GOOD = "s.v={food:5,fun:4.5,study:4.5,rest:5,clean:5,health:4.9};s.asleep=false;s.poops=[];s.due=[];s.dust=[];s.crumbs=[];s.poopAt=Date.now()+9e8;s.dustAt=Date.now()+9e8;wantsPoop=false;0;"
HOLD = "run((function*(){cat.x=W/2;cat.y=floorY(.62);cat.flip=false;face({pose:'sit',eyes:'open',mouth:'smile',tail:'up'});%s;yield* wait(999)})());0"
errors, failed = [], []

def page(b, when="2026-12-16T13:00", w=390, h=844, scale=1, **kw):
    """A page whose clock starts at `when` (local time in Los Angeles) and runs on from there. __skew jumps ahead, in ms."""
    c = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale, timezone_id="America/Los_Angeles", locale="en-US", service_workers="block", **kw); g = c.new_page()
    g.on("pageerror", lambda e: errors.append(str(e)[:300]))
    g.add_init_script("{const R=Date,off=new R('%s').getTime()-R.now();window.__skew=0;Date=class extends R{constructor(...a){a.length?super(...a):super(R.now()+off+__skew)} static now(){return R.now()+off+__skew}}}" % when)
    g.goto(URL); g.evaluate(GOOD); g.wait_for_timeout(300); return g
def check(ok, text): print(("  ok    " if ok else "  FAIL  ") + text); failed.append(text) if not ok else None
def sheet(name, shots, cols, size):
    s = Image.new("RGB", (cols * size[0], -(-len(shots) // cols) * size[1]))
    for i, f in enumerate(shots): s.paste(Image.open(f).convert("RGB").resize((size[0] - 4, size[1] - 4)), (i % cols * size[0], i // cols * size[1]))
    s.save(os.path.join(OUT, name + ".png")); print("  look:  tests/out/" + name + ".png")
def shot(g, shots, clip=None): f = os.path.join(OUT, f"_{len(shots)}.png"); g.screenshot(path=f, **({"clip": clip} if clip else {})); shots.append(f)
def done(g, script, sec=60):
    g.evaluate("window.__fin=0;run((function*(){yield* %s;__fin=1;yield* wait(999)})());0" % script)
    try: g.wait_for_function("__fin", timeout=sec * 1000); return True
    except Exception: return False

def test_versions(b):
    a = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("VERSION = ")[1].split(";")[0]; c = open(os.path.join(ROOT, "sw.js")).read().split('"pixel-pet-')[1].split('"')[0]
    check(a == c, f"VERSION in index.html ({a}) and CACHE in sw.js ({c}) are the same")

def test_rooms(b):
    shots = []
    for when in ("2026-12-16T13:00", "2026-12-16T20:00", "2027-02-13T13:00", "2027-03-27T13:00", "2027-07-04T21:30", "2026-10-30T20:00", "2027-05-10T13:00", "2027-05-10T21:30"):
        g = page(b, when); g.evaluate(HOLD % ""); g.wait_for_timeout(1500); shot(g, shots); print("  ", when, "holiday:", g.evaluate("holiday(Date.now())") or "none", "dark:", g.evaluate("isDark(Date.now())")); g.close()
    sheet("rooms", shots, 4, (264, 571))

def test_homes(b):
    shots = []
    for when in ("2027-05-10T13:00", "2027-05-10T22:00"):
        g = page(b, when); g.evaluate("s.asleep=false;" + HOLD % "")
        for h in g.evaluate("Object.keys(HOMES)"): g.evaluate(f"s.home='{h}';s.touch=Date.now();0"); g.wait_for_timeout(2300); shot(g, shots)
        g.close()
    sheet("homes", shots, 6, (200, 432))

def test_poses(b):
    g = page(b, scale=2); g.evaluate("s.deco='off';0"); shots = []; clip = {"x": 85, "y": 420, "width": 220, "height": 220}
    for pet in PETS:
        for set_ in ("", "cat.pose='walk0'", "cat.pose='eat0';cat.eyes='down'", "cat.pose='loaf';cat.eyes='shut'", "cat.pose='wave0'", "cat.pose='back'", "cat.arms=[2,2]", "cat.arms=[2,0];cat.light=true;cat.lean=.1", "cat.specs=true;book=true;cat.eyes='down'", "cat.broom=true;cat.pose='wave1'"):
            g.evaluate(f"s.pet='{pet}';" + HOLD % set_); g.wait_for_timeout(120); shot(g, shots, clip)
    sheet("poses", shots, 10, (220, 220)); g.close()

def test_buttons(b):
    g = page(b); key = lambda t: g.locator("nav button", has_text=t)
    for label, k, low in (("Feed", "food", 2), ("Wash", "clean", 1.5), ("Heal", "health", 1)):
        g.evaluate(GOOD + f"s.v.{k}={low};ui()"); key(label).click(); check(g.evaluate(f"s.v.{k}") > low + .5, f"{label} raises {k}"); g.wait_for_timeout(300)
    g.evaluate(GOOD + "s.v.rest=1;ui()"); key("Sleep").click(); check(g.evaluate("s.asleep"), "Sleep puts him to bed"); key("Wake").click(); check(not g.evaluate("s.asleep"), "Wake gets him up")
    g.evaluate(GOOD + "s.v.health=1;ui()"); key("Study").click(); check(not g.evaluate("!!s.school"), "a sick pet does not go to school")
    g.close()

def test_menu(b):
    shots = []
    for when in ("2026-12-16T13:00", "2026-12-16T20:00"):
        g = page(b, when, scale=2); snap = lambda: (g.wait_for_timeout(500), shot(g, shots)); snap(); g.locator("#gear").click(); snap(); g.locator("#to-panel").click(); check(g.evaluate("panel.open&&!$('menu').open"), "the menu opens Settings"); snap()
        g.locator("#panel .back").click(); check(g.evaluate("$('menu').open&&!panel.open"), "back to the menu"); g.locator("#to-shop").click(); snap()
        g.locator("#for-sale button").first.click(); g.locator("#for-sale .good").nth(1).click(position={"x": 20, "y": 20}); snap()
        check(g.evaluate("owns('weights')&&!owns('books')&&owns('lamp')&&$('yours').children.length===2&&$('for-sale').children.length===Object.keys(GOODS).length-2"), "what he gets moves to Already yours"); check(g.evaluate("JSON.parse(localStorage['pixelpet.v1']).owned.join()") == "weights,lamp", "and is saved")
        g.locator("#yours .good").first.click(position={"x": 20, "y": 20}); check(g.evaluate("!owns('weights')&&owns('lamp')&&$('yours').children.length===1"), "a tap under Already yours puts it back in the shop")
        g.locator("#shop .done").click(); check(g.evaluate("SHEETS.every(d=>!d.open)"), "Done closes it"); g.close()
    sheet("menu", shots, 5, (390, 844))

def test_goods(b):
    """Only what is bought is used and shown."""
    g = page(b, "2027-05-10T13:00"); g.evaluate("for(const k of ['training','reading','dancing','toying','sweeping','listening','phoning'])eval('window.__'+k+'=0;{const o='+k+';'+k+'=function*(){__'+k+'++;yield* o()}}');0")
    count = "(own=>{s.owned=own;__training=__reading=__dancing=__toying=__sweeping=__listening=__phoning=0;radio.on=true;for(let i=0;i<1500;i++){lovedAt=askedAt=T;try{idle().next()}catch{}}return [__training,__reading,__dancing,__toying,__sweeping,__listening,__phoning].map(n=>n>0)})"
    check(g.evaluate(count, []) == [False] * 7, "without anything bought he uses none of it")
    for i, own in enumerate((["weights"], ["books"], ["radio"], ["duck"], ["broom"], ["headphones"], ["phone"])): r = g.evaluate(count, own); check(r == [j == i for j in range(7)], f"with {own[0]} only that is added")
    can = "(own=>{s.owned=own;return ['sing','story','photo'].map(k=>together(false).includes(k)).concat(together(true).includes('story'))})"
    check([g.evaluate(can, o) for o in ([], ["radio"], ["books"], ["phone"])] == [[False] * 4, [True, False, False, False], [False, True, False, True], [False, False, True, False]], "friends sing only with the radio, read only with the books and take pictures only with the phone")
    g.evaluate(count, ["radio"]); check(g.evaluate("(()=>{__dancing=0;radio.on=false;for(let i=0;i<1500;i++){lovedAt=askedAt=T;try{idle().next()}catch{}}return __dancing})()") == 0 and not g.evaluate("radio.on"), "with the radio off he does not dance, and alone he never switches it on")
    check(g.evaluate("s.owned=[],!lampThere()") and g.evaluate("s.owned=['lamp'],lampThere()"), "the lamp is there when it is bought"); g.close()
    g = page(b, "2026-12-16T13:00"); g.evaluate("s.owned=['lamp','duck','car','radio','broom','headphones','phone'];0"); check(g.evaluate("lampThere()&&festive(Date.now())"), "also at Christmas")
    for script in ("toying()", "toying()", "dancing()", "listening()", "phoning('photo')", "phoning('call')", "phoning('video')", "sweeping()", "swat()"): g.evaluate(GOOD + "radio.on=true;radio.until=0;radio.next=T;0"); check(done(g, script, 90), script + " ends"); check(g.evaluate("!carry&&TOYS.every(q=>!q.out)&&!me.phone&&!me.headset&&!me.broom&&!ringing"), "everything is back in its place")
    g.close()

def test_dinner(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.v.food=1;s.v.health=1;openSheet('shop');0"); check(g.evaluate("$('treats').querySelector('button').disabled"), "no chef while he is sick"); g.evaluate("s.v.health=5;showShop();window.__t=T;0")
    g.locator("#treats button").first.click(); g.wait_for_function("!!dinner?.chef", timeout=5000); check(g.evaluate("!$('shop').open&&s.chef&&s.cooks"), "bought: the chef comes at once, and from now on my pet can cook for a friend"); g.wait_for_function("dinner.table&&dinner.noBed&&me.wear==='tux'", timeout=15000); check(True, "a table instead of the bed, and a tuxedo")
    g.locator("nav button", has_text="Sleep").click(); check(g.evaluate("!s.asleep&&!!dinner"), "buttons do not interrupt it"); g.evaluate("save();0"); g.reload(); g.wait_for_function("!!dinner?.chef", timeout=8000); check(True, "after a restart the dinner starts again"); g.evaluate("window.__t=T;0")
    g.wait_for_function("dinner&&!dinner.chef", timeout=60000); t = g.evaluate("T-__t"); check(38 < t < 41.5, f"it takes 40 seconds ({t:.1f})"); check(g.evaluate("s.v.food>4.8&&!dinner.noBed&&!me.wear&&!s.chef"), "he is full, the bed is back, the tuxedo is off")
    g.wait_for_function("me.pose==='belly'", timeout=10000); a = g.evaluate("T"); g.wait_for_function("me.pose!=='belly'", timeout=40000); t = g.evaluate("T") - a; check(19 < t < 22, f"belly up for 20 seconds ({t:.1f})"); g.wait_for_timeout(300); check(g.evaluate("!dinner"), "then life goes on"); g.close()

def test_tricks(b):
    for key, flag, sign, what in (("magic", "tricks", "JSON.stringify(me.extra||'').includes('tophat')", "magic tricks in the top hat"), ("mask", "masks", "JSON.stringify(pal.extra||'').includes('mask')&&JSON.stringify(me.extra||'').includes('mask')", "face masks for both")):
        g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'", timeout=25000); check(not g.evaluate(f"together(false).includes('{key}')"), f"no {key} before the show was bought")
        g.evaluate(f"s.{flag}=true;for(const k in SCENES)if(k!=='{key}')SCENES[k]=SCENES['{key}'];window.__t=0;0"); check(g.evaluate(f"together(false).includes('{key}')"), "then it is one of the things they do together")
        g.wait_for_function(sign, timeout=60000); g.evaluate("window.__t=T;0"); check(True, what); g.wait_for_timeout(1500); g.screenshot(path=os.path.join(OUT, f"friend_{key}.png"))
        g.wait_for_function("!me.extra&&!pal?.extra", timeout=40000); t = g.evaluate("T-__t"); check(t < 22, f"and it is short ({t:.0f} s)"); g.close()

def test_swipe(b):
    g = page(b, "2027-05-10T13:00", has_touch=True)
    swipe = """async([id,dy])=>{const d=$(id),r=d.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+30,T0=(yy)=>new Touch({identifier:1,target:d,clientX:x,clientY:yy});d.dispatchEvent(new TouchEvent('touchstart',{touches:[T0(y)],bubbles:true,cancelable:true}));for(let i=1;i<=6;i++){d.dispatchEvent(new TouchEvent('touchmove',{touches:[T0(y+dy*i/6)],bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,60))}d.dispatchEvent(new TouchEvent('touchend',{touches:[],bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,400));return d.open}"""
    for id in ("menu", "shop", "panel"):
        g.evaluate(f"openSheet('{id}');0"); g.wait_for_timeout(400); check(g.evaluate(swipe, [id, 20]), f"{id}: a small pull down leaves it open"); check(not g.evaluate(swipe, [id, 220]), f"{id}: swiped down, it closes")
    g.close()

def test_birthday(b):
    g = page(b, "2027-05-10T13:00"); g.mouse.click(200, 600); g.evaluate(GOOD + "s.owned=['bed','tv'];s.exps=[];openSheet('shop');0"); g.locator("#treats .good", has_text="Birthday party").locator("button").click(); g.wait_for_function("dinner?.kind==='bday'", timeout=5000); check(True, "the birthday party is in the shop and starts")
    g.wait_for_function("dinner.t>3", timeout=10000); check(g.evaluate("dinner.noBed&&dinner.tidy&&dinner.table===1"), "the bed, the TV, the bowl and the toy go, the long table comes")
    for t, js, what in ((9, "dinner.actors.filter(q=>!q.hidden).length===4&&dinner.gifts===0", "all four friends come in together"), (19.4, "dinner.actors.filter(q=>!q.hidden).length===4&&dinner.gifts===4&&dinner.food===1", "four friends came with four gifts, and they eat"), (43.4, "dinner.cake===1", "the aliens brought the cake"), (66, "dinner.planet===1&&document.documentElement.classList.contains('planet')&&getComputedStyle($('gear')).visibility==='hidden'", "they are on another planet, and the menu button hides"), (78.3, "dinner.actors.some(q=>q.what==='alien'&&q.say?.what==='Oops!')", "the alien says Oops!"), (88, "!dinner.planet&&dinner.table===1", "and home again")):
        g.evaluate(f"T+=Math.max(0,{t}-dinner.t);0"); g.wait_for_timeout(300); check(g.evaluate(js), what)
    g.evaluate("T+=200;0"); g.wait_for_function("!s.show", timeout=20000); check(g.evaluate("s.exps.includes('bday')&&!s.keeps&&!dinner?.noBed"), "it is listed under Experiences, and the room is back"); g.close()
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.exps=['magic','bday'];s.owned=['bed','tv','lamp'];run((function*(){cat.x=60;cat.y=floorY(.5);face({pose:'sit'});yield* wait(999)})());0"); g.wait_for_timeout(300)
    g.evaluate("openSheet('menu');0"); g.locator("#to-items").click(); g.wait_for_timeout(400); check(g.evaluate("$('items').open&&$('keeps').children.length===3"), "Items in the menu shows the things bought"); g.screenshot(path=os.path.join(OUT, "items.png")); g.evaluate("$('items').close();openSheet('menu');0"); g.locator("#to-exps").click(); g.wait_for_timeout(400); check(g.evaluate("$('exps-sheet').open&&$('exps').children.length===2"), "Experiences shows the experiences bought"); g.screenshot(path=os.path.join(OUT, "experiences.png")); g.close()
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.exps=['bday'];s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'", timeout=25000); check(g.evaluate("together(false).includes('planet')"), "with a friend he may show the little planet")
    g.evaluate("for(const k in SCENES)if(k!=='planet')SCENES[k]=SCENES.planet;0"); g.wait_for_function("galaxy>.9", timeout=60000); check(True, "the window shows the other planet"); g.screenshot(path=os.path.join(OUT, "snippet_planet.png")); g.wait_for_function("galaxy<.1&&!me.orb", timeout=30000); check(True, "and then the garden again"); g.close()

def test_cook(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'", timeout=25000); check(not g.evaluate("together(false).includes('cook')"), "no cooking before a chef dinner was bought"); g.evaluate("s.cooks=true;0"); check(g.evaluate("together(false).includes('cook')"), "then he sometimes cooks for a friend")
    g.evaluate("for(const k in SCENES)if(k!=='cook')SCENES[k]=SCENES.cook;s.v.food=3;window.__t=T;0"); g.wait_for_function("!!kitchen&&me.wear==='chef'", timeout=60000); check(True, "a cooking cart comes out and he puts on the chef's clothes")
    g.wait_for_function("kitchen?.fire>0", timeout=15000); check(True, "he cooks in the pan"); g.wait_for_function("kitchen&&kitchen.eaten>.3&&!kitchen.carried", timeout=20000); check(True, "and serves it to his friend, who eats")
    g.wait_for_function("!kitchen", timeout=20000); check(g.evaluate("s.v.food<3.2&&me.wear===''"), "my pet does not eat it, and the cart and the clothes are gone"); g.evaluate("me.say=null;play('happy');play('pet');play('click');0"); g.wait_for_timeout(300); g.close()

def test_spill(b):
    for study, lo, hi, name in [(5, 1, 2, "a smart one"), (3, 4, 4, "an ordinary one"), (.5, 8, 8, "a slow one")]:
        g = page(b, "2027-05-10T13:00", scale=2); g.evaluate(GOOD + f"s.v.study={study};s.v.food=2;run(eating());0"); g.wait_for_function("s.crumbs.length>0", timeout=15000); g.wait_for_timeout(400); n = g.evaluate("s.crumbs.length"); check(lo <= n <= hi, f"{name} spills {n} bits of food")
        g.evaluate("run(eating());0"); g.wait_for_function(f"s.crumbs.length>{n}", timeout=15000); g.wait_for_timeout(1500); g.screenshot(path=os.path.join(OUT, f"spill_{study}.png")); g.close()

def test_movie(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "openSheet('shop');0"); check(g.evaluate("[...$('treats').querySelectorAll('.good span')].some(e=>e.textContent==='Movie night')"), "Movie night is in the shop"); g.evaluate("$('shop').close();s.show='movie';startShow();window.__t=T;0")
    g.wait_for_function("dinner?.t>9.8", timeout=15000); check(g.evaluate("dinner.actors.length===4&&dinner.actors.every(q=>q.quilt===1)"), "four friends come, each with a blanket"); g.wait_for_function("dinner?.t>16", timeout=15000); check(g.evaluate("dinner.buckets&&!!dinner.screen"), "popcorn for all, and the film starts")
    g.wait_for_function("dinner?.t>55", timeout=50000); check(g.evaluate("dinner.spook>.9&&dinner.dim2>.5&&dinner.glare>.8"), "the scary part: the window goes dark, the room dims, the TV glares"); g.wait_for_function("dinner?.t>70.4", timeout=20000); check(g.evaluate("dinner.black===1"), "the lights go out")
    g.wait_for_function("dinner?.t>75", timeout=10000); check(g.evaluate("dinner.black===0&&dinner.spook<.01&&room.style.transform===''"), "they come back, the window is normal again"); g.wait_for_function("!dinner||dinner.kind!=='movie'", timeout=30000); t = g.evaluate("T-__t")
    check(91 < t < 96, f"about 93 seconds ({t:.1f})"); check(g.evaluate("s.litter.length") >= 8, "cups and popcorn are left on the floor"); g.close()

def test_laptop(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['laptop'];0"); check(g.evaluate("GOODS.laptop.name==='Laptop'"), "a laptop in the shop")
    g.evaluate("window.__s=s.v.study=3;run(laptopping());0"); g.wait_for_function("me.typing&&me.laptop===1", timeout=20000); check(g.evaluate("Math.abs(me.x-(bed.x-2))<1"), "he types on his bed")
    if g.evaluate("audio&&audio.state==='running'"): g.wait_for_timeout(2000); check(g.evaluate("keysI>3"), "the keys sound")
    g.evaluate("T+=200;0"); g.wait_for_function("!me.laptop", timeout=30000); check(g.evaluate("s.v.study>__s"), "then he closes it, a little smarter"); g.close()
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['laptop'];run((function*(){cat.x=60;cat.y=floorY(.8);face({pose:'sit'});yield* wait(999)})());0"); g.wait_for_timeout(300)
    q = g.evaluate("(()=>{const r=room.getBoundingClientRect(),[a,c]=slotAt('laptop');return [r.left+a/W*r.width,r.top+(c-1)/(H+EX)*r.height]})()"); g.mouse.click(*q); g.wait_for_function("carry==='laptop'||me.laptop>0", timeout=20000); check(True, "a tap on the laptop on the cabinet: he takes it")
    check(g.evaluate("!GOODS.headphones"), "no headphones in the shop any more"); g.close()

def test_paintings(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=[];0"); check(g.evaluate("['supper','mona','starry','scream','gothic'].every(k=>GOODS['p_'+k])"), "five famous paintings in the shop, each on its own")
    g.evaluate("openSheet('shop');0"); g.locator("#for-sale .good", has_text="Mona Lisa").click(); check(g.evaluate("hung()==='p_mona'"), "the one bought goes on the wall")
    g.evaluate("$('shop').close();s.owned.push('p_scream');s.hang='p_scream';0"); g.wait_for_timeout(300); q = g.evaluate("(()=>{const r=room.getBoundingClientRect(),[a,c,w,h]=artBox();return [r.left+(a+w/2)/W*r.width,r.top+(c+h/2)/(H+EX)*r.height]})()"); g.mouse.click(*q); check(g.evaluate("hung()==='p_mona'"), "a tap on it hangs the next one he has")
    for k in ("supper", "starry", "gothic"): g.evaluate(f"s.owned.push('p_{k}');s.hang='p_{k}';0"); g.wait_for_timeout(200)
    g.screenshot(path=os.path.join(OUT, "paintings.png")); g.close()

def test_tv(b):
    g = page(b, "2027-05-10T13:00"); n = "(own=>{s.owned=own;tv.on=false;let n=0;const o=watching;watching=function*(){n++};for(let i=0;i<800;i++){lovedAt=askedAt=T;try{idle().next()}catch{}}watching=o;return n})"
    check(g.evaluate(n, []) == 0 and g.evaluate(n, ["tv"]) > 40, "he watches TV only when there is one, and often"); check(not g.evaluate("together(false).includes('watch')||0") if g.evaluate("s.owned=[],1") else False, "friends watch only when there is one")
    g.evaluate(GOOD + "s.owned=['tv'];Object.assign(ball,{x:66,y:floorY(.95),z:0,vx:0,vy:0,vz:0});run((function*(){cat.x=50;cat.y=floorY(.5);face({pose:'sit'});yield* wait(999)})());0"); g.wait_for_timeout(300); q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+6/W*r.width,r.top+(tvY()-13)/(H+EX)*r.height]})()")
    g.mouse.click(*q); check(g.evaluate("tv.on"), "a tap switches it on"); g.wait_for_function("me.aside&&Math.abs(me.x-30)<1", timeout=20000); check(True, "he comes, sits in front of it and looks at it"); shot(g, [])
    g.evaluate("act.feed();0"); g.wait_for_timeout(200); check(g.evaluate("!me.aside&&tv.on"), "a button calls him away"); g.evaluate(GOOD + "run((function*(){})());0"); g.wait_for_function("me.aside", timeout=40000); check(True, "he goes back while it is on")
    g.mouse.click(*q); check(not g.evaluate("tv.on"), "a tap switches it off"); g.evaluate("s.v.study=4;0"); a = g.evaluate("T"); check(done(g, "watching()", 170), "watching ends by itself"); a = g.evaluate("T") - a; check(118 < a < 140, f"after 2 minutes ({a:.0f} s with the way there)"); k = 4 - g.evaluate("s.v.study"); print(f"   Smarts lost, with the usual forgetting: {k:.2f}"); check(.95 < k < 1.25, "and it costs him Smarts"); check(not g.evaluate("tv.on"), "and he switches it off"); g.close()
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['tv'];for(const k in SCENES)if(k!=='watch')SCENES[k]=SCENES.watch;act.friend();0"); g.wait_for_function("tv.on&&pal&&pal.aside&&me.aside", timeout=60000); check(True, "a friend watches with him"); g.close()

def test_calls(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['phone'];0"); k = g.evaluate("(()=>{const n={photo:0,video:0,call:0,incoming:0};for(let i=0;i<50;i++)n[['video','photo','call','incoming','video','call','incoming'][callNo++%7]]++;let c=0;const o=phoning;phoning=function*(){c++};for(let i=0;i<2000;i++){lovedAt=askedAt=T;try{idle().next()}catch{}}phoning=o;return [n,(c/20).toFixed(1)]})()"); print("   turns of 50:", k[0], "share of what he does:", k[1] + "%"); check(k[0]["incoming"] >= 12, "his friends call him too"); g2 = page(b, "2027-05-10T13:00"); g2.evaluate(GOOD + "s.owned=['phone'];run(phoning('incoming'));0"); g2.wait_for_function("buzz>0", timeout=5000); g2.wait_for_timeout(500); g2.screenshot(path=os.path.join(OUT, "ringing.png")); g2.wait_for_function("!buzz&&!!me.phone", timeout=30000); check(True, "the phone rings on its stand, he runs and answers"); g2.close(); check(k[0]["video"] + k[0]["call"] + k[0]["incoming"] > 30, "mostly calls"); g.close()
    for r, name in ((0, "video call"), (.99, "video call")):
        g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['phone'];{const R=Math.random,o=SCENES.ring;SCENES.ring=function*(){const q=o();Math.random=()=>%s;try{const f=q.next();Math.random=R;if(!f.done)yield}finally{Math.random=R}yield* q}};for(const k in SCENES)if(k!=='ring')SCENES[k]=SCENES.ring;act.friend();0" % r)
        g.wait_for_function("ringing&&ringing.talk", timeout=60000); check(g.evaluate("!ringing||(ringing.kind!==pal.kind&&ringing.kind!==as(me,kindOf))"), name + " to a third friend"); g.wait_for_timeout(500); g.screenshot(path=os.path.join(OUT, f"{name.replace(' ', '_')}.png")); g.wait_for_function("!me.phone&&!ringing&&!carry", timeout=60000); check(True, "and it ends, the phone is back"); g.close()

def test_shows(b):
    JS = """async()=>{const keep=audio,out={};for(const k of Object.keys(STING)){const off=new OfflineAudioContext(1,44100*9,44100);audio=off;STING[k](.05,1);const b=(await off.startRendering()).getChannelData(0);let pk=0;for(const v of b)pk=Math.max(pk,Math.abs(v));out[k]=+pk.toFixed(3)}audio=keep;return out}"""
    for n, (key, title, secs, good) in enumerate((("magic", "Magic show", 102, "s.v.fun>3.5"), ("spa", "Spa day", 72, "s.v.clean>4.8"), ("party", "Dance party", 108.9, "s.v.fun>4&&s.litter.length>=8"))):
        g = page(b, "2027-05-10T13:00")
        if not n: loud = g.evaluate(JS); print("   loudest moment of each sound:", loud); check(max(loud.values()) < .16, "no sound is too loud")
        g.evaluate(GOOD + "s.v.fun=2;s.v.clean=2;s.poopAt=Date.now()+9e8;openSheet('shop');0"); g.locator("#treats .good", has_text=title).locator("button").click(); g.wait_for_function(f"dinner?.kind==='{key}'", timeout=5000); check(g.evaluate(f"!$('shop').open&&s.show==='{key}'"), title + ": starts as soon as it is bought")
        g.locator("nav button", has_text="Feed").click(); g.mouse.click(200, 600); check(g.evaluate(f"dinner?.kind==='{key}'"), "nothing interrupts it"); g.wait_for_timeout(3000); g.evaluate("save();0"); g.reload(); g.wait_for_function(f"dinner?.kind==='{key}'", timeout=8000); check(True, "after a restart it begins again"); g.evaluate("s.v.fun=2;s.v.clean=2;window.__t=T;0")
        if key == "magic": g.evaluate("window.__sky=0;{const o=skySong;skySong=(...a)=>{__sky++;return o(...a)}};0"); g.wait_for_function("dinner.t>7", timeout=20000); check(g.evaluate("dinner.noBed"), "first of all the bed and the TV float away and are gone"); check(g.evaluate("!!wand"), "music plays under the tricks"); g.wait_for_function("dinner.t>50", timeout=90000); check(g.evaluate("dinner.sky===1&&document.documentElement.classList.contains('sky')"), "up in the sky"); check(g.evaluate("window.__sky===1"), "with its music"); g.wait_for_function("dinner.t>66", timeout=60000); check(g.evaluate("dinner.sky===0"), "home again")
        if key == "party":
            g.wait_for_function("dinner.t>12", timeout=30000); check(g.evaluate("audio.state==='running'&&!!gig"), "the party song plays"); off = []
            for _ in range(8): g.wait_for_timeout(700); off.append(g.evaluate("Math.abs((audio.currentTime-gig.zero)-(dinner.t-9))"))
            check(max(off) < .15, f"music and dancing keep together (at most {max(off):.2f} s apart)"); check(g.evaluate("PTRACK instanceof AudioBuffer&&Math.abs(PTRACK.duration-93.5)<.3"), "it is the owner's song, cut to 93.5 s"); check(g.evaluate("Math.abs(pwarp(40.76,0)-39.82)<.01&&Math.abs(pwarp(93.2,0)-82.65)<.01&&Math.abs(pwarp(pwarp(70,0),1)-70)<.01"), "Jump! on the first drop, the finale on the big drop")
        g.wait_for_function("!s.show", timeout=150000); t = g.evaluate("T-__t"); check(abs(t - secs) < 1.5, f"it takes {secs} seconds ({t:.1f})"); check(g.evaluate(good), "and does him good"); g.wait_for_function("!dinner", timeout=15000); check(g.evaluate("!me.wear&&!me.extra&&!me.hidden&&!me.fluff&&!me.arms&&!gig&&!wand&&!document.documentElement.classList.contains('sky')"), "afterwards everything is as before")
        if key == "party":
            k = g.evaluate("s.litter.length"); g.wait_for_function(f"s.litter.length<{k}", timeout=60000); check(True, "he sighs and begins to clean up"); g.evaluate("run((function*(){cat.x=38;cat.y=floorY(.05);face({pose:'sit'});yield* wait(999)})());s.litter=[[20,.7,0],[50,.8,1]];0"); g.wait_for_timeout(200)
            q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+20/W*r.width,r.top+(floorY(.7)-2)/(H+EX)*r.height]})()"); g.mouse.click(*q); check(g.evaluate("s.litter.length") == 1, "a tap takes a piece away"); g.evaluate("s.owned=['roomba'];s.poops=[];s.dust=[];s.crumbs=[];0"); g.wait_for_function("!s.litter.length", timeout=60000); check(True, "the roomba takes the rest")
            g.evaluate("s.owned=['broom'];s.litter=[[20,.7,0],[50,.8,1]];0"); check(done(g, "tidying(3)", 90) and g.evaluate("!s.litter.length&&!me.broom"), "with the broom he sweeps it up and puts the broom back"); g.evaluate("s.litter=[[20,.7,0]];act.wash();0"); check(g.evaluate("!s.litter.length"), "Wash clears it too")
        g.close()

def test_cabinet(b):
    g = page(b, "2027-05-10T13:00"); spot = "(k=>{const r=room.getBoundingClientRect(),[a,c]=slotAt(k);return [r.left+a/W*r.width,r.top+(c-3)/(H+EX)*r.height]})"; hold = "run((function*(){cat.x=16;cat.y=floorY(.8);face({pose:'sit'});yield* wait(999)})());"
    g.evaluate(GOOD + "s.owned=['radio','duck','car','weights','headphones','phone'];" + hold + "0"); g.wait_for_timeout(300); tap = lambda k: (g.mouse.click(*g.evaluate(spot, k)), g.wait_for_timeout(200))
    tap("radio"); check(g.evaluate("playing()&&!radio.until"), "a tap switches the radio on"); g.evaluate("window.__n=0;{const o=groove;groove=(...a)=>{__n++;o(...a)}};0"); g.wait_for_timeout(3000); n = g.evaluate("__n"); check(18 < n < 28, f"it plays music on a steady beat ({n} steps in 3 s)"); g.evaluate("T+=60;0"); g.wait_for_timeout(300); check(g.evaluate("playing()"), "and stays on")
    g.evaluate(hold + "0"); tap("radio"); g.evaluate("__n=0"); g.wait_for_timeout(1500); check(g.evaluate("!playing()&&__n===0"), "another tap switches it off")
    for k in ("duck", "car", "weights", "headphones", "phone"): g.evaluate(hold + "0"); tap(k); g.wait_for_function(f"carry==='{k}'", timeout=20000); check(True, f"a tap on {k}: he comes to fetch it"); g.evaluate(hold + "0"); g.wait_for_timeout(100); check(g.evaluate("!carry"), "and puts it down when he is called away"); g.evaluate("for(const q of TOYS)q.out=false;0")
    g.evaluate(GOOD + "SCENES.talk=SCENES.toss=SCENES.tag=SCENES.hangout=SCENES.story=SCENES.sing;act.friend();0"); g.wait_for_function("playing()&&radio.until>T", timeout=60000); a = g.evaluate("radio.until-T"); check(28 < a <= 30.1, f"with a friend the pets switch it on for 30 s ({a:.0f})"); g.evaluate("SCENES.sing=function*(){yield* wait(99)};0"); g.wait_for_function("!playing()", timeout=40000); check(True, "and it goes off by itself"); g.close()
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=Object.keys(GOODS);0")
    print("   share of what he does by himself:", g.evaluate("(()=>{const n={},o={};let c=0;for(const k of ['toying','training','reading','petted']){}eval('toying=function*(){__a++};training=function*(){__b++};reading=function*(){__c++}');window.__a=window.__b=window.__c=0;for(let i=0;i<6000;i++){lovedAt=askedAt=T;try{idle().next()}catch{}}return [__a/60,__b/60,__c/60].map(v=>v.toFixed(1)+'%')})()")); g.close()

def test_tidy(b):
    for k, use in (("headphones", "listening()"), ("phone", "phoning('call')"), ("weights", "training()")):
        g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + f"s.owned=['{k}'];run({use});0"); g.wait_for_function({"headphones": "me.headset", "phone": "me.phone==='ear'", "weights": "me.arms&&!me.light"}[k], timeout=40000); check(g.evaluate("!canJoin()"), f"{k}: a friend waits until he is done")
        g.evaluate("run(petted());0"); g.wait_for_timeout(300); check(g.evaluate(f"left&&left.key==='{k}'&&!(STORE.includes('{k}')?inStore:onTop)('{k}')"), f"called away, he lays the {k} on the floor"); shot(g, []); g.wait_for_function(f"carry==='{k}'", timeout=40000); g.wait_for_function(f"!left&&!carry&&(STORE.includes('{k}')?inStore:onTop)('{k}')", timeout=40000); check(g.evaluate(f"Math.abs(me.x-slotAt('{k}')[0])<3"), "and then brings it back to the cabinet himself"); g.close()

def test_behind(b):
    """Nobody and nothing hides behind the TV."""
    g = page(b, "2027-05-10T13:00"); g.evaluate("s.owned=['tv'];save();0"); g.reload(); g.wait_for_timeout(600); check(g.evaluate("ball.x>17&&ball.x<26&&ball.y>tvY()"), "the toy lies in front of the TV, a little to the right"); shot(g, [])
    g.evaluate("Object.assign(ball,{x:30,y:floorY(.6),vx:-60,vz:0});0"); g.wait_for_timeout(1500); check(g.evaluate("ball.x>=17"), "and does not roll behind it")
    g.evaluate(GOOD + "s.poopAt=Date.now()+9e8;s.lastVisit=Date.now();window.__h=0;window.__n=0;act.friend();0"); g.evaluate("setInterval(()=>{for(const q of [me,...(pal?[pal]:[])]){__n++;if(q.x>-8&&q.x<20&&q.y<tvY()-1&&q.y>tvY()-27)__h++}},100);0"); g.wait_for_timeout(60000); g.evaluate("act.friend();0"); g.wait_for_function("!pal", timeout=40000)
    n = g.evaluate("[__h,__n]"); check(n[0] <= n[1] * .01, f"a whole visit: behind the TV {n[0]} of {n[1]} moments"); g.close()

def test_roomba(b):
    g = page(b, "2027-05-10T13:00"); hold = "run((function*(){cat.x=38;cat.y=floorY(.5);face({pose:'sit'});yield* wait(999)})());"; dirt = "s.poops=[[.3,.8]];s.dust=[[20,.4,1],[60,.6,2]];s.crumbs=[[1,2,0],[-6,3,1]];"
    g.evaluate(GOOD + hold + dirt + "0"); g.wait_for_timeout(500); check(not g.evaluate("bot.out"), "no robot before it is bought"); g.evaluate("s.owned=['roomba'];0"); g.wait_for_timeout(300)
    q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+bot.x/W*r.width,r.top+(bot.y-2)/(H+EX)*r.height]})()"); g.mouse.click(*q); check(g.evaluate("bot.out"), "a tap sends it off"); g.wait_for_timeout(1500); shot(g, [])
    g.wait_for_function("!bot.out", timeout=40000); check(g.evaluate("!s.poops.length&&!s.dust.length&&!s.crumbs.length"), "it cleans poop, dust bunnies and spilled food and goes back to its dock")
    auto = "(([p,d,c])=>{s.crumbs=c?[[1,1,0]]:[];s.poops=p?[[.3,.8]]:[];s.dust=Array.from({length:d},(_,i)=>[14+i*12,.5,1]);bot.out=false;bot.at=0;const t=T;let on=false;for(let i=0;i<100&&!on;i++){T+=1;botStep();on=bot.out}T=t;bot.out=false;bot.at=0;return on})"
    for args, want in (([0, 1, 0], False), ([0, 2, 0], True), ([1, 0, 0], True), ([0, 0, 1], True)): check(g.evaluate(auto, args) == want, f"{args[0]} poop, {args[1]} dust bunnies, {args[2]} spilled food: " + ("starts by itself" if want else "stays"))
    g.close()

def test_v117(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.owned=['bed','roomba','books'];run((function*(){cat.x=20;cat.y=floorY(.9);face({pose:'sit'});yield* wait(999)})());0"); g.wait_for_timeout(300)
    inside = "(()=>{const t=T;let n=0,hit=0,back=0,trips=0;const core=(x,y)=>((x-bed.x)/21)**2+((y-bed.y+1.5)/7.5)**2<1,f=y=>(y-floorY(0))/(floorY(1)-floorY(0));const jobs=[[[.3,.6]],[[.9,.15]],[[.55,.95]],[[.85,.7]],[[.1,.3]],'d',[bed.x+3,f(bed.y-9)],[bed.x-24,f(bed.y)],[bed.x+20,f(bed.y+8)],[bed.x-5,f(bed.y+9)]];for(const p of jobs){if(p==='d')continue;trips++;s.dust=[];s.poops=[];s.crumbs=[];s.litter=[];if(Array.isArray(p[0]))s.poops=p;else s.dust=[[p[0],p[1],1]];bot.out=false;startBot();for(let i=0;i<6000&&bot.out;i++){T+=1/60;dt=1/60;botStep();n++;if(bot.lift>.05||core(bot.x,bot.y))hit++}if(!bot.out&&!s.poops.length&&!s.dust.length)back++}T=t;return [n,hit,back,trips]})()"
    k = g.evaluate(inside); check(k[1] == 0 and k[2] == k[3], f"the roomba goes around the bed and finishes every trip, dirt near the bed too ({k[2]} of {k[3]}, {k[1]} steps over the bed)")
    k = g.evaluate("(()=>{const t=T;s.poops=[];s.litter=[[bed.x+4,(bed.y-floorY(0))/(floorY(1)-floorY(0)),0]];bot.out=false;startBot();let up=0;for(let i=0;i<6000&&bot.out;i++){T+=1/60;dt=1/60;botStep();up=Math.max(up,bot.lift)}T=t;return [up,s.litter.length,bot.out]})()"); check(k[0] > .9 and k[1] == 0 and not k[2], "with something on the bed it climbs up, cleans it and comes back")
    q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+(winX()+33)/W*r.width,r.top+(winY()+12)/(H+EX)*r.height]})()"); g.mouse.click(*q); g.wait_for_timeout(200); check(g.evaluate("jig('books')!==0||T-jiggle.books<.5"), "a tap on the books makes them shake")
    g.wait_for_function("bookOut", timeout=20000); check(True, "he takes a book from the shelf"); g.wait_for_function("book", timeout=20000); check(True, "and reads it"); g.close()

def test_taps(b):
    g = page(b); tap = lambda x, y: (g.mouse.click(*g.evaluate(f"(()=>{{const r=room.getBoundingClientRect();return [r.left+({x})/W*r.width,r.top+({y})/(H+EX)*r.height]}})()")), g.wait_for_timeout(60))
    still = "run((function*(){cat.x=38;cat.y=floorY(.5);face({pose:'sit'});yield* wait(999)})());ball.x=8;ball.y=floorY(.9);"
    for side in (-1, 1):
        for dx, dy in ((0, 0), (-7, 0), (7, 0), (0, 4), (0, -8), (-6, -5), (6, -5)):
            g.evaluate(GOOD + still + f"s.dust=[[{38 + side * 11},.5,1]];0"); g.wait_for_timeout(60); tap(38 + side * 11 + dx, f"floorY(.5)-4+{dy}"); check(g.evaluate("s.dust.length") == 0, f"a tap {dx},{dy} from a dust bunny beside the pet ({side}) takes it away")
    g.evaluate(GOOD + still + "s.dust=[[49,.5,1]];window.__p=0;{const o=petted;petted=function*(){__p++;yield* o()}};0"); g.wait_for_timeout(60); tap(37, "floorY(.5)-13"); check(g.evaluate("s.dust.length===1&&__p===1"), "a tap on the pet's head still pets him"); g.close()

def test_activities(b):
    g = page(b)
    for script, pre in (("dancing()", ""), ("training()", ""), ("reading()", ""), ("sweeping()", ""), ("dusting()", "s.dust=[[20,.5,1],[60,.6,2]];"), ("poking()", "s.v.fun=1;s.dust=[[50,.6,1]];"), ("inviting()", "s.v.fun=1.8;"), ("gazing()", ""), ("exploring()", ""), ("singed()", "s.v.study=1;s.fire={on:true,dark:isDark(Date.now())};"), ("loving()", ""), ("crying()", "s.v.fun=.2;"), ("eating(false)", ""), ("washing()", ""), ("healing()", ""), ("petted()", ""), ("pooping()", ""), ("eggHunt()", "")):
        g.evaluate(GOOD + pre); before = g.evaluate("s.v.fun"); ok = done(g, script); check(ok, script + " ends")
        if script == "dusting()": check(g.evaluate("s.dust.length") == 1, "he sweeps one dust bunny only")
        if script == "singed()": check(4.4 < g.evaluate("s.v.health") < 4.75, "the fire hurts him a little")
        if script == "poking()": check(g.evaluate("s.v.fun") <= before, "pushing dust around gives no Fun")
    g.close()

def test_dust(b):
    g = page(b); count = "(([n,smart])=>{s.v.study=smart;s.v.rest=5;s.sweptAt=0;s.dust=Array.from({length:n},(_,i)=>[10+i*9,.5,1]);const R=Date.now;let k=0;for(let i=0;i<400;i++){Date.now=()=>R()+i*300000;k+=!!willDust()}Date.now=R;return k/400})"
    check(g.evaluate(count, [3, 5]) == 0 and g.evaluate(count, [5, 3]) == 0, "he leaves 3 dust bunnies alone, and does not sweep when he is not smart"); r = g.evaluate(count, [4, 5]); check(.25 < r < .55, f"with 4 he sweeps sometimes ({r:.2f})")
    fall = "(([p,d])=>{s.v={food:5,fun:5,study:5,rest:5,clean:5,health:5};s.asleep=false;s.poops=p?[[.3,.5]]:[];s.dust=Array.from({length:d},(_,i)=>[10+i*9,.5,1]);s.touch=Date.now();for(let i=0;i<10;i++)pass(60000,Date.now(),false);return 5-s.v.health})"
    a, c = g.evaluate(fall, [1, 0]), g.evaluate(fall, [1, 3]); check(c > a + .2, f"poop with dust bunnies takes more health than poop alone (10 min: {a:.2f}, {c:.2f})"); g.close()

def test_snow(b):
    g = page(b); r = g.evaluate("""(()=>{const t0=T,share=f=>{let worst=0,sum=0;for(let s=0;s<3000;s++){T=s*.7;const n=[0,0,0,0];for(let i=0;i<35;i++)n[Math.min(3,Math.floor(f(i)/6))]++;const m=Math.max(...n)/35;worst=Math.max(worst,m);sum+=m/3000}return [worst,sum].map(v=>+v.toFixed(2))};const now=share(i=>flake(i,24)[1]),old=share(i=>(T*(4+i%4*1.2)+i*5.9)%24);T=t0;return [now,old]})()""")
    print("   flakes in the fullest quarter of the window [worst, usual]: now", r[0], "before 81:", r[1]); check(r[0][0] < .65 and r[0][1] < .4, "snow falls evenly, never in one clump")
    shots = []; g.evaluate("s.wx='snow';skyAt=-9;hurry=T+20;0"); g.wait_for_timeout(5000)
    for i in range(4): shot(g, shots, {"x": 215, "y": 195, "width": 160, "height": 160}); g.wait_for_timeout(1500)
    sheet("snow", shots, 4, (320, 320)); g.close()

def test_window(b):
    shots = []
    for when in ("2026-12-16T13:00", "2027-05-10T13:00", "2027-05-10T21:30"):
        g = page(b, when); g.evaluate(HOLD % ""); sky = g.evaluate("skyMode()"); q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+(winX()+13)/W*r.width,r.top+(winY()+18)/(H+EX)*r.height]})()")
        def swipe(dy): g.mouse.move(*q); g.mouse.down(); g.mouse.move(q[0], q[1] + dy, steps=5); g.mouse.up(); g.wait_for_timeout(2600)
        swipe(-60); check(g.evaluate("s.ajar&&lift===1") and g.evaluate("skyMode()") == sky, "a swipe up opens the window and leaves the weather"); shot(g, shots); swipe(60); check(g.evaluate("!s.ajar&&lift===0"), "a swipe down shuts it"); shot(g, shots); swipe(0); check(g.evaluate("skyMode()") != sky, "a tap still changes the weather"); g.close()
    sheet("window", shots, 6, (264, 571))

def test_birds(b):
    for when, day in (("2027-05-10T13:00", True), ("2027-05-10T22:30", False)):
        g = page(b, when); g.evaluate(HOLD % "" ); g.evaluate("window.__n=0;{const c=chirp;chirp=()=>{__n++;c()}};0"); g.mouse.click(200, 560)
        for sky, calm in (("sun", True), ("cloud", True), ("snow", True), ("rain", False), ("wind", False)):
            for ajar in (True, False):
                g.evaluate(f"s.wx='{sky}';s.ajar={str(ajar).lower()};skyAt=-9;hurry=T+30;0"); g.wait_for_timeout(2500 if sky != "sun" else 4000); want = day and calm and ajar
                if want: g.evaluate("birdAt=0;0")
                g.evaluate("__n=0;0"); g.wait_for_timeout(700); n = g.evaluate("__n"); check((n > 0) == want and g.evaluate("birdsOut()") == want, f"{'day' if day else 'night'}, {sky}, window {'open' if ajar else 'shut'}: {'birds' if want else 'no birds'}")
        g.close()

def test_thunder(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate("s.wx='rain';window.__t=[];{const o=thunder;thunder=(n,k)=>{__t.push(T);return o(n,k)}};0"); g.mouse.click(200, 600); g.wait_for_function("__t.length>=4", timeout=130000)
    t = g.evaluate("__t"); gaps = [round(b - a) for a, b in zip(t, t[1:])]; check(gaps == [20, 50, 10], f"thunder comes in the owner's rhythm: {gaps}"); check(g.evaluate("audio.state") == "running", "the sound is on"); g.close()

def test_toy(b):
    g = page(b); g.evaluate(GOOD + "s.v.fun=1.5;run((function*(){yield* wait(999)})());ball.x=40;ball.y=floorY(.5);0"); g.wait_for_timeout(200)
    q = g.evaluate("(()=>{const r=room.getBoundingClientRect();return [r.left+ball.x/W*r.width,r.top+(ball.y-3)/(H+EX)*r.height]})()"); g.mouse.move(*q); g.mouse.down(); g.mouse.move(q[0] + 40, q[1] - 90, steps=4); g.mouse.up(); g.wait_for_timeout(9000)
    v = g.evaluate("s.v.fun"); check(1.5 < v < 1.9, f"a throw gives about a fifth of a mark (1.50 -> {v:.2f})"); g.close()

def test_friend(b):
    for name, v, plays in (("bored", "s.v.fun=.2", True), ("hungry", "s.v.food=1", False), ("sick", "s.v.health=.5", False)):
        g = page(b); g.evaluate(GOOD + v + ";s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'", timeout=25000); f = g.evaluate("s.v.fun"); check(g.evaluate("!unhappy()") == plays, f"{name}: {'plays' if plays else 'does not play'} with a friend")
        g.wait_for_timeout(10000); check(g.evaluate("s.v.fun") > f, f"{name}: Fun rises while the friend is there"); g.evaluate("act.friend();0"); g.wait_for_function("!pal", timeout=30000); check(True, f"{name}: the friend goes home"); g.close()

def test_visit(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'", timeout=25000)
    sim = "(v=>{s.v={food:5,fun:0,study:4,rest:5,clean:5,health:5,...v};s.poops=[];s.dust=[];s.crumbs=[];s.dustAt=s.poopAt=Date.now()+9e8;let m=0;while(s.v.fun<4.95&&m<3600){pass(1000,Date.now(),false);m++}return [m/60,s.v.rest,s.v.food,s.v.clean].map(x=>+x.toFixed(1))})"
    a = g.evaluate(sim, {}); c = g.evaluate(sim, {"food": 1}); print("   minutes to fill, then Energy, Food, Clean:", a, "hungry:", c); check(7 < a[0] < 8, f"a visit fills Fun from empty in {a[0]} minutes (7.5 on purpose since version 108)"); check(14 < c[0] < 16, f"in {c[0]} when he is hungry (15)"); g.close()

def test_mess(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.v.fun=3;s.poops=[[.5,.5],[.7,.8]];s.dust=[[20,.3,1],[60,.4,2]];s.crumbs=[[1,1,0]];s.lastVisit=Date.now();act.friend();0"); g.wait_for_function("pal&&pal.phase==='here'&&pal.eyes==='yuck'&&Math.abs(pal.x-14)<1&&pal.pose==='sit'", timeout=40000); check(True, "in a filthy home the friend sits in the corner, disgusted")
    check(g.evaluate("mood()[0]") == "Sad", "my pet is sad about it"); f = g.evaluate("s.v.fun"); g.wait_for_timeout(8000); check(g.evaluate("s.v.fun") < f, "Fun goes down"); shot(g, [])
    g.evaluate("act.wash();0"); g.wait_for_timeout(5000); f = g.evaluate("s.v.fun"); g.wait_for_timeout(5000); check(g.evaluate("pal.eyes") != "yuck" and g.evaluate("s.v.fun") > f, "after cleaning the friend is happy again and Fun rises"); g.close()

def test_grow(b):
    g = page(b, "2027-05-25T13:00"); g.evaluate("s.deco='off';0")
    for days, age in ((0, 0), (5, 0), (6, 1), (19, 1), (20, 2), (300, 2)): g.evaluate(f"s.born=Date.now()-{days}*864e5;growUp();0"); check(g.evaluate("AGE") == age, f"day {days + 1}: " + ["puppy", "young", "mature"][age])
    for days, name in ((6, "young"), (20, "mature")):
        shots = []; clip = {"x": 85, "y": 420, "width": 220, "height": 220}; g.evaluate(f"s.born=Date.now()-{days}*864e5;growUp();0")
        for pet in ("cat", "dog", "horse", "bear", "bunny", "cow"):
            for set_ in ("", "cat.pose='walk0'", "cat.pose='eat0';cat.eyes='down'", "cat.pose='loaf';cat.eyes='shut'", "cat.pose='wave0'", "cat.pose='back'", "cat.arms=[2,2]", "cat.arms=[2,0];cat.light=true;cat.lean=.1", "cat.specs=true;book=true;cat.eyes='down'", "cat.broom=true;cat.pose='wave1'"):
                g.evaluate(f"s.pet='{pet}';" + HOLD % set_); g.wait_for_timeout(60); shot(g, shots, clip)
        sheet("poses_" + name, shots, 10, (220, 220))
    g.close()

def test_story(b):
    g = page(b, "2027-05-10T13:00"); g.evaluate(GOOD + "s.v.study=3;s.wx='sun';SCENES.talk=SCENES.toss=SCENES.tag=SCENES.hangout=SCENES.sing=SCENES.story;act.friend();0"); g.wait_for_function("!!tale", timeout=40000); check(True, "friends open a book together"); g.wait_for_timeout(2500); shot(g, []); a = g.evaluate("s.v.study")
    g.wait_for_function("!tale", timeout=60000); check(g.evaluate("s.v.study") > a, "a story makes him a little smarter"); g.wait_for_function("!!tale", timeout=60000); g.evaluate("act.feed();0"); g.wait_for_timeout(300); check(g.evaluate("brain !== mate"), "a button ends the story"); g.close()

def test_passers(b):
    go = "s.wx='sun';skyAt=-9;hurry=T+9;s.school={from:Date.now()-9e4,until:OUT};me.x=-18;"
    for when, night in (("2027-05-10T22:00", True), ("2027-05-10T13:00", False)):
        g = page(b, when); g.mouse.click(200, 600); g.evaluate(GOOD + go + "0"); g.wait_for_timeout(1300); got = g.evaluate("(()=>{const n=[];s.seen=[];for(let i=0;i<40;i++){startPasser();n.push(passer.kind);passer=null}return n})()")
        if g.evaluate("audio&&audio.state==='running'"): check(g.evaluate("(()=>{let n=0;const o={...SCORES},sv=s.seen;for(const k in SCORES)SCORES[k]=()=>n++;startPasser();passer=null;Object.assign(SCORES,o);s.seen=sv;save();return n})()") == 1, "each one comes with its sound")
        all_ = {"sneak", "torch", "peek", "duo", "ufo", "aliens", "friends", "raccoons", "ghost", "tag", "sheet", "lantern", "fog", "singer", "owl", "sheep", "fireflies", "bat", "star", "mouse", "gnome", "moon", "robot", "waltz"} if night else {"friends", "plane", "ducks", "balloon", "squirrel", "truck", "pigeon", "snail", "mail", "kite", "skate", "butterfly", "goose", "drone", "frogs", "bubbles", "hedgehog"}
        check(set(got) == all_, ("after sunset: " if night else "by day: ") + ", ".join(sorted(set(got)))); gap = min(j - i for i in range(len(got)) for j in range(i + 1, len(got)) if got[i] == got[j]); check(gap >= (7 if night else 5), f"the same one comes back after {gap - 1} others at the earliest"); check(len(set(got[:len(all_)])) >= len(all_) - 2, "nearly all come before one comes again")
        g.evaluate("save();0"); check(g.evaluate("JSON.parse(localStorage['pixelpet.v1']).seen.length") == 40, "who came is remembered when the app is closed")
        for k in sorted(set(got)): g.evaluate(f"startPasser('{k}');0"); g.wait_for_timeout(700)
        g.evaluate("passer=null;passAt=0;0"); g.wait_for_function("passAt>T", timeout=5000); check(9 <= g.evaluate("passAt-T") + .5 <= 11, "the first one comes 10 seconds after"); g.evaluate("passAt=T;0"); g.wait_for_function("!!passer", timeout=5000); a = g.evaluate("passer.from"); g.wait_for_function("!passer", timeout=15000); t = g.evaluate("T") - a; check(9.8 < t < 10.6, f"it lasts 10 seconds ({t:.1f})"); check(19 <= g.evaluate("passAt-T") + .5 <= 21, "the next one 30 seconds after the last began")
        g.evaluate("s.school=null;passAt=0;run((function*(){yield* wait(99)})());0"); g.wait_for_timeout(500); check(g.evaluate("!passer&&!passAt"), "and nobody comes while he is at home and awake")
        g.evaluate("s.asleep=true;s.v.rest=1;s.touch=Date.now();run(sleeping());0"); g.wait_for_function("passAt>T", timeout=5000); g.evaluate("passAt=T;0"); g.wait_for_function("!!passer&&T-passer.from>4", timeout=9000); g.screenshot(path=os.path.join(OUT, "passer_asleep_%d.png" % night)); g.wait_for_function("!passer", timeout=12000); check(g.evaluate("s.asleep"), "they come in his sleep too, and he sleeps on"); g.close()

def test_seasons(b):
    for when, want in (("2026-12-16T21:00", {"santa"}), ("2026-10-30T21:00", {"witch", "treaters", "skeleton"}), ("2026-10-30T13:00", {"treaters"}), ("2027-02-13T13:00", {"cupid", "lovebirds", "suitor"}), ("2027-03-27T13:00", {"eggbunny", "eggroll"}), ("2027-05-10T13:00", set())):
        g = page(b, when); g.evaluate(GOOD + "s.wx='sun';skyAt=-9;hurry=T+9;s.school={from:Date.now()-9e4,until:OUT};me.x=-18;0"); g.wait_for_timeout(1300); got = set(g.evaluate("(()=>{const n=[];for(let i=0;i<60;i++){startPasser();n.push(passer.kind);passer=null}return n.filter(k=>SEASON[k])})()")); check(got == want, f"{when[:10]}, {when[11:13]} h: " + (", ".join(sorted(got)) or "nothing special"))
        share = g.evaluate("(()=>{let c=0;for(let i=0;i<600;i++){startPasser();c+=!!SEASON[passer.kind];passer=null}return c/600})()"); print(f"   special: {share:.0%}"); check(share < .34 and (share > .05) == bool(want), "now and then, not all the time")
        for k in sorted(want): g.evaluate(f"startPasser('{k}');0"); g.wait_for_timeout(900)
        g.close()
    g = page(b); g.evaluate("s.wx='rain';skyAt=-9;hurry=T+20;0"); g.wait_for_timeout(4000); got = set(g.evaluate("(()=>{const n=[];for(let i=0;i<80;i++){startPasser();n.push(passer.kind);passer=null}return n})()")); check({"umbrella", "flip", "zap", "share", "raincoat"} <= got, "in the rain, pets with umbrellas: " + ", ".join(sorted(got & {"umbrella", "flip", "zap", "share", "raincoat"}))); g.close()
    g = page(b); g.evaluate("s.wx='snow';skyAt=-9;hurry=T+20;0"); g.wait_for_timeout(4000); check("snowman" in g.evaluate("(()=>{const n=[];for(let i=0;i<60;i++){startPasser();n.push(passer.kind);passer=null}return n})()"), "the snowman comes in the snow"); g.close()

def test_school(b):
    g = page(b, "2026-12-16T19:00"); g.evaluate(GOOD + "s.v.study=2;s.owned=['lamp'];0"); g.wait_for_timeout(1200); check(g.evaluate("lampOn(true)&&glow>.9"), "the lamp is on in the evening"); g.locator("nav button", has_text="Study").click(); g.wait_for_function("outNow()", timeout=40000); g.wait_for_timeout(300)
    check(not g.evaluate("fireOn()||candleOn()||lampOn(true)"), "lamp, fire and candle are out while he is at school"); a = g.evaluate("s.v.study"); g.evaluate("for(let i=0;i<60;i++)pass(1000,Date.now(),false)"); check(abs(g.evaluate("s.v.study") - a - 1) < .1, "a mark of Smarts a minute")
    g.evaluate("for(let i=0;i<180;i++)pass(1000,Date.now(),false)"); g.wait_for_function("!s.school", timeout=30000); check(g.evaluate("s.v.study") > 4.8 and g.evaluate("fireOn()&&lampOn(true)"), "he comes home when Smarts are full, and the lamp and the fire are on again"); g.close()

def test_balance(b):
    """The pace of everything. Change these numbers on purpose only."""
    g = page(b, "2026-12-16T13:00")
    sim = """([h0,mins,away,v])=>{const N=40,a={};let sum={};for(let k=0;k<N;k++){const D=new Date();D.setHours(h0,0,0,0);s.poops=[];s.dust=[];s.due=[];s.poopAt=0;s.dustAt=0;s.school=null;s.asleep=false;s.fat=0;s.touch=+D;s.v={food:5,fun:5,study:5,rest:5,clean:5,health:5,...v};for(let i=0;i<mins;i++){if(!away)s.touch=+D+i*60000;pass(60000,+D+i*60000,away)}for(const q in s.v)sum[q]=(sum[q]||0)+s.v[q]/N;sum.poop=(sum.poop||0)+s.poops.length/N;sum.dustBunnies=(sum.dustBunnies||0)+s.dust.length/N}wantsPoop=false;for(const q in sum)a[q]=+sum[q].toFixed(1);return a}"""
    for name, args in (("15 min open", [13, 15, False, {}]), ("1 h closed", [12, 60, True, {}]), ("3 h closed", [12, 180, True, {}]), ("8 h closed", [9, 480, True, {}]), ("night 22:00 to 7:30", [22, 570, True, {}])):
        r = g.evaluate(sim, args); print("  ", name, r)
        if name == "8 h closed": check(r["health"] > 2.1, "a working day alone does not make him sick")
        if name.startswith("night"): check(1 <= r["poop"] <= 3 and 2 <= r["dustBunnies"] <= 5, "there is something to clean in the morning")
    g.close()

def test_upright(b):
    shots = []
    g = page(b, w=844, h=390, is_mobile=True, has_touch=True, screen={"width": 390, "height": 844}); g.evaluate("resize();0"); g.wait_for_timeout(500); shot(g, shots); check(g.evaluate("turn") != 0, "on a phone held sideways the app turns itself back"); sheet("sideways", shots, 1, (844, 390)); g.close()

if __name__ == "__main__":
    want = sys.argv[1:]; tests = [(n[5:], f) for n, f in list(globals().items()) if n.startswith("test_") and (not want or any(w in n for w in want))]
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for n, f in tests:
            print(n)
            try: f(b)
            except Exception as e: failed.append(n); print("  FAIL  ", str(e).split("\n")[0])
        b.close()
    for f in os.listdir(OUT):
        if f.startswith("_"): os.remove(os.path.join(OUT, f))
    check(not errors, "no errors in the page " + " | ".join(errors[:3])); print("\n" + ("FAILED: " + "; ".join(failed) if failed else "All good")); sys.exit(bool(failed))
