# Builds the Educo static site. Edit the data below once a year, then run: python build.py
import html, json, datetime
E=html.escape
BASE="https://www.educo.ie"   # set the live address here. Used for canonical links, sitemap and structured data.
TODAY=datetime.date.today().isoformat()
PAYPAL="https://www.paypal.com/donate/?hosted_button_id=AWJZ65DUNCD36"
WHATSAPP="#"   # TODO: WhatsApp channel or community invite link
FONTS=''   # fonts are self-hosted in fonts/ and loaded by style.css
NAV=[("index.html","Home"),("schools.html","Our schools"),("media.html","Photos and videos"),("tangra.html","Tangra Primary"),("about.html","About"),("france.html","Educo France")]
WA_SVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.4-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5 5 0 0 0 1.1 2.7 11.5 11.5 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .1-1.2c0-.1-.2-.2-.5-.3Z"/></svg>'

PLEDGE={"en":("100% of donations go to our schools.","No admin fees. Everyone at Educo is a volunteer.","How?"),"fr":("100 % des dons vont aux écoles.","Pas de frais de gestion. Tous les membres d'Educo sont bénévoles.","Comment?")}


ORG={"@context":"https://schema.org","@type":["NGO","Organization"],"@id":BASE+"/#org","name":"Educo Philanthropic Fund","alternateName":["Educo","Educo Ireland"],"url":BASE+"/","logo":BASE+"/img/educo-logo.png","image":BASE+"/img/cover.jpg",
 "description":"Educo is an Irish charity. It funds and runs English-medium schools for India's poorest children. 100% of donations go to the schools.",
 "slogan":"Gifting education","foundingDate":"2006","email":"grattan@educo.ie","telephone":"+353 47 76509",
 "address":{"@type":"PostalAddress","streetAddress":"Milltown Business Park, Milltown","addressLocality":"Monaghan","addressRegion":"Co. Monaghan","postalCode":"H18 X727","addressCountry":"IE"},
 "identifier":[{"@type":"PropertyValue","name":"Charities Regulator number (CRA)","value":"20063252"},{"@type":"PropertyValue","name":"Revenue charity number (CHY)","value":"17147"}],
 "areaServed":{"@type":"Country","name":"India"},"knowsLanguage":["en","fr"],"sameAs":["https://educoindia.org"],
 "potentialAction":{"@type":"DonateAction","target":BASE+"/donate.html","recipient":{"@id":BASE+"/#org"}}}
FAQ=[("How much of my gift reaches the schools?","All of it. Everyone at Educo is a volunteer. A corporate funder pays the admin and banking costs. 100% of donations go to our schools in India."),
("Is Educo a registered charity?","Yes. Educo Philanthropic Fund is registered with the Charities Regulator in Ireland (CRA 20063252). Revenue charity number CHY 17147."),
("Can I get tax relief on my gift?","Irish taxpayers who give 250 euro or more in a year can let Educo claim tax relief from Revenue. The relief is 31% of the grossed-up gift. A 250 euro gift becomes about 362 euro. It costs the donor nothing. Add your PPS number on our tax-relief form."),
("Will I get a receipt?","Yes. Ask for an official dated Educo receipt on our receipt form. We email it once we see your gift."),
("Where do the schools work?","Educo schools teach {TOTAL} children in Mumbai, Assam, Kolkata and West Bengal in India.")]
def seo_head(fn,title,desc,lang):
    url=BASE+"/"+("" if fn=="index.html" else fn)
    t=[f'<link rel="canonical" href="{url}">',f'<meta property="og:type" content="website"><meta property="og:site_name" content="Educo"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/cover.jpg"><meta property="og:locale" content="{"fr_FR" if lang=="fr" else "en_IE"}">',
       '<meta name="twitter:card" content="summary_large_image">','<meta name="theme-color" content="#1a7f37">']
    if fn in ("index.html","france.html"):
        t.append(f'<link rel="alternate" hreflang="en" href="{BASE}/"><link rel="alternate" hreflang="fr" href="{BASE}/france.html"><link rel="alternate" hreflang="x-default" href="{BASE}/">')
    ld=[ORG] if fn=="index.html" else []
    ld.append({"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":url,"inLanguage":lang,"isPartOf":{"@type":"WebSite","name":"Educo","url":BASE+"/"},"publisher":{"@id":BASE+"/#org"}})
    if fn=="donate.html":
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace("{TOTAL}",f"{total:,}")}} for q,a in FAQ]})
    t+=[f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld]
    return "".join(t)
def short(t,n=155):
    if len(t)<=n: return t
    c=t[:n].rsplit(" ",1)[0].rstrip(",;:")
    return c+"."  if not c.endswith(".") else c

def page(fn,title,desc,body,lang="en"):
    nav="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    don="Faire un don" if lang=="fr" else "Donate"
    seo=seo_head(fn,title,desc,lang)
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{seo}{FONTS}<link rel="stylesheet" href="style.css"></head>
<body><header><div class="rainbow"></div><div class="wrap bar"><a class="logo" href="index.html" aria-label="Educo home"><img src="img/educo-logo-word.png" alt="educo" width="127" height="54"></a>
<nav>{nav}<a class="btn" href="donate.html">{don}</a></nav></div></header>
<div class="pledge"><div class="wrap"><b>{PLEDGE[lang][0]}</b> {PLEDGE[lang][1]} <a href="{"about.html#finance" if lang=="en" else "france.html#finances"}">{PLEDGE[lang][2]}</a></div></div>
<main>{body}</main>
<footer><div class="wrap cols">
<div><img class="flogo" src="img/educo-logo.png" alt="educo, gifting education" width="150" height="64"><br><b>Educo Philanthropic Fund</b><br>Milltown Business Park, Milltown,<br>Co. Monaghan, H18 X727, Ireland<br>Phone +353 47 76509<br>Email <a href="mailto:grattan@educo.ie">grattan@educo.ie</a></div>
<div><b>Registered charity</b><br>Charities Regulator CRA 20063252<br>Revenue CHY 17147<br>Tax reference 9570594T<br>India: Bombay Public Charitable Trust E-25425</div>
<div><b>More from Educo</b><br><a href="https://educoindia.org">educoIndia.org</a><br><a href="donate.html">Ways to give</a></div>
</div></footer></body></html>'''

def facts(s):
    out=[]
    if s.get("pupils"): out.append(f'<span>{s["pupils"]} pupils</span>')
    if s.get("girls"): out.append(f'<span>{s["girls"]}% girls</span>')
    if s.get("teachers"): out.append(f'<span>{s["teachers"]} teachers</span>')
    if s.get("ratio"): out.append(f'<span>{s["ratio"]} pupils per teacher</span>')
    if s.get("opened"): out.append(f'<span>Opened {s["opened"]}</span>')
    return '<div class="facts">'+"".join(out)+'</div>'

SCHOOLS=[
 dict(id="saibaba",name="Saibaba Path Mumbai Public School",place="Lalbaug, central Mumbai",img="saibaba.jpg",pupils=920,girls=50,teachers=46,ratio=20,opened="2009",people="Leader: Meenal Srinivasan · Principal: Shivani Kanakia",
      text="Our model school. The city council gives the building free, so the school charges no fees. In 2026 all 34 Grade 10 pupils passed the state board exam. The school also trains Mumbai's city teachers."),
 dict(id="sahar",name="Sahar Vasai School",place="Vasai, Mumbai",img="sahar.jpg",pupils=400,girls=50,teachers=15,ratio=27,people="Leader: Sister Eliza",
      text="A school for children of poor families on the edge of Mumbai."),
 dict(id="prabhat-tara",name="Prabhat Tara School",place="Bogapani, Assam",img="prabhat-tara.jpg",pupils=298,girls=40,teachers=16,ratio=19,people="Leader: Fr Telesphore Lakra SJ · Principal: Simon Tirkey",
      text="An English-medium school run with the Jesuits in North East Assam."),
 dict(id="st-stanislaus",name="St Stanislaus School",place="Konapathar, Assam",img="st-stanislaus.jpg",pupils=81,girls=46,teachers=9,ratio=9,people="Leader: Fr Telesphore Lakra SJ",
      text="A small Jesuit school in North East Assam with small classes."),
 dict(id="st-xaviers",name="St Xavier's School and Pengaree Kindergarten",place="Pengaree, Assam",img="st-xaviers.jpg",pupils=632,girls=38,teachers=24,ratio=26,people="Leader: Fr Telesphore Lakra SJ",
      text="Our largest school in Assam, with its own kindergarten."),
 dict(id="hope",name="Hope Life-Skills Training Centre",place="East Kolkata",img="hope.jpg",pupils=407,girls=81,teachers=12,ratio=34,opened="2008",people="Leader: Maureen Forrest · Partner: The Hope Foundation",
      text="Young people from Kolkata's slums train for jobs in catering, garment-making and computers."),
 dict(id="st-james",name="St James English School",place="Jalpaiguri District, West Bengal",img="st-james.jpg",pupils=149,girls=41,teachers=9,ratio=17,people="Principal: Avishek Barik · Partner: Chakra Society",
      text="A school with boarding for pupils and teachers. A new principal started in June 2026."),
 dict(id="st-peter-paul",name="St Peter & St Paul's School",place="Malbazar, West Bengal",img="st-peter-paul.jpg",pupils=91,girls=35,teachers=8,ratio=11,opened="2018",people="Principal: Sangeeta Kiro · Partner: Chakra Society",
      text="The school finished its third floor in 2024. Since then it has renovated its basketball court, football pitch and separate toilets for girls and boys. Educo France supports this school."),
 dict(id="st-thomas",name="St Thomas School",place="Chamurchi, West Bengal",img="st-thomas.jpg",pupils=220,girls=48,teachers=7,ratio=31,people="Partner: Chakra Society",
      text="A school for the tea-garden villages near the Bhutan border."),
 dict(id="st-marys",name="St Mary's English School",place="Washabari, West Bengal",img="st-marys.jpg",pupils=162,girls=49,teachers=8,ratio=20,opened="2021",people="Principal: Nisha Rana · Partner: Chakra Society",
      text="Surrounded by tea estates and villages of 20,000 families. The school has room for 228 pupils."),
 dict(id="st-patricks",name="St Patrick's School",place="Kalchini, West Bengal",img="st-patricks.jpg",pupils=159,girls=52,teachers=9,ratio=18,opened="2019",people="Principal: Rachita Tirkey · Partner: Chakra Society",
      text="Half of its pupils are girls, and the school covers its own running costs."),
 dict(id="st-johns",name="St John's School",place="Nagrakata, West Bengal",img="st-johns.jpg",pupils=305,girls=48,teachers=9,ratio=34,opened="2006",people="Principal: Amrit Minj · Partner: Chakra Society",
      text="The first school Educo and Chakra built together. It also teaches vocational skills to adults."),
 dict(id="svsp",name="Educo-Ramakrishna Vidyapith",place="Sitarampur, Sundarbans Delta",img="svsp.jpg",pupils=301,girls=48,teachers=16,ratio=19,opened="2025",people="Principal: Amritaksha Gayen · Partner: Sitarampur Vivekananda Seba Pratistan (SVSP)",
      text="An English-medium school beside SVSP's Bengali-medium school, built to withstand cyclones."),
 dict(id="digambarpur",name="Educo Digambarpur Angikar",place="Sundarbans, West Bengal",img="digambarpur.jpg",pupils=414,girls=50,teachers=12,ratio="34.5",opened="2024",people="Principal: Subhamoy Pal · Partner: Digambarpur Angikar",
      text="Built for 300 pupils, it now teaches 414. Half are girls, and many are children of trafficked parents. The school paid its own way in every month of 2026. Educo France supports this school."),
]
FUTURE=[("Tangra Primary School","East Kolkata","A new school on a new site for 300 pupils. Opening late 2027 or early 2028.","tangra.html"),
        ("Educo Lataguri","Near Malbazar, West Bengal","A school for 250 pupils with Chakra. Opening 2028.",None),
        ("Siliguri","West Bengal","A school for 500 pupils with Chakra. Opening 2028.",None)]
PAST=[
 dict(id="muskaan",name="Muskaan School",place="Dharavi, Central Mumbai",state="Maharashtra",img="muskaan-class.jpg",small=True,
  facts=["Started June 2009","90 children","8 teachers","1 teacher for 15 children"],
  blurb="A kindergarten in Dharavi, run with Reality Gives.",
  paras=["Educo ran this kindergarten with the charity Reality Gives. It stood in Dharavi, the largest slum in Asia and one of Mumbai's poorest areas.",
   "The local community gave the building. Every teacher came from the community. Educo paid for their training at the Muktangan centre.",
   "The school used the Muktangan method. Teachers help children to think for themselves. Each teacher looked after about 15 children. Every child ate a nutritious meal each day.",
   "Graduates were to move on to a school in the Kala Kila building on Mahim Sion Link Road. Mumbai's city council would give the classrooms. The plan copied our Saibaba Path model."],
  people="Leaders: Chris Way and Krishna Pujari · Partner: Reality Gives",
  todo=""),
 dict(id="kerala",name="Kerala library project",place="Kerala",state="Kerala",img="kerala-book.jpg",small=True,
  facts=["2008 to 2009","450 orphanages","A library of 100 books for each"],
  blurb="A library of 100 books for 450 orphanages across Kerala.",
  paras=["In 2008 Educo and the International Orphanage Development Programme (IODP) gave a library of 100 books to 450 orphanages across Kerala. Each also received an English-language course on cassette.",
   "Librarians and teachers from Kerala chose the books. The books were in Malayalam, the local language. The aim was to help the most disadvantaged children love reading.",
   "Each orphanage received two copies of 49 books and clear plastic to cover them. The mix ran from Indian and western classics to fiction and poetry. A few dictionaries and language books joined them.",
   "Educo paid for the books and their delivery. IODP ran the project. DC Books, a Kerala publisher, supplied the books."],
  people="Leader: Tom McEnaney",
  todo=""),
 dict(id="tangra-kg",name="Tangra Kindergarten",place="Tangra, East Kolkata",state="West Bengal",img="tangra-class.jpg",small=True,
  facts=["August 2010 to April 2020","Over 200 pupils a year","9 teachers","229 pupils at closing"],
  blurb="Ten years of kindergarten, remedial and adult classes in a Kolkata slum.",
  paras=["Educo ran this school for ten years. It taught over 200 pupils a year. They ranged from toddlers in the crèche to teenagers and adults.",
   "The project began with a documentary. Arvind Sinha filmed life in the Tangra slums. Shazia Khatoon, then 17, told him she dreamed of running a school. Educo joined Arvind to make that dream real. Shazia became head teacher.",
   "Tangra is a mainly Muslim slum with some of the lowest literacy in Kolkata. The school took any child: Muslim, Hindu or Christian. Parents drove rickshaws, made shoes and cleaned. Families earned Rs 2,500 to 4,000 a month together.",
   "Every teacher came from the neighbourhood. Kindergarten classes used the Montessori method. Remedial classes helped five and six year olds who could not get into Standard 1. Teenagers and adults learned English, computers and tailoring.",
   "Educo paid the rent for the building. The long-term aim was a self-sustaining school with a fee of 200 rupees a month per child."],
  people="Leader: Arvind Sinha · Principal: Shazia Khatoon · 35 B/1 Christopher Road, Tangra",
  next=("A new Tangra school is now under way","tangra.html"),todo=""),
]


# ---------- REGION TAGS (used to filter photos and videos)
REGION={"saibaba":("Mumbai","Maharashtra"),"sahar":("Mumbai","Maharashtra"),"prabhat-tara":("Assam","Assam"),"st-stanislaus":("Assam","Assam"),"st-xaviers":("Assam","Assam"),
 "hope":("Kolkata","West Bengal"),"st-james":("North Bengal","West Bengal"),"st-peter-paul":("North Bengal","West Bengal"),"st-thomas":("North Bengal","West Bengal"),
 "st-marys":("North Bengal","West Bengal"),"st-patricks":("North Bengal","West Bengal"),"st-johns":("North Bengal","West Bengal"),"svsp":("Sundarbans","West Bengal"),"digambarpur":("Sundarbans","West Bengal"),
 "tangra":("Kolkata","West Bengal"),"kerala":("Kerala","Kerala"),"muskaan":("Mumbai","Maharashtra"),"tangra-kg":("Kolkata","West Bengal")}
for _s in SCHOOLS: _s["region"],_s["state"]=REGION[_s["id"]]
SCHOOL_BY_ID={s["id"]:s for s in SCHOOLS}
REGIONS=["Mumbai","Assam","Kolkata","North Bengal","Sundarbans","Kerala"]

# ---------- PHOTOS. One line per photo. Add new photos here, then run python build.py.
# (file in img/, school id or "" , caption, place, year or "")  The region and state come from the school.
PHOTOS=[
 ("saibaba.jpg","saibaba","Pupils at Saibaba Path","Lalbaug, Mumbai",""),
 ("saibaba-celebration.jpg","saibaba","Parents and pupils at a school celebration","Lalbaug, Mumbai",""),
 ("janhavi-kindergarten.jpg","saibaba","The first kindergarten class","Lalbaug, Mumbai",""),
 ("janhavi.jpg","saibaba","Janhavi Barai today","Mumbai",""),
 ("robotics.jpg","saibaba","The robotics team with their award","Lalbaug, Mumbai",""),
 ("teacher-training.jpg","saibaba","Training city teachers","Mumbai",""),
 ("st-patricks-parents.jpg","st-patricks","Principal Rachita Tirkey (second from left) with parents at the school","Kalchini, West Bengal",""),
 ("sahar.jpg","sahar","Pupils at Sahar Vasai School","Vasai, Mumbai",""),
 ("prabhat-tara.jpg","prabhat-tara","Pupils at Prabhat Tara","Bogapani, Assam",""),
 ("st-stanislaus.jpg","st-stanislaus","Pupils at St Stanislaus","Konapathar, Assam",""),
 ("st-xaviers.jpg","st-xaviers","Pupils at St Xavier's","Pengaree, Assam",""),
 ("hope.jpg","hope","Young people training at Hope","East Kolkata",""),
 ("st-james.jpg","st-james","Pupils at St James","Jalpaiguri District",""),
 ("st-peter-paul.jpg","st-peter-paul","Pupils at St Peter & St Paul's","Malbazar",""),
 ("st-peter-paul-bus.jpg","st-peter-paul","Pupils wrapped up on the school bus in winter","Malbazar",""),
 ("st-thomas.jpg","st-thomas","Pupils at St Thomas","Chamurchi",""),
 ("st-marys.jpg","st-marys","Pupils at St Mary's","Washabari",""),
 ("st-patricks.jpg","st-patricks","Pupils at St Patrick's","Kalchini",""),
 ("st-johns.jpg","st-johns","Pupils at St John's","Nagrakata",""),
 ("svsp.jpg","svsp","Pupils at Educo-Ramakrishna Vidyapith","Sitarampur",""),
 ("digambarpur.jpg","digambarpur","A classroom at Digambarpur Angikar","Digambarpur",""),
 ("digambarpur-computers.jpg","digambarpur","A computer class","Digambarpur",""),
 ("tangra.jpg","tangra","Children in Tangra","Tangra, Kolkata",""),
 ("tangra-kg.jpg","tangra-kg","Tangra Kindergarten","Tangra, Kolkata","2010 to 2020"),
 ("muskaan.jpg","muskaan","Children at Muskaan School","Dharavi, Mumbai",""),
 ("muskaan-class.jpg","muskaan","Children and their teacher in class","Dharavi, Mumbai",""),
 ("muskaan-teachers.jpg","muskaan","The Muskaan teachers","Dharavi, Mumbai",""),
 ("kerala-book.jpg","kerala","A child reading","Kerala","2008 to 2009"),
 ("tangra-class.jpg","tangra-kg","Kindergarten pupils with their teacher","Tangra, Kolkata","2010 to 2020"),
 ("tangra-children.jpg","tangra-kg","Children at Tangra Kindergarten","Tangra, Kolkata","2010 to 2020"),
 ("tangra-shazia-khatoon.jpg","tangra-kg","Shazia Khatoon, principal","Tangra, Kolkata","2010 to 2020"),
 ("tangra-arvind-sinha.jpg","tangra-kg","Arvind Sinha, who began the project with Educo","Tangra, Kolkata","2010 to 2020"),
]
PORTRAITS={"tangra-shazia-khatoon.jpg","tangra-arvind-sinha.jpg"}
def photo_meta(p):
    f,sid,cap,place,yr=p
    sc=SCHOOL_BY_ID.get(sid) or {}
    return dict(file=f,sid=sid,cap=cap,place=place,yr=yr,region=sc.get("region",REGION.get(sid,("",""))[0]),state=sc.get("state",REGION.get(sid,("",""))[1]))

# ---------- VIDEOS. platform "yt" (YouTube id) or "vimeo". schools = school ids it belongs to.
VIDEOS=[
 ("yt","LtzwnGhHo5A","Sheana Keane visits Educo Assam","Assam","Dec 2019","11:57",["prabhat-tara","st-stanislaus","st-xaviers"]),
 ("yt","qFUx-gqlHoI","Educo, gifting education","India","Dec 2016","6:08",[]),
 ("yt","Qfr-wXzjBjw","Educo Saibaba Path Kindergarten in Mumbai","Mumbai","Jan 2011","3:34",["saibaba"]),
 ("yt","5Zi2Nwc2JVA","St Xavier's, Pengaree, Assam: video 2","Assam","Dec 2010","13:30",["st-xaviers"]),
 ("yt","5oZ8ty_1EMc","Educo: thank you","India","Nov 2012","0:24",[]),
 ("yt","beI9lRnjQuk","St Xavier's School, Pengaree, 2011","Assam","Jan 2011","5:34",["st-xaviers"]),
 ("yt","SgWkUR_h_18","Educo charity update, November 2010","India","Nov 2010","3:28",[]),
 ("vimeo","12165727","The proposed kindergarten at Tangra, Kolkata","Kolkata","","2:59",["tangra-kg"]),
 ("yt","fGjrRzsIkSk","Educo India","India","Aug 2011","3:00",[]),
 ("yt","NZ56dv2vCzc","St Xavier's, Pengaree, Assam","Assam","Dec 2010","9:10",["st-xaviers"]),
 ("yt","iwIA-R6x7tM","Educo: a video about our work in India","India","Nov 2010","9:09",[]),
]
VREGION={"Mumbai":"Mumbai","Assam":"Assam","Kolkata":"Kolkata","India":""}

# ---------- REPORTS. (year, title, file in this folder, old address). A file that exists here is linked. A missing file shows a yellow note.
REPORTS=[
 ("2026","Educo 2026 update (all schools)","educo-report-2026.pdf","https://educo.ie/pdf/Educo_Brochure_2026.pdf"),
 ("2026","Saibaba Path 2026 update","educo-saibaba-path-2026-update.pdf","https://educo.ie/pdf/Educo_Saibaba_Path_2026_update.pdf"),
 ("2024","Educo Ireland annual report 2024","reports/educo-ireland-annual-report-2024.pdf","https://educo.ie/pdf/Educo_Brochure_2024.pdf"),
 ("2023","Educo Ireland annual report 2023","reports/educo-ireland-annual-report-2023.pdf","https://educo.ie/pdf/Educo_Ireland_Annual_Report_2023.pdf"),
 ("2022 to 2023","Saibaba Path annual report 2022 to 2023","reports/saibaba-path-annual-report-2022-2023.pdf","https://educo.ie/pdf/Educo_Saibaba_Path_Annual_Report_2022_2023.pdf"),
 ("2016 to 2017","Annual report 2016 to 2017","reports/annual-report-2016-2017.pdf","https://educo.ie/wp-content/uploads/2018/09/Educo_Annual_Report_DEC_2017.pdf"),
 ("2014 to 2015","Annual report 2014 to 2015","reports/annual-report-2014-2015.pdf","https://drive.google.com/file/d/0B0jcx5G18YRdSWN5bnhOMEEwRW8/view"),
 ("2013 to 2014","Annual report 2013 to 2014","reports/annual-report-2013-2014.pdf","https://drive.google.com/file/d/0B0jcx5G18YRdVEpqYjdqVy1iTG8/view"),
 ("2012 to 2013","Annual report 2012 to 2013","reports/annual-report-2012-2013.pdf","https://educo.in/wp-content/uploads/2014/11/Annual-report-12-13compressed.pdf"),
 ("2011 to 2012","Annual report 2011 to 2012","reports/annual-report-2011-2012.pdf","https://educo.in/wp-content/uploads/2014/11/Annual-report-11-12compressed.pdf"),
 ("2010 to 2011","Annual report 2010 to 2011","reports/annual-report-2010-2011.pdf","https://educo.in/wp-content/uploads/2014/11/Annual-report-10-11compressPdf.pdf"),
]
import os
def reports_html():
    rows=""
    for yr,t,fn,old in REPORTS:
        if os.path.exists(fn): link=f'<a href="{fn}"><b>{E(t)}</b></a>'; note=""
        else: link=f'<b>{E(t)}</b>'; note=f' <span class="todo">Pijus: copy {E(old)} to {E(fn)}</span>'
        rows+=f'<li><span class="yr">{E(yr)}</span><span>{link}{note}</span></li>'
    return f'<ul class="reports">{rows}</ul>'
import urllib.parse
def osm(place,state=""):
    parts=[]
    for x in (place,state,"India"):
        if x and x.lower() not in " ".join(parts).lower(): parts.append(x)
    return "https://www.openstreetmap.org/search?query="+urllib.parse.quote(", ".join(parts))
def fig(p):
    m=photo_meta(p); tag=" · ".join(x for x in (m["place"],m["state"],m["yr"]) if x)
    return f'<figure data-region="{E(m["region"])}"><a href="img/{m["file"]}"><img{" class=\"pt\"" if m["file"] in PORTRAITS else ""} src="img/{m["file"]}" alt="{E(m["cap"])}" loading="lazy"></a><figcaption><b>{E(m["cap"])}</b><br>{E(tag)} · <a href="{osm(m["place"],m["state"])}" target="_blank" rel="noopener">Map</a></figcaption></figure>'
def vid(v):
    pf,vid_id,t,place,when,dur,_=v
    url=f"https://www.youtube.com/watch?v={vid_id}" if pf=="yt" else f"https://vimeo.com/{vid_id}"
    site="YouTube" if pf=="yt" else "Vimeo"
    reg=VREGION.get(place,"")
    meta=" · ".join(x for x in (place,when,dur+" min") if x)
    return f'<article class="vid" data-region="{E(reg)}"><a class="play" href="{url}" target="_blank" rel="noopener" aria-label="Watch {E(t)} on {site}"><span></span></a><div><b>{E(t)}</b><br><span class="note">{E(meta)}</span><br><a href="{url}" target="_blank" rel="noopener">Watch on {site}</a></div></article>'
FILTER_JS="<script>for(const b of document.querySelectorAll('.chips button'))b.addEventListener('click',()=>{document.querySelectorAll('.chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=b.dataset.f;document.querySelectorAll('[data-region]').forEach(el=>{el.hidden=r!==''&&el.dataset.region!==r})})</script>"

def card(s):
    first=s["text"].split(". ")[0].rstrip(".")+"."
    return f'''<article class="card" id="{s["id"]}"><a href="school-{s["id"]}.html"><img src="img/{s["img"]}" alt="Pupils at {E(s["name"])}" loading="lazy"></a><div>
<h3><a href="school-{s["id"]}.html">{E(s["name"])}</a></h3><div class="place">{E(s["place"])}</div>{facts(s)}<p>{E(first)}</p></div></article>'''

total=sum(s["pupils"] for s in SCHOOLS)
girls=round(sum(s["pupils"]*s["girls"] for s in SCHOOLS)/total)


def person(fn,name,role=""):
    return f'<figure><img src="img/people/{fn}.jpg" alt="{E(name)}" width="90" height="112" loading="lazy"><figcaption><b>{E(name)}</b>{("<br>"+E(role)) if role else ""}</figcaption></figure>'
PEOPLE_IE=[("grattan-boylan","Grattan Boylan","Chair"),("tom-mcgovern","Tom McGovern","CEO"),("neelam-mcevoy","Neelam McEvoy","Trustee"),("eoin-gilley","Eoin Gilley","Trustee"),("shane-gould","Shane Gould","Trustee")]
PEOPLE_FR=[("philippe-de-lafaye","Philippe de Lafaye"),("xavier-sebaux","Xavier Sebaux"),("sabine-sebaux","Sabine Sebaux"),("xavier-mesnard","Xavier Mesnard"),("ann-mesnard","Ann Mesnard")]
PEOPLE_IN=[("meenal-srinivasan","Meenal Srinivasan","Founder trustee"),("vibhahkar-kelkar","Vibhahkar Kelkar","Trustee")]
def people_ie(): return '<div class="people">'+"".join(person(*p) for p in PEOPLE_IE)+'</div>'
def people_fr(): return '<div class="people">'+"".join(person(f,n) for f,n in PEOPLE_FR)+'</div>'
def people_in(): return '<div class="people">'+"".join(person(*p) for p in PEOPLE_IN)+'</div>'


_mx=max(x["pupils"] for x in SCHOOLS)
_bars="".join(f'<a class="hbar" href="school-{x["id"]}.html"><span class="bl">{E(x["name"])}</span><span class="bt"><i style="width:{round(100*x["pupils"]/_mx)}%"></i></span><span class="bn">{x["pupils"]}</span></a>' for x in sorted(SCHOOLS,key=lambda x:-x["pupils"]))
dashboard=f'''<section class="band"><div class="wrap"><h2>Our schools at a glance</h2>
<div class="stats"><div class="stat"><b>{total:,}</b>pupils, 2026</div><div class="stat"><b>{girls}%</b>are girls</div><div class="stat"><b>{sum(x["teachers"] for x in SCHOOLS)}</b>teachers in our schools</div><div class="stat"><b>15,000+</b>Mumbai city teachers trained since 2020</div></div>
<div class="hbars" aria-label="Pupils in each school">{_bars}</div>
<p class="note">Figures from each school's 2026 report. Teacher training: Saibaba Path 2026 update. We update this once a year.</p></div></section>'''

# ---------- HOME
home=f'''
<section class="band"><div class="wrap hero">
<div><h1>Gifting education to India's poorest children</h1>
<p class="lead">Educo is an Irish charity. We build and run schools in India, and we teach in English, so our pupils can get good jobs.</p>
<p><a class="btn" href="donate.html">Donate</a> <a class="btn ghost" href="schools.html">See our schools</a></p>
<div class="stats"><div class="stat"><b>{total:,}</b>pupils in school today</div><div class="stat"><b>{len(SCHOOLS)}</b>schools and centres</div><div class="stat"><b>{girls}%</b>of our pupils are girls</div><div class="stat"><b>100%</b>of donations go to our schools</div></div></div>
<img src="img/cover.jpg" alt="Girls writing in a classroom at an Educo school"></div></section>
{dashboard}

<section class="band alt"><div class="wrap two">
<div><h2>From our first kindergarten class to data analyst</h2>
<p>Janhavi Barai was the first pupil of our Saibaba Path school in Mumbai. Like every child there, she paid no fees.</p>
<p>She won medals, spoke at school events and finished school. She went on to study IT. In 2026 she joined SafeGold as a Data Analyst.</p>
<p>Every pupil in our schools can follow her.</p></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><img src="img/janhavi-kindergarten.jpg" alt="Saibaba Path's first kindergarten class"><img src="img/janhavi.jpg" alt="Janhavi Barai today"></div>
</div></section>

<section class="band"><div class="wrap two">
<img src="img/robotics.jpg" alt="Saibaba Path robotics team with their award" loading="lazy">
<div><h2>Our model school teaches teachers</h2>
<p>Saibaba Path is the official teacher-training partner of Mumbai's city council. Educo India has trained over 15,000 city teachers since 2020.</p>
<p>Its pupils win too. The robotics team came second in India in the FIRST Tech Challenge in 2024-25. The girls' football team was the first city council school to win the Mumbai schools championship.</p>
<p><a href="schools.html#saibaba">More about Saibaba Path</a></p></div></div></section>

<section class="band alt"><div class="wrap two">
<div><h2>Building now: Tangra Primary School</h2>
<p>Educo Kolkata bought land in East Kolkata in December 2026. The new school opens in late 2027 or early 2028 for 300 primary pupils. The build costs about €300,000.</p>
<p><a class="btn" href="tangra.html">Help us build it</a></p></div>
<img src="img/tangra.jpg" alt="Children in Tangra, East Kolkata" loading="lazy"></div></section>

<section class="band"><div class="wrap"><div class="cta">
<div><h2>€300 keeps a child in school for a year</h2><p>Give by card, PayPal or bank transfer. <b>100% of your gift goes to our schools.</b></p><a class="btn" href="donate.html">Donate</a></div>
<img class="qr" src="img/qr-donate.png" alt="QR code to donate"></div></div></section>'''

# ---------- SCHOOLS
cards="".join(card(s) for s in SCHOOLS)
fut="".join(f'<article class="card"><div><h3>{E(n)}</h3><div class="place">{E(p)}</div><p>{E(t)}</p>{f"<a href=\"{l}\">Find out more</a>" if l else ""}</div></article>' for n,p,t,l in FUTURE)
past="".join(f'<article class="card"><a href="school-{p["id"]}.html"><img src="img/{p["img"]}" alt="{E(p["name"])}" loading="lazy"></a><div><h3><a href="school-{p["id"]}.html">{E(p["name"])}</a></h3><div class="place">{E(p["place"])}</div><p>{E(p["blurb"])}</p></div></article>' for p in PAST)
rows="".join(f'<tr><td><a href="school-{s["id"]}.html">{E(s["name"])}</a></td><td class="n">{s["pupils"]}</td><td class="n">{s["girls"]}%</td><td class="n">{s["teachers"]}</td></tr>' for s in SCHOOLS)
schools=f'''
<section class="band"><div class="wrap"><h1>Our schools</h1>
<p class="lead">{len(SCHOOLS)} schools and centres in Mumbai, Assam, Kolkata and West Bengal teach {total:,} pupils. Figures are for 2026. Click a school for its photos and videos.</p>
<div class="scroll"><table><thead><tr><th>School</th><th class="n">Pupils</th><th class="n">Girls</th><th class="n">Teachers</th></tr></thead><tbody>{rows}
<tr><td><b>Total</b></td><td class="n"><b>{total:,}</b></td><td class="n"><b>{girls}%</b></td><td class="n"><b>{sum(s["teachers"] for s in SCHOOLS)}</b></td></tr></tbody></table></div></div></section>
<section class="band alt"><div class="wrap"><h2 id="today">Schools today</h2><div class="cards">{cards}</div></div></section>
<section class="band"><div class="wrap"><h2 id="coming">Coming next</h2><div class="cards">{fut}</div></div></section>
<section class="band alt"><div class="wrap"><h2 id="past">Where we have worked:</h2><div class="cards">{past}</div></div></section>'''

# ---------- TANGRA
tangra=f'''
<section class="band"><div class="wrap hero"><div><h1>Tangra Primary School</h1>
<p class="lead">A new school on a new site at 48/49 RNC Road, Tangra, Kolkata 700015.</p>
<table><tbody><tr><th>Land</th><td>Bought by Educo Kolkata, December 2026</td></tr><tr><th>Pupils</th><td>300 primary pupils</td></tr><tr><th>Build cost</th><td>About €300,000, in phases</td></tr><tr><th>Opening</th><td>Late 2027 or early 2028</td></tr><tr><th>Build team</th><td>Iram Firdosh, Saban Khan and Shazia Khatoon</td></tr></tbody></table></div>
<img src="img/tangra.jpg" alt="Children in Tangra"></div></section>
<section class="band alt"><div class="wrap two"><div><h2>Why Tangra</h2>
<p>Tangra is one of the poorest parts of Kolkata. From 2010 to 2020 we ran a kindergarten nearby. It taught over 200 children a year. Shazia Khatoon was its principal. <a href="school-tangra-kg.html">Read about the kindergarten</a>.</p>
<p>Families kept asking for a full primary school. This new school is our answer.</p></div>
<div><h2>Raised so far</h2><p class="lead">€110,000 of €300,000</p>
<div style="height:16px;border-radius:8px;background:var(--line);overflow:hidden"><div style="width:37%;height:100%;background:var(--green)"></div></div>
<p class="note">Updated once a year. About 37% raised.</p></div></div></section>
<section class="band"><div class="wrap"><div class="cta"><div><h2>Name a classroom</h2><p>Each phase needs funding: classrooms, toilets, a computer room and furniture. Phase 1 costs about €50,000.</p><a class="btn" href="donate.html">Donate to Tangra</a></div><img class="qr" src="img/qr-donate.png" alt="QR code to donate"></div></div></section>'''

# ---------- DONATE
donate=f'''
<section class="band"><div class="wrap two"><div><h1>Give a child a school place</h1>
<p class="lead"><b>100% of your gift goes to our schools in India.</b> We take no admin fees.</p>
<table><tbody><tr><td>Keep a pupil in school for a year</td><td class="n">€300</td></tr><tr><td>Pay a rural teacher for a year</td><td class="n">€1,500</td></tr><tr><td>Build a sports pitch</td><td class="n">€5,000</td></tr><tr><td>Equip a computer lab</td><td class="n">€10,000</td></tr><tr><td>Run a rural school for a year</td><td class="n">€20,000</td></tr><tr><td>Build phase 1 of a school</td><td class="n">€50,000</td></tr></tbody></table>
<p style="margin-top:20px"><a class="btn" href="{PAYPAL}">Donate by card or PayPal</a></p>
<p class="note"><span class="todo">Card, Apple Pay and Google Pay through iDonate.ie: link to add.</span></p></div>
<div><h2>Bank transfer or standing order</h2>
<div class="bank">Educo Philanthropic Fund<br>Bank of Ireland, Church Square, Monaghan<br>IBAN <code id="iban">IE73 BOFI 9034 8875 3697 77</code><button class="copy" data-c="iban">Copy</button><br>BIC <code id="bic">BOFI IE 2D</code><button class="copy" data-c="bic">Copy</button></div>
<p style="margin-top:14px"><b>Bank transfer takes nothing off your gift.</b> Set up a monthly standing order in your banking app. Use your name as the reference.</p>
<h2 style="margin-top:28px">Your receipt</h2><p>Every donor can have an official dated Educo receipt by email. Ask here after you give.</p><p><a class="btn ghost" href="https://tally.so/r/8NK60o">Get your gift receipt</a></p>
<h2 style="margin-top:28px">Scan to give</h2><img class="qr" src="img/qr-donate.png" alt="QR code to donate by card or PayPal"></div></div></section>
<section class="band alt" id="tax"><div class="wrap two"><div><h2>Make your gift go further</h2>
<p><b>Step 1.</b> Give by card, PayPal or bank transfer. That is all you must do.</p>
<p><b>Step 2 (optional).</b> Irish taxpayers can add a PPS number. Educo then claims tax relief from Revenue. It costs you nothing.</p>
<p>The relief is 31% of the grossed-up gift. A gift of €250 or more in a year becomes about €362 for our schools. Revenue sets this rate. You must pay enough Irish tax to cover it.</p>
<p><a class="btn" href="https://tally.so/r/ArdqJN">Add your PPS number</a></p>
<p class="note">Educo Philanthropic Fund. CHY 17147. CRA 20063252. Your PPS number goes to Educo's trustees only. We use it only to claim relief. We email your official dated receipt. Source: <a href="https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/donations-and-covenants/charitable-donations/index.aspx">Revenue</a>.</p></div>
<div><h2>Companies</h2><p>Companies can give and claim tax relief. Ask us about naming a classroom or a school: <a href="mailto:grattan@educo.ie">grattan@educo.ie</a>.</p>
<h2>Donors in France</h2><p><a href="france.html">Give through Educo France</a>.</p></div></div></section>
<section class="band"><div class="wrap"><h2>Questions about giving</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(a.replace("{TOTAL}",f"{total:,}"))}</p>" for q,a in FAQ)}</div></section>
<script>{{for(const b of document.querySelectorAll('.copy'))b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.c).textContent);b.textContent='Copied'}}catch(e){{b.textContent='Select and copy'}}}})}}</script>'''

# ---------- ABOUT
reports_short=reports_html().split('</li>')[0]+'</li>'+reports_html().split('</li>')[1]+'</li>'
reports_short=reports_short.replace('<ul class="reports">','')
about=f'''
<section class="band"><div class="wrap two"><div><h1>About Educo</h1>
<p class="lead">Educo was founded in Ireland in 2006. Its aim is to educate children in India.</p>
<p>Educo India has been a registered charitable trust since 2009. Volunteers run Educo in Ireland and France. Local partners run each school.</p>
<h2>What we stand for</h2><ol class="steps">
<li><b>We teach in English.</b> English is the best route to a good job.</li>
<li><b>We keep girls in school.</b> We aim for half of our pupils to be girls.</li>
<li><b>We train local teachers.</b> Local people teach local children.</li>
<li><b>We teach computer skills.</b> Every child leaves school able to use a computer.</li>
<li><b>100% of donations go to our schools.</b> We take no admin fees.</li></ol></div>
<img src="img/saibaba-celebration.jpg" alt="Parents and pupils at a Saibaba Path celebration"></div></section>
<section class="band alt"><div class="wrap"><h2>Our people</h2>
<h3>Ireland</h3>{people_ie()}<h3 style="margin-top:14px">France</h3>{people_fr()}<h3 style="margin-top:14px">India</h3>{people_in()}
<p class="note">Everyone on this page is a volunteer.</p></div></section>
<section class="band alt" id="finance"><div class="wrap two"><div><h2>100% of donations go to our schools</h2>
<p class="lead">We take no admin fees. Nothing is deducted from your gift.</p></div>
<div><ul class="tick"><li><b>Everyone at Educo is a volunteer.</b> Nobody in Ireland or France takes a salary.</li>
<li><b>A corporate funder pays our admin costs.</b> That includes banking and similar costs.</li>
<li><b>Every euro you give reaches the schools.</b> Our partners report to us each year.</li></ul>
</div></div></section>
<section class="band"><div class="wrap two"><div><h2>Reports</h2><ul class="reports">{reports_short}</ul><p><a href="media.html#reports"><b>All past reports, 2010 to 2026</b></a></p></div>
<div id="contact"><h2>Contact us</h2><p>Educo Philanthropic Fund<br>Milltown Business Park, Milltown, Co. Monaghan, H18 X727<br>Phone +353 47 76509<br>Email <a href="mailto:grattan@educo.ie">grattan@educo.ie</a></p></div></div></section>'''

# ---------- FRANCE (French)
france=f'''
<section class="band"><div class="wrap two"><div><h1>Educo France</h1>
<p class="lead">Des bénévoles en France collectent des fonds pour deux écoles en Inde.</p>
<p>Educo France soutient l'école St Peter &amp; St Paul's à Malbazar et l'école Educo Digambarpur Angikar dans les Sundarbans, au Bengale-Occidental.</p>
<p>Ces deux écoles enseignent en anglais à 505 enfants. La moitié sont des filles.</p>
<p><a class="btn" href="mailto:educofrance@gmail.com">Contacter Educo France</a></p>
<p class="note">educofrance@gmail.com</p></div>
<img src="img/digambarpur.jpg" alt="Une salle de classe à Digambarpur Angikar"></div></section>
<section class="band alt" id="finances"><div class="wrap two"><div><h2>100 % de votre don va aux écoles</h2><p><b>Educo ne prélève rien.</b> Tous les membres d'Educo sont bénévoles. Un financeur d'entreprise prend en charge nos frais d'administration et nos frais bancaires.</p>
<p class="note" style="border-left:4px solid var(--green);padding-left:12px"><b>Frais de 5 % du réseau Giving Europe.</b> La Fondation de France prélève 5 % sur chaque don qui passe par le réseau Transnational Giving Europe, désormais Giving Europe. Un financeur d'entreprise prend en charge ces 5 %. Vous ne payez rien de plus. Les écoles reçoivent la totalité de votre don.</p>
<h2>Faire un don avec réduction d'impôt</h2>
<p>Vous donnez par la Fondation de France, qui travaille avec le réseau Transnational Giving Europe. Elle vous envoie un reçu fiscal. Un don de 100 € vous coûte alors 34 €.</p>
<ol class="steps"><li><b>Par carte (le plus simple).</b> Ouvrez <a href="https://dons.fondationdefrance.org/tge/~mon-don?_cv=1">la page des dons</a>. Choisissez le pays Irlande. Choisissez « TGE - Educo Philanthropic Fund ». Indiquez le montant. Remplissez vos coordonnées. Validez. Vous recevez votre reçu fiscal par e-mail.</li>
<li><b>Par chèque.</b> Libellez-le à l'ordre de « FDF/TGE/EDUCO Fund/Ireland ». Envoyez-le à la Fondation de France, à l'attention de Noura Kihel, 40 avenue Hoche, 75008 Paris. Joignez <a href="Educo-Formulaire-France.pdf">le formulaire</a>.</li>
<li><b>Par virement.</b> Le bénéficiaire est la Fondation de France. IBAN FR76 3005 6005 0205 0200 0363 678. BIC CCFRFRPP. Libellé: « FDF/TGE/EDUCO Fund/Ireland ». Écrivez ensuite à <a href="mailto:tge@fdf.org">tge@fdf.org</a> avec votre adresse postale pour recevoir le reçu.</li></ol>
<p class="note">Particuliers: réduction d'impôt de 66 % du don, dans la limite de 20 % du revenu imposable. Entreprises: 60 %, dans la limite de 5 ‰ du chiffre d'affaires. Le reçu arrive sous trois semaines. Il n'existe pas pour un don de 5 € ou moins. Ces dons n'ouvrent pas droit à la réduction de l'IFI. Source: <a href="Educo-Formulaire-France.pdf">formulaire TGE</a>. <span class="todo">À confirmer avec tge@fdf.org: le lien, l'IBAN et le prélèvement de 5 % sont-ils à jour? Le réseau s'appelle désormais Giving Europe (juin 2026).</span></p></div>
<div><h2>L'équipe</h2><p>Vous donnez à des personnes que vous connaissez. Voici le conseil d'Educo France.</p>{people_fr()}</div></div></section>
<section class="band"><div class="wrap cards">{card(SCHOOLS[7])}{card(SCHOOLS[13])}</div></section>'''


# ---------- MEDIA (photos, videos, past reports)
chips='<div class="chips" role="group" aria-label="Filter by region"><button data-f="" aria-pressed="true">All India</button>'+"".join(f'<button data-f="{r}" aria-pressed="false">{r}</button>' for r in REGIONS)+'</div>'
vids="".join(vid(v) for v in VIDEOS)
figs="".join(fig(p) for p in PHOTOS)
media=f'''
<section class="band"><div class="wrap"><h1>Photos and videos</h1>
<p class="lead">Pupils, classrooms and teachers across India. Each photo shows its school, place and year. Pick a region to filter.</p>
{chips}
<h2 id="videos">Videos</h2><div class="vids">{vids}</div>
<p class="note">Each video opens on YouTube or Vimeo in a new tab. Nothing loads from them until you click.</p>
<h2 id="photos" style="margin-top:28px">Photos</h2><div class="gallery">{figs}</div>
<p class="note"><span class="todo">Pijus: add the old photos here. Copy them from educo.ie/wp-content/uploads/photo-gallery/ into img/archive/, then add one line each to PHOTOS in build.py. Gallery captions are in the old file names only.</span></p>
</div></section>
<section class="band alt" id="reports"><div class="wrap"><h2>Past reports</h2><p>Every Educo annual report since 2010.</p>{reports_html()}</div></section>
{FILTER_JS}'''


def past_page(p):
    sid=p["id"]
    ph=[x for x in PHOTOS if x[1]==sid and x[0]!=p["img"]]
    gal=f'<h2>Photos</h2><div class="gallery">{"".join(fig(x) for x in ph)}</div>' if ph else ""
    vs=[v for v in VIDEOS if sid in v[6]]
    vg=f'<h2 style="margin-top:20px">Videos</h2><div class="vids">{"".join(vid(v) for v in vs)}</div>' if vs else ""
    facts_="".join(f"<span>{E(f)}</span>" for f in p["facts"])
    paras="".join(f"<p>{E(t)}</p>" for t in p["paras"])
    nxt=f'<p><a href="{p["next"][1]}"><b>{E(p["next"][0])}</b></a></p>' if p.get("next") else ""
    todo=f'<p class="note"><span class="todo">{E(p["todo"])}</span></p>' if p.get("todo") else ""
    return f'''
<section class="band"><div class="wrap"><p class="crumb"><a href="schools.html#past">← Where we have worked</a></p>
<div class="hero"><div><h1>{E(p["name"])}</h1><div class="place">{E(p["place"])} · {E(p["state"])} · <a href="{osm(p["place"],p["state"])}" target="_blank" rel="noopener">Map</a></div><div class="facts">{facts_}</div>{paras}<p class="note">{E(p["people"])}</p>{nxt}{todo}<p><a class="btn" href="donate.html">Donate</a></p></div>
<img class="small" src="img/{p["img"]}" alt="{E(p["name"])}"></div>
{gal}{vg}</div></section>'''
# ---------- SCHOOL PAGES
PRINCIPALS={"st-peter-paul":("sangeeta-kiro","Sangeeta Kiro","Principal")}
def school_page(s):
    sid=s["id"]
    pr='<div class="people">'+person(*PRINCIPALS[sid])+'</div>' if sid in PRINCIPALS else ""
    ph=[p for p in PHOTOS if p[1]==sid]
    extra=[p for p in ph if p[0]!=s["img"]]
    gal=f'<h2>Photos</h2><div class="gallery">{"".join(fig(p) for p in extra)}</div>' if extra else ""
    vs=[v for v in VIDEOS if sid in v[6]]
    vg=f'<h2 style="margin-top:20px">Videos</h2><div class="vids">{"".join(vid(v) for v in vs)}</div>' if vs else ""
    ind='<p>Educo India, the trust that runs this school: <a href="https://educoindia.org" target="_blank" rel="noopener"><b>educoindia.org</b></a></p>' if sid=="saibaba" else ""
    fr='<p><a href="france.html">Educo France supports this school. Informations en français</a></p>' if sid in ("st-peter-paul","digambarpur") else ""
    return f'''
<section class="band"><div class="wrap"><p class="crumb"><a href="schools.html">← All schools</a></p>
<div class="hero"><div><h1>{E(s["name"])}</h1><div class="place">{E(s["place"])} · {E(s["state"])} · <a href="{osm(s["place"],s["state"])}" target="_blank" rel="noopener">Map</a></div>{facts(s)}<p>{E(s["text"])}</p><p class="note">{E(s["people"])}</p>{pr}{fr}{ind}<p><a class="btn" href="donate.html">Donate</a></p></div>
<img src="img/{s["img"]}" alt="Pupils at {E(s["name"])}"></div>
{gal}{vg}</div></section>'''

for fn,t,d,b,lang in [("index.html","Educo: Irish charity building schools in India","Educo is an Irish charity. We build and run English-medium schools for India's poorest children. 100% of donations go to the schools.",home,"en"),
 ("schools.html","Our schools in India | Educo",f"Educo's {len(SCHOOLS)} schools and centres in Mumbai, Assam, Kolkata and West Bengal teach {total:,} pupils. See 2026 figures, photos and videos.",schools,"en"),
 ("tangra.html","Tangra Primary School, Kolkata | Educo","Help Educo build a new primary school for 300 children in Tangra, one of the poorest parts of Kolkata. Name a classroom.",tangra,"en"),
 ("donate.html","Donate to Educo: card, PayPal, transfer","Give to Educo by card, PayPal or bank transfer. 100% goes to our schools in India. Irish taxpayers can add tax relief on gifts of 250 euro or more.",donate,"en"),
 ("about.html","About Educo | Irish charity, India schools","Who we are: an Irish charity founded in 2006. Our people, annual reports, finances and contact details. CRA 20063252, CHY 17147.",about,"en"),
 ("media.html","Photos and videos of Educo schools in India","Photos and videos of Educo schools in India, tagged by place and year. Every past annual report.",media,"en"),
 ("france.html","Educo France: écoles au Bengale-Occidental","Educo France soutient deux écoles au Bengale-Occidental. 100% des dons vont aux écoles. Découvrez l'équipe et comment donner.",france,"fr")]:
    open(fn,"w").write(page(fn,t,d,b,lang))
for pa in PAST:
    open(f"school-{pa['id']}.html","w").write(page(f"school-{pa['id']}.html",pa["name"]+" | Educo",pa["blurb"],past_page(pa),"en"))
for sc in SCHOOLS:
    open(f"school-{sc['id']}.html","w").write(page(f"school-{sc['id']}.html",sc["name"]+" | Educo",short(sc["text"]),school_page(sc),"en"))

import os
pages=[f for f in sorted(os.listdir(".")) if f.endswith(".html")]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'<url><loc>{BASE}/{"" if f=="index.html" else f}</loc><lastmod>{TODAY}</lastmod></url>\n' for f in pages)+'</urlset>\n')
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open("llms.txt","w").write(f"""# Educo

> Educo Philanthropic Fund is an Irish charity (CRA 20063252, CHY 17147, founded 2006). It funds and runs English-medium schools for India's poorest children. 100% of donations go to the schools. Everyone at Educo is a volunteer. A corporate funder pays admin and banking costs.

Key facts (2026): {len(SCHOOLS)} schools and centres. {total:,} pupils. {girls}% girls. Places: Mumbai, Assam, Kolkata, North Bengal, Sundarbans. Saibaba Path has trained over 15,000 Mumbai city teachers since 2020. A new primary school in Tangra, Kolkata needs about 300,000 euro.

Contact: Educo Philanthropic Fund, Milltown Business Park, Milltown, Co. Monaghan, H18 X727, Ireland. Phone +353 47 76509. Email grattan@educo.ie.

## Pages
- [Home]({BASE}/): what Educo does
- [Our schools]({BASE}/schools.html): every school with 2026 figures
- [Tangra Primary School]({BASE}/tangra.html): the new school appeal
- [Donate]({BASE}/donate.html): card, PayPal, bank transfer, tax relief for Irish taxpayers, receipts
- [About]({BASE}/about.html): people, reports, finances
- [Photos and videos]({BASE}/media.html)
- [Educo France]({BASE}/france.html): en français
""")
print("built",total,girls)
R={"/who-we-are/":"about.html","/schools/":"schools.html","/schools/assam/":"schools.html#today","/schools/kolkata/":"schools.html#today","/schools/mumbai/":"schools.html#today","/schools/west-bengal/":"schools.html#today","/schools/future-projects/":"schools.html#coming",
 "/pengaree-school/":"school-st-xaviers.html","/konapathar/":"school-st-stanislaus.html","/bogapani/":"school-prabhat-tara.html","/tangra/":"tangra.html","/saibaba-path/":"school-saibaba.html","/muskaan-school/":"school-muskaan.html",
 "/st-peter-st-pauls/":"school-st-peter-paul.html","/st-thomas/":"school-st-thomas.html","/washabari/":"school-st-marys.html","/silliguri/":"schools.html#coming","/st-conleths/":"schools.html#today",
 "/media/":"media.html","/media/photos/":"media.html#photos","/media/videos/":"media.html#videos","/annual-reports/":"media.html#reports","/donate/":"donate.html","/contact-educo/":"about.html#contact"}
open("redirects.txt","w").write("Old address on educo.ie -> new page. Set these up as 301 redirects.\n"+"\n".join(f"{a}  ->  /{b}" for a,b in R.items())+"\n")
