import json,html,zipfile,os,urllib.parse
# ===== EDIT THESE, then run: python build.py =====
B=dict(name="Marigold Table",city="Your City",street="12 Main Road",pin="000000",phone="+91 00000 00000",email="hello@example.com",url="https://www.example.com")
OUT="cafe-website"; e=html.escape
M={"breakfast":[("Masala omelette toast",160,"Two eggs, green chilli, sourdough"),("Poha bowl",90,"Peanuts, lemon, fresh coriander"),("Banana jaggery pancakes",180,"Three pancakes with curd cream")],
"coffee":[("Filter coffee",70,"South Indian decoction, frothed milk"),("Cappuccino",140,"Double shot"),("Cold brew",170,"Steeped 16 hours"),("Masala chai",50,"Ginger and cardamom")],
"mains":[("Paneer tikka sandwich",210,"Mint chutney, grilled bread"),("Pesto penne",260,"Basil, garlic, parmesan"),("Veg thali",240,"Two sabzi, dal, rice, roti")],
"desserts":[("Gulab jamun cheesecake",190,"Our signature slice"),("Chocolate brownie",150,"Served warm"),("Mango kulfi",110,"Seasonal")]}
T={"breakfast":"Breakfast","coffee":"Coffee and drinks","mains":"Mains","desserts":"Desserts"}
def items(k): return "<ul class='menu'>"+"".join(f"<li data-n='{e(n.lower())}'><b>{e(n)}</b><span>₹{p}</span><small>{e(d)}</small></li>" for n,p,d in M[k])+"</ul>"
def cards(*c): return "<div class='grid'>"+"".join(f"<a class='card' href='{h}'><h3>{t}</h3><p>{d}</p></a>" for t,d,h in c)+"</div>"
addr=f"{B['street']}, {B['city']} {B['pin']}"
mp="https://www.google.com/maps?q="+urllib.parse.quote(B['name']+", "+addr)
FAQ=[("Where is the café?",f"{B['name']} is at {addr}."),("What are the opening hours?","Every day from 8 am to 10 pm."),("Is there vegetarian food?","Yes. Most of the menu is vegetarian; the omelette contains egg, and some desserts may too."),("How do I book a table?","Use the reservations page or call us."),("Can you help with allergies?","Tell our staff before ordering. Our kitchen handles nuts, dairy, gluten and egg.")]
def form(kind,extra):
    return f"<form class='mail' data-subject='{kind}'><label>Name<input name='Name' required></label><label>Phone<input name='Phone' type='tel' required></label>{extra}<button>Open email to send</button><p role='status'></p></form>"
def post(*p): return "".join(f"<p>{x}</p>" for x in p)
# file: nav label, title, description, h1, answer-first intro, body
P={
"index":("Home","Café and restaurant","Breakfast, filter coffee, meals and desserts","Good food, slow mornings",f"{B['name']} is a café in {B['city']} serving breakfast, coffee, meals and desserts daily from 8 am to 10 pm.",
 "<h2>What would you like?</h2>"+cards(("Breakfast","Poha, eggs and pancakes","breakfast.html"),("Coffee","Filter coffee to cold brew","coffee.html"),("Mains","Sandwiches, pasta, thali","mains.html"),("Desserts","Try the signature cheesecake","desserts.html"))),
"menu":("Menu","Full menu with prices","Full menu with prices in rupees","Our menu","Dishes cost ₹50 to ₹260. Type below to find one.","<label>Search the menu<input id='q' type='search' placeholder='coffee, paneer…'></label>"+"".join(f"<section><h2>{T[k]}</h2>{items(k)}</section>" for k in M)),
"breakfast":("Breakfast","Breakfast menu","Poha, masala omelette toast and pancakes","Breakfast","Breakfast is served from 8 am to 11.30 am.",items("breakfast")),
"coffee":("Coffee","Coffee and drinks","Filter coffee, cappuccino, cold brew and chai","Coffee and drinks","Drinks are made to order all day.",items("coffee")),
"mains":("Mains","Lunch and dinner","Sandwiches, pasta and veg thali","Lunch and dinner","Mains are served from noon until closing.",items("mains")),
"desserts":("Desserts","Desserts","Cheesecake, brownie and kulfi","Desserts","Our signature is the gulab jamun cheesecake.",items("desserts")),
"specials":("Specials","Weekly specials","Weekday offers and weekend dishes","This week’s specials","A different offer runs on weekdays and weekends.",cards(("Monday to Thursday","Coffee and brownie for ₹250","reservations.html"),("Friday to Sunday","Chef’s thali with dessert for ₹320","reservations.html"))),
"about":("About","Our story","Who we are and how we cook","About us","We are a neighbourhood café built around fresh cooking and unhurried tables.",post("Chutneys and batters are made in our kitchen each morning.","Students, families and remote workers are all welcome.")),
"gallery":("Gallery","Photo gallery","A look at our food and space","Gallery","A look at the food and the room.","<div class='grid'>"+"".join(f"<figure class='photo'><figcaption>{c}</figcaption></figure>" for c in ["Coffee counter","Window seats","Breakfast plate","Garden table","Cheesecake","Evening lights"])+"</div>"),
"reservations":("Reserve","Book a table","Request a table by email or phone","Book a table",f"Send a request or call {B['phone']}. A booking is confirmed only when we reply.",form("Table request","<label>Date<input name='Date' type='date' required></label><label>Time<input name='Time' type='time' min='08:00' max='21:30' required></label><label>Guests<input name='Guests' type='number' min='1' max='20' value='2'></label>")),
"location":("Location","Location, map and hours","Address, directions and opening hours","Find us",f"We are at {addr}, open daily 8 am to 10 pm.",f"<iframe title='Map to {e(B['name'])}' loading='lazy' src='{mp}&output=embed'></iframe><p><a class='btn' href='{mp}'>Get directions</a></p>"),
"events":("Events","Private events","Birthdays and small gatherings","Host an event","We host birthdays, team meets and small gatherings of up to 30 people.",form("Event enquiry","<label>Date<input name='Date' type='date' required></label><label>Guests<input name='Guests' type='number' max='30' required></label>")),
"blog":("Journal","How to order filter coffee","What makes South Indian filter coffee different","What is filter coffee?","South Indian filter coffee is a strong drip decoction mixed with hot milk and sugar.",post("Water drips slowly through finely ground coffee, often blended with chicory, in a metal filter.","It is traditionally served in a tumbler with a dabarah, and poured between the two to cool and froth it.")),
"faq":("FAQ","Frequently asked questions","Hours, location, booking and dietary questions","Questions people ask","Quick answers about visiting.","".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)),
"contact":("Contact","Contact us","Phone, email and message form","Contact us",f"Call {B['phone']} or email {B['email']}.",f"<p><a class='btn' href='tel:{B['phone'].replace(' ','')}'>Call us</a></p>"+form("Website message","<label>Message<textarea name='Message' rows='4' required></textarea></label>"))}
assert len(P)==15
def link(k): return f"<a href='{k}.html'>{P[k][0]}</a>"
def u(k): return B['url']+"/"+("" if k=="index" else k+".html")
def ld(k):
    g=[{"@type":"CafeOrCoffeeShop","@id":B['url']+"/#cafe","name":B['name'],"url":B['url'],"telephone":B['phone'],"email":B['email'],"priceRange":"₹","servesCuisine":["Café","Indian"],"hasMenu":u("menu"),"acceptsReservations":True,"address":{"@type":"PostalAddress","streetAddress":B['street'],"addressLocality":B['city'],"postalCode":B['pin'],"addressCountry":"IN"},"openingHours":"Mo-Su 08:00-22:00"},
       {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":u("index")}]+([] if k=="index" else [{"@type":"ListItem","position":2,"name":P[k][0],"item":u(k)}])}]
    if k=="faq": g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})
    if k=="menu": g.append({"@type":"Menu","hasMenuSection":[{"@type":"MenuSection","name":T[s],"hasMenuItem":[{"@type":"MenuItem","name":n,"description":d,"offers":{"@type":"Offer","price":p,"priceCurrency":"INR"}} for n,p,d in M[s]]} for s in M]})
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
os.makedirs(OUT,exist_ok=True)
def w(f,s): open(f"{OUT}/{f}","w",encoding="utf-8").write(s)
for k,(lab,t,d,h1,intro,body) in P.items():
    title=f"{t} | {B['name']}, {B['city']}"
    cta="<p><a class='btn' href='menu.html'>See the menu</a> <a class='btn alt' href='reservations.html'>Book a table</a></p>" if k=="index" else ""
    w(k+".html",f"""<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(d+' at '+B['name']+', '+B['city']+'.')}"><link rel="canonical" href="{u(k)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="{u(k)}">
<link rel="stylesheet" href="style.css"><script type="application/ld+json">{ld(k)}</script></head><body>
<a class="skip" href="#main">Skip to content</a><header><a class="logo" href="index.html">{B['name']}</a><button id="nav-btn" aria-expanded="false" aria-controls="nav">Pages</button>
<nav id="nav">{''.join(link(x).replace('<a ','<a aria-current="page" ') if x==k else link(x) for x in P)}</nav></header>
<main id="main"><div class="hero {'home' if k=='index' else ''}"><h1>{h1}</h1><p>{intro}</p>{cta}</div><div class="wrap">{body}</div></main>
<footer><p>{B['name']}, {addr}</p><p>Daily 8 am to 10 pm. {B['phone']}</p></footer><script src="main.js" defer></script></body></html>""")
w("style.css","""@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Instrument+Sans:wght@400;600&display=swap');
:root{--ink:#14302b;--bg:#f5f7f1;--gold:#f2a900;--berry:#9d2449;--card:#fff}
*{box-sizing:border-box}body{margin:0;font:1rem/1.65 'Instrument Sans',sans-serif;background:var(--bg);color:var(--ink)}
h1,h2,h3,.logo{font-family:'Bricolage Grotesque',sans-serif;line-height:1.1}h1{font-size:clamp(2.2rem,7vw,4.8rem);margin:0 0 1rem}a{color:var(--berry)}
header{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:space-between;align-items:center;padding:1rem 5vw;background:var(--card);position:sticky;top:0;z-index:2}
.logo{font-size:1.4rem;text-decoration:none;color:var(--ink)}nav{display:none;width:100%;grid-template-columns:repeat(auto-fill,minmax(8rem,1fr))}nav.open{display:grid}nav a{padding:.5rem;color:var(--ink);text-decoration:none}nav [aria-current]{border-bottom:3px solid var(--gold)}
.hero{background:var(--ink);color:#fff;padding:3rem 5vw}.hero.home{padding-block:7rem;background:var(--ink) radial-gradient(circle at 85% 50%,var(--gold) 0 14vw,transparent 14.2vw)}.hero p{max-width:36rem}
.wrap{max-width:62rem;margin:auto;padding:2.5rem 5vw}
.btn,button{display:inline-block;background:var(--gold);color:var(--ink);border:0;border-radius:.4rem;padding:.75rem 1.2rem;font:600 1rem 'Instrument Sans',sans-serif;cursor:pointer;text-decoration:none}.alt{background:#fff}
.grid{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}.card{background:var(--card);padding:1.25rem;border-top:5px solid var(--gold);color:var(--ink);text-decoration:none}
.menu{list-style:none;padding:0}.menu li{display:grid;grid-template-columns:1fr auto;padding:1rem 0;border-bottom:1px dashed #9aada6}.menu small{grid-column:1/-1}
.photo{margin:0;min-height:12rem;display:flex;align-items:end;padding:1rem;color:#fff;background:var(--ink);background-size:cover}.photo:nth-child(even){background:var(--berry)}
label{display:block;margin-bottom:1rem;font-weight:600}input,textarea{display:block;width:100%;max-width:28rem;padding:.7rem;font:inherit;border:1px solid #789;border-radius:.3rem}
iframe{width:100%;height:24rem;border:0}details{background:var(--card);padding:1rem;margin-bottom:.5rem}summary{cursor:pointer;font-weight:600}
footer{background:var(--ink);color:#fff;padding:2rem 5vw}[hidden]{display:none!important}.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;z-index:3;background:#fff}:focus-visible{outline:3px solid var(--berry)}
""")
w("main.js",f"""const b=document.getElementById('nav-btn'),n=document.getElementById('nav');
b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
const q=document.getElementById('q');
if(q)q.oninput=()=>{{document.querySelectorAll('[data-n]').forEach(li=>li.hidden=!li.textContent.toLowerCase().includes(q.value.trim().toLowerCase()));
document.querySelectorAll('main section').forEach(s=>s.hidden=!s.querySelector('li:not([hidden])'))}};
document.querySelectorAll('form.mail').forEach(f=>f.onsubmit=ev=>{{ev.preventDefault();
const body=[...new FormData(f)].map(([k,v])=>k+': '+v).join('\\n');
location.href='mailto:{B['email']}?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(body);
f.querySelector('[role=status]').textContent='Your email app should open. Press send there to finish.'}});""")
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u(k)}</loc></url>" for k in P)+"</urlset>")
w("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {B['url']}/sitemap.xml\n")
w("llms.txt",f"# {B['name']}\n> {P['index'][4]}\n\nAddress: {addr}\nPhone: {B['phone']}\n\n## Pages\n"+"".join(f"- [{P[k][1]}]({u(k)}): {P[k][2]}\n" for k in P))
w("README.txt","Edit the details and menu at the top of build.py, then run: python build.py\nReplace all sample content, add real photos, upload the files to your host,\nand submit sitemap.xml in Google Search Console.\n")
with zipfile.ZipFile("cafe-website.zip","w") as z:
    for f in os.listdir(OUT): z.write(f"{OUT}/{f}",f)
    z.write("build.py")
