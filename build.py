#!/usr/bin/env python3
"""Vianjali Reads — reading-first static blog. Regenerate: python3 build.py
Add a post later by appending a dict to POSTS (slug, img, cat, title, desc, body, shop)
and re-running; homepage cards, sitemap, news-sitemap and feed update automatically."""
import os, json, html, glob
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://reads.vianjali.in"
DATE = "2027-01-02"

CSS = """
:root{--paper:#faf7ef;--paper2:#f3eee1;--ink:#2b2a24;--muted:#6f6a5c;--sage:#475c4c;--sage-d:#33453a;
--gold:#a98a3f;--gold-l:#c9ab63;--line:#e3dcc9;--card:#fffdf8;--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
--sans:-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--serif);font-size:19px;line-height:1.75;
-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:var(--sage);text-decoration-color:var(--gold-l);text-underline-offset:3px}
a:hover{color:var(--sage-d)}img{max-width:100%;height:auto;display:block}
::selection{background:#e8dcbb}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px;border-radius:2px}
.wrap{max-width:1120px;margin:auto;padding:0 22px}
.reading{max-width:68ch;margin:auto;padding:0 22px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 14px;z-index:50;font-family:var(--sans);font-size:14px}
/* header */
header{position:sticky;top:0;z-index:30;background:rgba(250,247,239,.96);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
header:before{content:"";display:block;height:3px;background:linear-gradient(90deg,var(--sage),var(--gold-l),var(--sage))}
.nav{display:flex;align-items:center;gap:20px;padding:14px 0;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink)}
.brand img{width:46px;height:46px;border-radius:50%;border:1px solid var(--line)}
.wordmark{line-height:1.15}.wordmark b{display:block;font-weight:600;letter-spacing:.22em;font-size:19px}
.wordmark b em{font-style:italic;letter-spacing:.06em;color:var(--sage);font-weight:500}
.wordmark span{display:block;font-family:var(--sans);font-size:9.5px;letter-spacing:.34em;color:var(--gold);text-transform:uppercase;margin-top:3px}
nav.main{margin-left:auto;font-family:var(--sans);font-size:13.5px;letter-spacing:.04em;display:flex;align-items:center;gap:4px;flex-wrap:wrap}
nav.main a{color:var(--ink);text-decoration:none;padding:7px 10px;border-radius:999px}
nav.main a:hover{background:var(--paper2);color:var(--sage-d)}
nav.main a.shop{background:var(--sage);color:#fff;padding:8px 16px;margin-left:8px}
nav.main a.shop:hover{background:var(--sage-d)}
/* masthead / hero */
.masthead{text-align:center;padding:72px 22px 30px}
.masthead .rule{width:64px;height:1px;background:var(--gold);margin:0 auto 22px;position:relative}
.masthead .rule:after{content:"";position:absolute;left:50%;top:-3px;width:7px;height:7px;background:var(--paper);border:1px solid var(--gold);transform:translateX(-50%) rotate(45deg)}
.kicker{font-family:var(--sans);letter-spacing:.34em;font-size:11.5px;color:var(--gold);text-transform:uppercase;margin:0}
.masthead h1{font-size:clamp(38px,6vw,64px);line-height:1.12;font-weight:500;margin:.28em auto .3em;max-width:16ch}
.masthead h1 em{color:var(--sage)}
.lede{max-width:58ch;margin:auto;color:var(--muted);font-size:20px;font-style:italic}
/* empty state + cards */
.empty{max-width:680px;margin:34px auto 10px;background:var(--card);border:1px solid var(--line);border-radius:18px;
padding:44px 38px;text-align:center;box-shadow:0 14px 40px rgba(71,92,76,.07)}
.empty h2{font-size:30px;font-weight:500;margin:.2em 0 .35em}
.empty p{color:var(--muted);margin:.4em auto;max-width:46ch}
.chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:22px 0 6px;padding:0;list-style:none}
.chips li{font-family:var(--sans);font-size:12.5px;letter-spacing:.06em;color:var(--sage-d);border:1px solid var(--line);
background:var(--paper2);border-radius:999px;padding:6px 14px}
.btn{display:inline-block;background:var(--sage);color:#fff!important;padding:11px 22px;border-radius:999px;
text-decoration:none;font-family:var(--sans);font-size:14.5px;margin-top:18px}
.btn:hover{background:var(--sage-d)}
.btn.ghost{background:transparent;color:var(--sage)!important;border:1px solid var(--sage);margin-left:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px;padding:30px 0 60px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;transition:transform .18s,box-shadow .18s}
.card:hover{transform:translateY(-3px);box-shadow:0 16px 36px rgba(71,92,76,.12)}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover}
.card .pad{padding:20px 22px 24px}.card h2{font-size:23px;line-height:1.32;margin:.35em 0;font-weight:600}
.card a{text-decoration:none;color:inherit}.card p{color:var(--muted);font-size:16.5px;line-height:1.6}
.meta{font-family:var(--sans);font-size:13px;color:var(--muted);letter-spacing:.02em}
.section{padding:26px 0 74px}
/* article typography */
.progress{position:fixed;top:0;left:0;height:3px;background:var(--gold);width:0;z-index:40}
article{padding:52px 0 70px}
article h1{font-size:clamp(34px,5vw,52px);line-height:1.16;font-weight:500;margin:.3em 0 .45em}
article h2{font-size:29px;line-height:1.3;font-weight:600;margin:1.7em 0 .5em}
article h2:before{content:"";display:block;width:38px;height:2px;background:var(--gold-l);margin-bottom:14px}
article h3{font-size:22px;margin:1.5em 0 .4em}
article p,article li{font-size:19.5px}
.prose>p:first-of-type::first-letter{float:left;font-size:64px;line-height:.86;padding:6px 12px 0 0;color:var(--sage);font-weight:600}
article blockquote{margin:2em 0;padding:4px 0 4px 26px;border-left:2px solid var(--gold);font-style:italic;font-size:22px;line-height:1.55;color:var(--sage-d)}
.pullquote{margin:2.2em auto;text-align:center;font-size:27px;line-height:1.45;font-style:italic;color:var(--sage-d);max-width:26ch}
.pullquote:before,.pullquote:after{content:"";display:block;width:44px;height:1px;background:var(--gold);margin:18px auto}
article hr{border:0;text-align:center;margin:2.4em 0}
article hr:after{content:"◆ ◆ ◆";color:var(--gold-l);font-size:10px;letter-spacing:1.2em}
figure{margin:34px 0}figure img{border-radius:14px;width:100%;aspect-ratio:16/9;object-fit:cover}
figcaption{font-family:var(--sans);font-size:13px;color:var(--muted);margin-top:10px;text-align:center}
.crumbs{font-family:var(--sans);font-size:13px;color:var(--muted)}.crumbs a{text-decoration:none}
.byline{display:flex;gap:12px;align-items:center;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0;margin:26px 0 8px}
.byline img{width:44px;height:44px;border-radius:50%}
.shop{background:var(--paper2);border:1px solid var(--line);border-radius:16px;padding:22px 24px;margin:40px 0;font-size:17px}
.shop .btn{margin-top:10px}
/* footer */
footer{background:var(--sage-d);color:#e9e4d2;margin-top:0}
footer .cols{display:grid;grid-template-columns:2fr 1fr 1fr 1.3fr;gap:36px;padding:56px 0 40px}
footer h3{font-family:var(--sans);font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--gold-l);margin:0 0 16px;font-weight:600}
footer p,footer li{font-size:16px;line-height:1.65;color:#d8d2bd}
footer ul{list-style:none;margin:0;padding:0}footer li{margin:7px 0}
footer a{color:#f0ead8;text-decoration:none}footer a:hover{color:#fff;text-decoration:underline;text-underline-offset:3px}
.fbrand{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.fbrand img{width:48px;height:48px;border-radius:50%}
.fbrand b{letter-spacing:.22em;font-size:18px;color:#fff}.fbrand b em{color:var(--gold-l)}
.fbrand span{display:block;font-family:var(--sans);font-size:9.5px;letter-spacing:.34em;color:var(--gold-l);text-transform:uppercase;margin-top:3px}
.bottom{border-top:1px solid rgba(233,228,210,.18);padding:18px 0 22px;font-family:var(--sans);font-size:13px;color:#b9b298;
display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
.cookie{position:fixed;left:16px;right:16px;bottom:16px;max-width:640px;margin:auto;background:var(--card);
border:1px solid var(--line);border-radius:14px;padding:14px 18px;font-family:var(--sans);font-size:14px;line-height:1.55;
box-shadow:0 10px 34px rgba(51,69,58,.2);z-index:35}
.cookie p{margin:0 0 10px}.cookie button{background:var(--sage);color:#fff;border:0;border-radius:999px;
padding:8px 18px;cursor:pointer;font-family:var(--sans);font-size:14px}
@media(max-width:820px){footer .cols{grid-template-columns:1fr 1fr}}
@media(max-width:640px){body{font-size:18px}article p,article li{font-size:18.5px}
nav.main{margin-left:0;width:100%}nav.main a{padding:6px 8px}nav.main a.shop{margin-left:4px}
.masthead{padding-top:48px}.empty{padding:34px 22px}footer .cols{grid-template-columns:1fr;gap:28px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.card{transition:none}}
"""

# No published posts yet — Vivek Sir will add them later, properly.
POSTS = [
{"slug": "makar-sankranti-2027-date-14-or-15-january", "img": "makar-sankranti-2027", "cat": "Festival guide",
"title": "Makar Sankranti 2027 Date: 14 or 15 January? Punya Kaal, Pongal, Lohri and Holiday List Explained",
"desc": "Makar Sankranti 2027 is observed on Friday 15 January, though the Sun enters Makara late on 14 January. Punya kaal, Lohri, Pongal, Uttarayan and bank holidays explained.",
"date": "2027-01-02", "datestr": "2 January 2027",
"alt": "Makar Sankranti 2027 kite festival on an Indian rooftop with family flying colourful kites and a brass thali of til-gud laddoos and chikki",
"caption": "Makar Sankranti 2027: kites in the January sky, til-gud on the thali, and one big question — is it 14 or 15 January?",
"keywords": "makar sankranti 2027 date, makar sankranti 2027 14 or 15 january, punya kaal 2027 delhi, pongal 2027 date, lohri 2027 date, uttarayan 2027, bank holiday makar sankranti 2027",
"faq": [("Is Makar Sankranti on 14 or 15 January 2027?", "Makar Sankranti is observed on Friday, 15 January 2027 in most panchangs, because the Sun enters Makara at about 9:10 to 9:14 PM IST on Thursday, 14 January, after sunset. When the Sankranti moment falls after sunset, the snan, daan and punya kaal are kept the next morning, so the main festival day is 15 January even though some holiday lists still show 14 January."),
("What is the punya kaal for Makar Sankranti 2027 in Delhi?", "For New Delhi on Friday, 15 January 2027, panchang listings give punya kaal from about 7:15 AM to 5:46 PM and maha punya kaal from about 7:15 AM to 9:00 AM. Timings shift slightly with your city sunrise and sunset, so check a local panchang for exact minutes before planning a holy dip or charity."),
("When is Lohri 2027, 13 or 14 January?", "By the panchang, Lohri 2027 is the evening of Thursday, 14 January 2027, the night before Makar Sankranti is observed. The Punjab government holiday list and the Nanakshahi calendar keep the customary Wednesday, 13 January, so both evenings will genuinely be celebrated by different families and societies."),
("When is Pongal 2027?", "Thai Pongal, the main Pongal day, is on Friday, 15 January 2027, with Bhogi on Thursday, 14 January, Mattu Pongal on Saturday, 16 January and Kaanum Pongal on Sunday, 17 January. That makes Pongal 2027 a natural four-day stretch from Thursday evening to Sunday for families in Tamil Nadu."),
("When is Uttarayan 2027 in Gujarat?", "Uttarayan kite flying in Gujarat is centred on Thursday, 14 January 2027, with Vasi Uttarayan, the second day, commonly kept on Friday, 15 January. Rooftops in Ahmedabad, Surat and Vadodara fill from morning, and many families fly on both days, so kite lovers effectively get a two-day festival in 2027."),
("Is Makar Sankranti a bank holiday in 2027?", "Yes, but the date depends on the state. On the RBI January 2027 list, banks close on Thursday, 14 January in Gujarat, Odisha, Arunachal Pradesh and Uttar Pradesh, and on Friday, 15 January in Karnataka, Tamil Nadu, Sikkim, Assam, Telangana and Andhra Pradesh for Sankranti, Pongal and Magh Bihu. Delhi and Mumbai have no Sankranti bank holiday listed on either day."),
("Why does Makar Sankranti fall on 14 or 15 January every year?", "Makar Sankranti follows the Sun, not the Moon: it marks the Sun entering Makara rashi, sidereal Capricorn, and the start of Uttarayana, the Sun northward journey. That entry happens around mid-January every year, and whether it falls in daytime or after sunset decides if the festival is kept on 14 or 15 January."),
("What should we eat and donate on Makar Sankranti?", "Til and gud are the heart of the day: til-gud laddoos, chikki, gajak and revri, plus khichdi in Uttar Pradesh and Bihar, pongal in Tamil Nadu, undhiyu in Gujarat and pitha in Assam. Donating til, jaggery, rice, dal, warm clothes and blankets is traditional, because these are warming foods and essentials in the coldest weeks of winter."),
("How can we celebrate Makar Sankranti at home in a flat?", "Wake early for a bath, offer water to the rising Sun from a balcony or terrace, light a diya, share til-gud sweets, cook khichdi or pongal, and fly kites from the terrace with plain cotton thread if your society allows it. Add rangoli or kolam at the door, donate warm clothes, and keep kite string away from birds, wires and roads.")],
"shop": "For the Sankranti morning thali at home, our Brass Ritual Diya is ₹1,300 (MRP ₹1,599) and the Floral Trio of scented candles is ₹1,600 (MRP ₹1,997), with free delivery on orders of ₹999 and above and cash on delivery available.",
"body": """
<p>If one calendar on your phone says Makar Sankranti 2027 is on Thursday, 14 January and another says Friday, 15 January, both are looking at the same sky — they are just answering different questions. The short answer: <strong>Makar Sankranti 2027 is observed on Friday, 15 January 2027</strong> in most panchangs, because the Sun enters Makara late on the night of 14 January, after sunset, so the holy dip, charity and punya kaal move to the next morning. The 14 January date you see in some lists is the day of the Sun entry itself, and it is also when Gujarat flies kites for Uttarayan, Punjab lights the Lohri fire in the evening, and Tamil Nadu keeps Bhogi. This guide untangles the two dates once and for all, with punya kaal timings, the state-wise bank holiday list, and how the same turning of the Sun is celebrated as Pongal, Lohri, Uttarayan, Magh Bihu and Khichdi across India.</p>
<p>Picture the week: Thursday evening, bonfires glow in Punjab and Haryana for Lohri while Gujarat rooftops are already thick with kites; Friday morning, families in Tamil Nadu watch a new pot of rice and milk boil over for Thai Pongal, Assam lights the meji for Magh Bihu, and homes from Maharashtra to Karnataka exchange til-gud sweets with the words speak sweetly. Because 15 January 2027 is a Friday, the festival also opens a long weekend through Sunday, 17 January in several states — which is exactly why getting the date right matters for leave, travel and family plans.</p>
<h2>Makar Sankranti 2027 date at a glance</h2>
<table><tr><th>Question</th><th>Answer for 2027</th></tr>
<tr><td>Makar Sankranti observed</td><td><strong>Friday, 15 January 2027</strong></td></tr>
<tr><td>Sun enters Makara (Sankranti moment)</td><td>About 9:10–9:14 PM IST, Thursday, 14 January 2027</td></tr>
<tr><td>Punya kaal (New Delhi, 15 January)</td><td>About 7:15 AM – 5:46 PM</td></tr>
<tr><td>Maha punya kaal (New Delhi)</td><td>About 7:15 AM – 9:00 AM</td></tr>
<tr><td>Lohri (panchang)</td><td>Evening of Thursday, 14 January 2027</td></tr>
<tr><td>Thai Pongal / Magh Bihu</td><td>Friday, 15 January 2027</td></tr>
<tr><td>Uttarayan kite day (Gujarat)</td><td>Thursday, 14 January, Vasi Uttarayan 15 January</td></tr></table>
<h2>Why 14 January and 15 January both appear</h2>
<p>Makar Sankranti is unusual among Indian festivals because it follows the Sun, not the Moon. It marks the moment the Sun enters Makara rashi, sidereal Capricorn, and begins Uttarayana, its northward journey, after which days slowly grow longer. Because it is solar, it stays fixed around mid-January instead of wandering through the year like lunar festivals. The catch is the time of day. When the Sun enters Makara during daytime, the festival is kept that same day. When the entry happens after sunset, panchang practice keeps the observance — snan (holy bath), daan (charity) and punya kaal — on the next morning, in daylight.</p>
<p>In 2027 the Sun is late: panchang calculations place the Sankranti moment at about 9:10 to 9:14 PM IST on Thursday, 14 January, well after a roughly 5:45 PM Delhi sunset. So the main festival day is Friday, 15 January. Calendars and holiday lists that print 14 January are not careless; many of them record the civil date of the Sun entry, follow older fixed-date convention, or reflect a state government list prepared in advance. The central government restricted holiday list, for example, has been reported as marking Makar Sankranti on 14 January and Pongal on 15 January. The practical rule for your home: follow your family tradition and your state holiday list for leave, and keep the morning rituals — bath, Surya arghya, til-gud and daan — on Friday, 15 January.</p>
<figure><img src="/assets/img/sankranti-thali-1200.jpg" alt="Makar Sankranti thali with til-gud laddoos, chikki, sugarcane and a lit brass diya while a woman offers water to the rising sun" width="1200" height="675" loading="lazy"><figcaption>Til-gud laddoos, chikki, sugarcane and a diya on the thali, with arghya to the rising Sun — the Sankranti morning in one frame.</figcaption></figure>
<h2>Punya kaal, snan and daan on 15 January</h2>
<p>Punya kaal is the auspicious window for the bath, prayers and charity of Sankranti. For New Delhi on Friday, 15 January 2027, panchang listings give punya kaal from about 7:15 AM, around sunrise, to about 5:46 PM, around sunset, with maha punya kaal, the most valued early window, from about 7:15 AM to 9:00 AM. Your city timings will differ by minutes with local sunrise and sunset, and some panchangs shorten the window, so treat these as a guide and confirm locally if the exact muhurat matters to your family.</p>
<ul>
<li><strong>Snan:</strong> a morning bath, ideally in a river such as the Ganga at Prayagraj or Haridwar for those who travel; at home, a bath with a few drops of Ganga jal mixed in is the common practice.</li>
<li><strong>Surya arghya:</strong> offer water to the rising Sun from a terrace, balcony or riverbank, facing east, as thanks for light and warmth returning.</li>
<li><strong>Til and gud:</strong> eat and share sesame-jaggery sweets first; in Maharashtra they come with the greeting til-gul ghya, god god bola — take this sweet and speak sweetly.</li>
<li><strong>Daan:</strong> donate til, jaggery, rice, urad dal, khichdi ingredients, warm clothes, blankets and ghee, traditionally to priests and to people who need warmth in winter.</li>
<li><strong>Khichdi:</strong> in Uttar Pradesh and Bihar the day itself is called Khichdi; a ghee-rich khichdi lunch after the morning rituals is the centrepiece.</li>
</ul>
<h2>One festival, many names across India</h2>
<table><tr><th>Region</th><th>Name</th><th>2027 date</th><th>Highlight</th></tr>
<tr><td>Punjab, Haryana, Delhi</td><td>Lohri, then Maghi</td><td>14 January evening, 15 January</td><td>Bonfire, til, rewri, dhol</td></tr>
<tr><td>Gujarat, Rajasthan</td><td>Uttarayan</td><td>14 January, Vasi Uttarayan 15 January</td><td>All-day kite flying, undhiyu, chikki</td></tr>
<tr><td>Tamil Nadu</td><td>Pongal</td><td>Bhogi 14, Thai Pongal 15, Mattu 16, Kaanum 17 January</td><td>Rice-milk pot boiling over, kolam</td></tr>
<tr><td>Assam</td><td>Magh / Bhogali Bihu</td><td>Uruka night 14, Bihu 15 January</td><td>Meji bonfire, pitha, community feast</td></tr>
<tr><td>Uttar Pradesh, Bihar</td><td>Khichdi, Sakraat</td><td>15 January</td><td>Holy dips, khichdi, dahi-chura, tilkut</td></tr>
<tr><td>Maharashtra, Goa</td><td>Makar Sankranti</td><td>15 January</td><td>Til-gul exchange, haldi-kumkum</td></tr>
<tr><td>Karnataka</td><td>Sankranti</td><td>15 January</td><td>Ellu-bella sharing, decorated cattle</td></tr>
<tr><td>West Bengal</td><td>Poush Sankranti</td><td>15 January</td><td>Pithe-puli sweets, Gangasagar dip</td></tr>
<tr><td>Andhra Pradesh, Telangana</td><td>Sankranti / Pedda Panduga</td><td>14–17 January stretch</td><td>Rangoli, kites, harvest feast</td></tr></table>
<p>Read the table and the pattern is clear: the bonfire and clearing-out happen on the eve, Thursday, 14 January, and the harvest thanksgiving lands on Friday, 15 January, with cattle and family days following over the weekend in the south. If your family is split across states, this is the year to call ahead — a Lohri invitation for Thursday evening and a Pongal lunch on Friday can both be correct in the same family. For the Lohri side of the story, our detailed guide on the <a href="/posts/lohri-2027-date-13-or-14-january.html">Lohri 2027 date, 13 or 14 January</a> explains why Punjab lists differ from the panchang.</p>
<h2>Bank and office holidays: which date is off where?</h2>
<p>Because the festival straddles two dates, holidays do too. On the Reserve Bank of India January 2027 holiday list, as reported in the first days of January, banks close on <strong>Thursday, 14 January</strong> in Gujarat, Odisha, Arunachal Pradesh and Uttar Pradesh for Makar Sankranti, and on <strong>Friday, 15 January</strong> in Karnataka, Tamil Nadu, Sikkim, Assam, Telangana and Andhra Pradesh for Magara Sankranti, Uttarayana Punya Kala, Pongal and Magh Bihu. Tamil Nadu banks also close on Saturday, 16 January for Thiruvalluvar Day, stretching the Pongal break. Delhi, Mumbai, Jaipur, Patna and Kolkata have no Sankranti bank holiday listed on either day, and private offices decide for themselves, so check your HR calendar before booking travel around the long weekend. Republic Day, Tuesday, 26 January 2027, is the nationwide bank holiday later in the month.</p>
<h2>Kites, til-gud and a simple celebration at home</h2>
<p>You do not need a village rooftop or a riverbank to mark the day well. A flat-friendly Sankranti looks like this: wake before sunrise, bathe, offer arghya to the Sun from the balcony, light a brass diya, draw a small rangoli or kolam at the door, and set out a thali of til-gud laddoos, chikki, sugarcane pieces and oranges. Cook khichdi or sweet pongal for lunch, exchange til-gul with neighbours, and pack a bag of warm clothes or blankets to donate. In the afternoon, if your society permits terrace access, fly kites with plain cotton thread, the way it was done before glass-coated and synthetic manja. Our guide to <a href="/posts/new-year-decoration-ideas-at-home-india.html">warm candlelit home decoration</a> adapts easily to a Sankranti evening: one colour story, brass bowls, marigolds and layered warm light.</p>
<p>Kite safety deserves one honest paragraph. Glass-coated and synthetic Chinese manja injures birds, children and two-wheeler riders every January, and several states restrict it; plain cotton thread keeps the fun without the harm. Never fly near power lines, roads or railway tracks, keep small children supervised on terraces, and bring down loose string instead of leaving it tangled in trees. Free and low-cost is the spirit of this festival anyway: the Sun, a thali of til-gud, a shared khichdi and an hour on the terrace cost almost nothing and are exactly what the day was always about. January also brings money questions for many homes; if gold gifting is on your mind this Sankranti, read our honest take on <a href="/posts/is-it-right-time-to-purchase-gold.html">whether it is the right time to purchase gold</a> before you buy, and if the new year rules are still confusing, our explainer on <a href="/posts/new-rules-from-1-january-2027-india.html">new rules from 1 January 2027 in India</a> covers UPI alerts, SIM binding and bank holidays.</p>
<blockquote>Sankranti is the Sun turning back towards us — til-gud in the mouth, sweet words on the tongue, and warmth shared before it is kept.</blockquote>
<h2>Frequently asked questions</h2>
<h3>Is Makar Sankranti on 14 or 15 January 2027?</h3>
<p>Makar Sankranti is observed on Friday, 15 January 2027 in most panchangs, because the Sun enters Makara at about 9:10 to 9:14 PM IST on Thursday, 14 January, after sunset. When the Sankranti moment falls after sunset, the snan, daan and punya kaal are kept the next morning, so the main festival day is 15 January even though some holiday lists still show 14 January.</p>
<h3>What is the punya kaal for Makar Sankranti 2027 in Delhi?</h3>
<p>For New Delhi on Friday, 15 January 2027, panchang listings give punya kaal from about 7:15 AM to 5:46 PM and maha punya kaal from about 7:15 AM to 9:00 AM. Timings shift slightly with your city sunrise and sunset, so check a local panchang for exact minutes before planning a holy dip or charity.</p>
<h3>When is Lohri 2027, 13 or 14 January?</h3>
<p>By the panchang, Lohri 2027 is the evening of Thursday, 14 January 2027, the night before Makar Sankranti is observed. The Punjab government holiday list and the Nanakshahi calendar keep the customary Wednesday, 13 January, so both evenings will genuinely be celebrated by different families and societies.</p>
<h3>When is Pongal 2027?</h3>
<p>Thai Pongal, the main Pongal day, is on Friday, 15 January 2027, with Bhogi on Thursday, 14 January, Mattu Pongal on Saturday, 16 January and Kaanum Pongal on Sunday, 17 January. That makes Pongal 2027 a natural four-day stretch from Thursday evening to Sunday for families in Tamil Nadu.</p>
<h3>When is Uttarayan 2027 in Gujarat?</h3>
<p>Uttarayan kite flying in Gujarat is centred on Thursday, 14 January 2027, with Vasi Uttarayan, the second day, commonly kept on Friday, 15 January. Rooftops in Ahmedabad, Surat and Vadodara fill from morning, and many families fly on both days, so kite lovers effectively get a two-day festival in 2027.</p>
<h3>Is Makar Sankranti a bank holiday in 2027?</h3>
<p>Yes, but the date depends on the state. On the RBI January 2027 list, banks close on Thursday, 14 January in Gujarat, Odisha, Arunachal Pradesh and Uttar Pradesh, and on Friday, 15 January in Karnataka, Tamil Nadu, Sikkim, Assam, Telangana and Andhra Pradesh for Sankranti, Pongal and Magh Bihu. Delhi and Mumbai have no Sankranti bank holiday listed on either day.</p>
<h3>Why does Makar Sankranti fall on 14 or 15 January every year?</h3>
<p>Makar Sankranti follows the Sun, not the Moon: it marks the Sun entering Makara rashi, sidereal Capricorn, and the start of Uttarayana, the Sun northward journey. That entry happens around mid-January every year, and whether it falls in daytime or after sunset decides if the festival is kept on 14 or 15 January.</p>
<h3>What should we eat and donate on Makar Sankranti?</h3>
<p>Til and gud are the heart of the day: til-gud laddoos, chikki, gajak and revri, plus khichdi in Uttar Pradesh and Bihar, pongal in Tamil Nadu, undhiyu in Gujarat and pitha in Assam. Donating til, jaggery, rice, dal, warm clothes and blankets is traditional, because these are warming foods and essentials in the coldest weeks of winter.</p>
<h3>How can we celebrate Makar Sankranti at home in a flat?</h3>
<p>Wake early for a bath, offer water to the rising Sun from a balcony or terrace, light a diya, share til-gud sweets, cook khichdi or pongal, and fly kites from the terrace with plain cotton thread if your society allows it. Add rangoli or kolam at the door, donate warm clothes, and keep kite string away from birds, wires and roads.</p>
<p>Questions about this guide, or a Sankranti, Pongal or Lohri story from your home? Write to us through our <a href="/contact.html">contact page</a>, and read more about who we are on our <a href="/about.html">about page</a>. Happy Makar Sankranti from all of us at Vianjali — til-gul ghya, god god bola.</p>
<p><small>Sources checked 2 January 2027: panchang listings for Makar Sankranti 2027 (Sankranti moment and New Delhi punya kaal as listed by Drik Panchang-based calendars); Reserve Bank of India January 2027 bank holiday list as reported by Economic Times, Business Standard and Jagran Josh; News18 January 2027 festival list. Sankranti moment, sunrise and sunset vary slightly by city and calculation; confirm with your local panchang and state holiday list.</small></p>
"""},
{"slug": "new-rules-from-1-january-2027-india", "img": "new-rules-2027", "cat": "Money guide",
"title": "New Rules From 1 January 2027 in India: 9 Changes to UPI, SIM, Banking, LPG and Tax",
"desc": "New rules from 1 January 2027 in India explained: bank SMS alerts above ₹500, ₹25,000 fraud relief, WhatsApp SIM binding, LPG, revised ITR fee and January bank holidays.",
"date": "2027-01-01", "datestr": "1 January 2027",
"alt": "Indian family at home on New Year morning checking smartphone payment alerts with January calendar and SIM card, new rules from 1 January 2027 in India",
"caption": "New Year, new rules: what actually changes for your phone, bank account and kitchen from 1 January 2027 — and what is only a rumour.",
"keywords": "new rules from 1 january 2027 india, rule change 1 january 2027, upi sms alert 500 rule, whatsapp sim binding, bank holidays january 2027, lpg price january 2027",
"faq": [("What are the new rules from 1 January 2027 in India?", "The main confirmed changes are RBI customer-protection rules — SMS alerts mandatory only above ₹500, one-time small-value digital fraud relief up to ₹25,000 for eligible losses, curbs on mis-selling and recovery-agent hours of 8 am to 7 pm — plus SIM binding for new WhatsApp, Telegram and Signal accounts, and a ₹1,000 to ₹5,000 fee for revised AY 2026-27 income-tax returns filed from 1 January to 31 March 2027."),
("Will bank SMS alerts stop for UPI payments of ₹500 or less?", "Banks may choose not to send SMS for electronic transactions of ₹500 or less from 1 January 2027, while SMS stays mandatory above ₹500. Email alerts remain mandatory if your email is registered, and UPI payments themselves are not restricted by this change."),
("Will WhatsApp stop working without the SIM in my phone?", "SIM binding applies to new messaging accounts from 1 January 2027, where the registered SIM must be present in the device. Existing accounts face phased checks, not a sudden 1 January cut-off, so keep your registered SIM active and in the phone you use."),
("How much compensation can digital fraud victims get?", "Eligible customers may receive 85% of the net loss or ₹25,000, whichever is lower, for qualifying unauthorised electronic transactions where the gross loss does not exceed ₹50,000, when reported within five calendar days. It is one-time relief under the RBI framework, not a guarantee for every fraud case."),
("Are banks open on 1 January 2027?", "Banks are open in most cities including Delhi, Mumbai and Bengaluru on Friday, 1 January 2027. Branches close in eight RBI regions — Aizawl, Chennai, Gangtok, Imphal, Itanagar, Kohima, Kolkata and Shillong. UPI, IMPS, NEFT and RTGS work as usual."),
("Has the LPG cylinder price changed on 1 January 2027?", "No domestic LPG price change had been announced as of 1 January 2027 in the reports checked; a 14.2 kg domestic cylinder in Delhi was ₹942 on 31 December 2026. LPG prices are reviewed monthly, so check your distributor bill before assuming a hike."),
("What is the fee for a revised ITR from 1 January 2027?", "Revised AY 2026-27 returns filed between 1 January and 31 March 2027 attract a fee of ₹1,000 or ₹5,000 depending on income, after the 31 December 2026 belated-return cut-off. Check the income-tax portal or your tax adviser for your exact case.")],
"shop": "Starting the year calmer at home? Our Floral Trio of scented candles is ₹1,600 (MRP ₹1,997) and the Brass Ritual Diya is ₹1,300 (MRP ₹1,599), free delivery on orders of ₹999 and above, cash on delivery available.",
"body": """
<p>Happy New Year — and yes, your phone may behave a little differently from today. The new rules from 1 January 2027 in India touch the three things almost every household uses daily: UPI and bank alerts, WhatsApp on your SIM, and the LPG cylinder in the kitchen. Some changes are real and helpful, like fraud relief of up to ₹25,000 for eligible small losses. Some are smaller than the forwards claim: your WhatsApp is not being switched off this morning, and UPI payments of ₹500 or less are not being banned. This guide separates confirmed rules from routine monthly resets and rumours, so you know exactly what to check today.</p>
<p>We checked the rule-change reports ranking this morning against each other on 1 January 2027. Where reports disagreed, we have said so rather than picking the scarier version. Prices and bank-holiday lists below are as reported on 31 December 2026 and 1 January 2027; your bank, distributor and tax portal remain the final word for your account.</p>
<h2>9 changes at a glance: confirmed, routine or rumour</h2>
<table>
<tr><th>Area</th><th>What changes</th><th>Status</th></tr>
<tr><td>Bank SMS alerts</td><td>SMS mandatory above ₹500; optional at ₹500 or less</td><td>Confirmed RBI rule</td></tr>
<tr><td>Digital fraud relief</td><td>85% of eligible loss, up to ₹25,000, one-time</td><td>Confirmed RBI rule</td></tr>
<tr><td>Mis-selling</td><td>Curbs on forced bundling and pre-ticked boxes</td><td>Confirmed RBI rule</td></tr>
<tr><td>Recovery agents</td><td>No borrower contact before 8 am or after 7 pm</td><td>Confirmed RBI rule</td></tr>
<tr><td>WhatsApp / Telegram SIM</td><td>SIM binding for new accounts; phased checks for existing</td><td>Confirmed DoT rule</td></tr>
<tr><td>Revised ITR fee</td><td>₹1,000–₹5,000 for AY 2026-27 revisions to 31 March</td><td>Confirmed</td></tr>
<tr><td>LPG price</td><td>Monthly review; no domestic hike announced by 1 Jan</td><td>Routine reset</td></tr>
<tr><td>Bank holidays</td><td>1 Jan closed in 8 regions only; 26 Jan nationwide</td><td>RBI calendar</td></tr>
<tr><td>UPI apps stopping</td><td>PhonePe / Google Pay keep working for existing users</td><td>Rumour — do not panic</td></tr>
</table>
<figure><img src="/assets/img/bank-alerts-2027-1200.jpg" alt="Woman in Indian kitchen checking bank alert notifications on smartphone with debit card and LPG cylinder behind" width="1200" height="675" loading="lazy"><figcaption>Bank alerts, cards and the kitchen cylinder — the three places January's rules show up first.</figcaption></figure>
<h2>1. Bank SMS alerts: mandatory above ₹500, optional below</h2>
<p>This is the change most people will notice first. From 1 January 2027, banks must send instant SMS alerts for electronic transactions exceeding ₹500. For transactions of ₹500 or less, banks may choose whether to continue SMS alerts. Reports this morning named different rollout dates by bank — HDFC Bank, ICICI Bank and Axis Bank were reported as implementing on 1, 7 and 15 January respectively — so your small-payment SMS may stop today or later this month depending on your bank.</p>
<ul>
<li><strong>What to do:</strong> make sure your email is registered with your bank, because email alerts remain mandatory for electronic transactions when an email is on record.</li>
<li><strong>Turn on app push notifications</strong> for your banking and UPI apps, so small payments still leave a trail.</li>
<li><strong>Do not worry:</strong> this is about notifications, not permission. UPI payments of ₹500 or less continue normally.</li>
</ul>
<h2>2. Digital fraud relief up to ₹25,000</h2>
<p>Under the RBI customer-protection framework, eligible victims of unauthorised electronic transactions may receive compensation of 85% of the net loss or ₹25,000, whichever is lower, where the gross loss in the qualifying case does not exceed ₹50,000. Reports say the loss must be reported within five calendar days, and the relief is one-time. That makes speed everything: if money leaves your account without your authorisation, call your bank immediately, block the card or UPI, and report on the national cybercrime helpline 1930 as soon as you can. Keep screenshots, transaction IDs and the time you noticed the debit — paperwork is what turns a panic into a claim.</p>
<h2>3. Mis-selling curbs and recovery-agent hours</h2>
<p>Two quieter RBI protections matter for families. New responsible-business rules aim to curb mis-selling of financial products by banks — forced bundling and pre-ticked consent boxes are exactly the kind of practice being targeted. If you are offered a loan, card or insurance policy this year, you should be able to say no to the add-ons and still get the main product, and you should receive clear terms before you sign. Separately, banks and recovery agents are not allowed to contact borrowers before 8 am or after 7 pm. A late-night recovery call is no longer just rude; note the time and number and complain to the bank first, then through the RBI complaint route if it continues.</p>
<h2>4. WhatsApp and Telegram: SIM binding, without the panic</h2>
<p>The SIM rule is why “SIM” trended in India this morning. SIM-binding requirements mean the SIM card linked to your registered mobile number must be present in the device for messaging platforms such as WhatsApp and Telegram, as an anti-fraud measure. The important detail the forwards miss: this applies to new accounts from 1 January 2027, while existing accounts face automated, phased verification — not a sudden cut-off today. Practical steps are simple. Keep the SIM of your WhatsApp number active and in the phone you actually use, avoid long-inactive numbers for important accounts, and be suspicious of any message asking you to “verify your SIM” through a link — that is exactly the phishing pattern fraudsters copy during rule changes.</p>
<h2>5. Revised income-tax returns now carry a fee</h2>
<p>31 December 2026 closed belated AY 2026-27 return filing and fee-free revisions. From 1 January to 31 March 2027, revised returns for AY 2026-27 attract a fee of ₹1,000 or ₹5,000 depending on income. If you spotted a mistake in your return — a missing interest income, a wrong bank account, an AIS mismatch — do not ignore it because of the fee, but do check the exact amount on the income-tax portal or with your tax adviser before filing. A correct return with a small fee is cheaper than a notice later.</p>
<h2>6. LPG: monthly review, no announced domestic hike today</h2>
<p>Oil marketing companies review LPG prices on the first of the month, which is why cylinder prices trend every New Year. As of 31 December 2026, a 14.2 kg domestic LPG cylinder in Delhi cost ₹942 and a 19 kg commercial cylinder ₹2,840, and no price change had been announced as of 1 January in the reports checked. A monthly review does not automatically mean a hike. Before paying a refill bill this week, compare it with your last bill and your distributor's printed price. Also complete biometric Aadhaar authentication for subsidised refills if your distributor has sent you a pending-verification notice.</p>
<h2>7. Card charges to watch in January</h2>
<p>Two card changes were reported alongside the rule changes. SBI is revising annual maintenance charges for certain RuPay debit cards from 2 January — reported at ₹800 including GST for RuPay Platinum and ₹1,200 including GST for RuPay Select. Canara Bank was reported to have reduced its credit-card cash-withdrawal limit from 50% of the credit limit or ₹50,000 to 20% or ₹20,000. Card terms vary by variant, so read your bank's January statement and SMS or email notices before assuming either figure applies to you. This is also a good week to cancel a paid card you never use — annual fees are the quietest leak in a household budget.</p>
<h2>8. January 2027 bank holidays and calendar</h2>
<p>January 2027 starts on a Friday and ends on a Sunday, with five Sundays — 3, 10, 17, 24 and 31 January. Banks close on the second and fourth Saturdays, 9 and 23 January, and nationwide on Republic Day, Tuesday 26 January. Today, 1 January, branches close only in eight RBI regions: Aizawl, Chennai, Gangtok, Imphal, Itanagar, Kohima, Kolkata and Shillong. Banks in Delhi, Mumbai, Bengaluru, Hyderabad and Ahmedabad are scheduled open today and tomorrow, Saturday 2 January, which is a first Saturday. Regional closures follow mid-month: Makar Sankranti on 14 January in Ahmedabad, Bhubaneswar, Itanagar, Kanpur and Lucknow; Pongal and related festivals on 15 January in Bengaluru, Chennai, Gangtok, Guwahati, Hyderabad and Vijayawada. Digital banking — UPI, IMPS, NEFT and RTGS — works through all of it.</p>
<table>
<tr><th>Date</th><th>Day</th><th>Banks closed</th></tr>
<tr><td>1 January</td><td>Friday</td><td>Aizawl, Chennai, Gangtok, Imphal, Itanagar, Kohima, Kolkata, Shillong</td></tr>
<tr><td>2 January</td><td>Saturday</td><td>Aizawl, Kochi, Thiruvananthapuram</td></tr>
<tr><td>9 January</td><td>Saturday</td><td>All — second Saturday</td></tr>
<tr><td>14 January</td><td>Thursday</td><td>Ahmedabad, Bhubaneswar, Itanagar, Kanpur, Lucknow</td></tr>
<tr><td>15 January</td><td>Friday</td><td>Bengaluru, Chennai, Gangtok, Guwahati, Hyderabad, Vijayawada</td></tr>
<tr><td>23 January</td><td>Saturday</td><td>All — fourth Saturday</td></tr>
<tr><td>26 January</td><td>Tuesday</td><td>All — Republic Day</td></tr>
</table>
<h2>9. What is not changing — ignore these forwards</h2>
<p>Every January brings the same viral claims, and 2027 is no different. Existing PhonePe and Google Pay users keep paying normally; the NPCI UPI market-share cap discussion targets new-user onboarding, not your account. There is no confirmed 1 January launch of EPFO UPI or ATM withdrawals in the reports checked, so treat any “activate EPFO UPI now” link as fraud until EPFO itself announces it. And no rule requires you to re-verify your bank account through a link sent by SMS or WhatsApp. Banks ask you to visit a branch or use their official app — never a forwarded link.</p>
<h2>Your 10-minute checklist for today</h2>
<ul>
<li>Register or confirm your email with your bank for mandatory email alerts.</li>
<li>Turn on push notifications in banking and UPI apps for small payments.</li>
<li>Save your bank's fraud helpline and 1930 in your phone contacts.</li>
<li>Keep your WhatsApp SIM active and in your main phone.</li>
<li>Check whether your AY 2026-27 return needs a revision before 31 March.</li>
<li>Compare your next LPG refill bill with the last one before paying.</li>
<li>Read January card-fee notices; cancel paid cards you do not use.</li>
</ul>
<p>None of this needs a queue or a form today. Ten quiet minutes with your phone this morning covers almost everything January changed. Then put the phone down and enjoy the first day of the year — planning a January gathering? Our guide to the <a href="/posts/lohri-2027-date-13-or-14-january.html">Lohri 2027 date, 13 or 14 January</a>, explains why both dates appear, and if gold is on your New Year list, read <a href="/posts/is-it-right-time-to-purchase-gold.html">is it the right time to purchase gold</a> before you buy. For a calmer home tonight, see our <a href="/posts/new-year-decoration-ideas-at-home-india.html">New Year decoration ideas at home</a>.</p>
<p><small>Disclaimer: This article is general information about rules reported as effective 1 January 2027, not financial or tax advice. Bank, card, LPG and tax details vary by institution and individual case; confirm with your bank, distributor, the income-tax portal or a qualified adviser before acting. Sources checked 1 January 2027: rule-change reports ranking for “new rules from 1 January 2027” and January 2027 bank-holiday listings based on the RBI calendar.</small></p>
<h2>Frequently asked questions</h2>
<h3>What are the new rules from 1 January 2027 in India?</h3>
<p>The main confirmed changes are RBI customer-protection rules — SMS alerts mandatory only above ₹500, one-time small-value digital fraud relief up to ₹25,000 for eligible losses, curbs on mis-selling and recovery-agent hours of 8 am to 7 pm — plus SIM binding for new WhatsApp, Telegram and Signal accounts, and a ₹1,000 to ₹5,000 fee for revised AY 2026-27 income-tax returns filed from 1 January to 31 March 2027.</p>
<h3>Will bank SMS alerts stop for UPI payments of ₹500 or less?</h3>
<p>Banks may choose not to send SMS for electronic transactions of ₹500 or less from 1 January 2027, while SMS stays mandatory above ₹500. Email alerts remain mandatory if your email is registered, and UPI payments themselves are not restricted by this change.</p>
<h3>Will WhatsApp stop working without the SIM in my phone?</h3>
<p>SIM binding applies to new messaging accounts from 1 January 2027, where the registered SIM must be present in the device. Existing accounts face phased checks, not a sudden 1 January cut-off, so keep your registered SIM active and in the phone you use.</p>
<h3>How much compensation can digital fraud victims get?</h3>
<p>Eligible customers may receive 85% of the net loss or ₹25,000, whichever is lower, for qualifying unauthorised electronic transactions where the gross loss does not exceed ₹50,000, when reported within five calendar days. It is one-time relief under the RBI framework, not a guarantee for every fraud case.</p>
<h3>Are banks open on 1 January 2027?</h3>
<p>Banks are open in most cities including Delhi, Mumbai and Bengaluru on Friday, 1 January 2027. Branches close in eight RBI regions — Aizawl, Chennai, Gangtok, Imphal, Itanagar, Kohima, Kolkata and Shillong. UPI, IMPS, NEFT and RTGS work as usual.</p>
<h3>Has the LPG cylinder price changed on 1 January 2027?</h3>
<p>No domestic LPG price change had been announced as of 1 January 2027 in the reports checked; a 14.2 kg domestic cylinder in Delhi was ₹942 on 31 December 2026. LPG prices are reviewed monthly, so check your distributor bill before assuming a hike.</p>
<h3>What is the fee for a revised ITR from 1 January 2027?</h3>
<p>Revised AY 2026-27 returns filed between 1 January and 31 March 2027 attract a fee of ₹1,000 or ₹5,000 depending on income, after the 31 December 2026 belated-return cut-off. Check the income-tax portal or your tax adviser for your exact case.</p>
"""}

,{"slug": "new-year-decoration-ideas-at-home-india", "img": "trio", "cat": "Home styling",
"title": "New Year Decoration Ideas at Home in India: 11 Calm, Last-Minute Ways to Welcome 2027",
"desc": "New year decoration ideas at home in India that actually work tonight: warm candlelight, a brass diya midnight ritual, a dressed table and a photo corner — no decorator needed.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "Vianjali floral scented candles in rose, jasmine and lavender styled for New Year decoration at home in India",
"caption": "Floral candlelight, brass and warm light — a calm Indian New Year's Eve at home. Vianjali Floral Trio, ₹1,600.",
"keywords": "new year decoration ideas at home, new year eve decoration india, candle decoration ideas, brass diya, home styling",
"faq": [("How can I decorate my home for New Year's Eve at the last minute?", "Pick two colours and one metal, switch off the tubelight, group three candles on a tray, dress one table, and set up one photo corner with fairy lights. Reusing Diwali diyas and lights covers most of the plan in under an hour."),
("Which colours work best for New Year decoration at home?", "Black and gold is classic; gold with deep green feels calm and premium; ivory with brass suits Indian homes with diyas and marigolds."),
("Are scented candles good for a New Year party at home?", "Yes. Light a floral scented candle at the entrance thirty minutes before guests arrive, keep dining fragrance soft, supervise flames, and blow out every candle before bed.")],
"shop": "Vianjali Floral Trio (rose, jasmine and lavender floral candles) — ₹1,600 (MRP ₹1,997), free delivery on orders of ₹999 and above, cash on delivery available. For the midnight ritual, see our Brass Ritual Diya at ₹1,300 (MRP ₹1,599).",
"body": """
<p>New Year's Eve at home does not need a decorator, a balloon arch, or a last-minute shopping panic. If you searched for new year decoration ideas at home today, you probably want the same thing most Indian families want on 31 December: a room that feels special for guests, photographs well at midnight, and can be put together with what is already in the house. That is exactly what this guide does. It uses warm light, one colour story, a dressed table, and a small countdown corner — ideas that work in a one-bedroom flat, a family living room, or a terrace, without turning your home into a party hall you have to clean for two days.</p>
<p>The secret is restraint. Choose two colours and one metal, repeat them in three places, and let candlelight do the heavy lifting. Gold with deep green feels calm and premium. Black with gold feels like a celebration. Ivory with brass feels Indian and timeless, especially if you already own diyas from Diwali. Once the palette is fixed, every decision becomes easier: cushion covers, napkins, candles, flowers and even the cake table start looking planned instead of borrowed.</p>
<h2>1. Start with the room where people will actually gather</h2>
<p>Most homes decorate the wrong places. Guests spend the evening in the living room, around the dining table, and drifting to the balcony — so decorate those three zones and leave the rest. Clear surfaces first. A coffee table with only a tray, a candle cluster and space for cups looks more festive than a table crowded with every decoration you own. Move extra chairs against one wall, keep a clear path to the kitchen, and place one dustbin where guests can actually see it. Comfort is decoration too; people stay longer and relax more in a room that works.</p>
<h2>2. Switch off the tubelight and layer warm light</h2>
<p>The fastest transformation costs nothing. Turn off the bright white tubelight in the main room and use a warm lamp, fairy lights, and candles instead. Warm light softens faces, makes gold and brass glow, and instantly separates an ordinary evening from a celebration. Put fairy lights behind a curtain, around a bookshelf, or inside a clean glass jar. Keep one brighter light available for serving food and for older family members moving around safely. If children or pets are part of the evening, use LED candles in low, reachable spots and keep real flames higher and supervised.</p>
<h2>3. Make one candle cluster, not ten scattered candles</h2>
<p>Candles look expensive when they are grouped. Place three candles of different heights on a tray or brass plate at the centre of the coffee or dining table, with a few rose or marigold petals around the base. Odd numbers — three or five — look natural to the eye. Keep the cluster low on a dining table so guests can see each other across it. A floral scent such as jasmine or rose works beautifully at the entrance, while the dining table is better with a softer fragrance so it does not compete with food. Light scented candles about thirty minutes before guests arrive, not hours earlier.</p>
<blockquote>One well-lit corner will do more for the mood than decorations in every corner.</blockquote>
<h2>4. Bring back the brass diya for the midnight moment</h2>
<p>An Indian New Year does not have to copy a hotel party. A brass diya carries warmth, memory and craft in a way plastic decoration never will. Place one special diya near the entrance or beside the cake table and keep it unlit until just before midnight. When the countdown begins, light it together and make a wish for the home. It is a small ritual, it photographs beautifully, and children remember it. Clean the diya before the evening, use a fresh wick, set it on a heat-safe plate away from curtains and paper, and never leave it unattended.</p>
<h2>5. Dress the dining table like you mean it</h2>
<p>You do not need new crockery. Lay one runner or a folded dupatta or tablecloth down the centre, add the candle cluster, and place small bowls of snacks where hands can reach them. Matching napkins — even simple paper napkins in your chosen colour — make the table look intentional. Keep serving dishes on a side table if space is tight, so the main table stays calm. Put coasters out before the first drink is poured; your future self, cleaning at 1 a.m., will thank you.</p>
<h2>6. Create a countdown corner for photographs</h2>
<p>Every celebration ends with photographs, so plan the corner instead of hoping for one. Choose a plain wall, hang fairy lights or a simple “2027” made from chart paper, and place a small table with two candles at different heights. Leave enough floor space for a group to stand. This one corner gives you the festive backdrop, keeps balloons and streamers out of the whole house, and makes cleanup simple. If you have a tripod or a stack of books for a phone timer, set it up before guests arrive so everyone — including the host — gets into the midnight picture.</p>
<h2>7. Scent the entrance, keep the dining room gentle</h2>
<p>Fragrance is the decoration guests notice first and remember longest. A reed diffuser or a lit floral candle near the entrance tells people the evening is special before they even sit down. In the washroom, a small diffuser or fresh hand towel does quiet, thoughtful work. Avoid mixing many strong scents in one room; one floral note through the home feels premium, while five competing fragrances feel like a shop. If anyone in the family is sensitive to fragrance, keep scents light and ventilate the room before guests arrive.</p>
<h2>8. Use what December already gave you</h2>
<p>Before buying anything, open the Diwali and Christmas boxes. Fairy lights, diyas, tea-light holders, brass bowls, red or gold cushion covers, and leftover candles can cover most of this plan. An urli or wide brass bowl with water, rose petals and floating diyas makes a centrepiece in five minutes. Marigolds from the local market, arranged in small bowls, add colour no imported decoration can match. Last-minute shopping, if you do it, should be a short list: flowers, batteries, ice, and one missing colour — not a whole new theme.</p>
<h2>9. A simple timeline for 31 December</h2>
<ul>
<li><strong>Afternoon:</strong> clear surfaces, set the table, hang lights, prepare the photo corner.</li>
<li><strong>One hour before guests:</strong> chill drinks, set out snacks, place coasters and napkins.</li>
<li><strong>Thirty minutes before:</strong> light entrance and living-room candles, start music low.</li>
<li><strong>During the evening:</strong> keep flames supervised, refill snack bowls, top up water.</li>
<li><strong>Five minutes to midnight:</strong> gather at the countdown corner, light the special diya, ready the phone timer.</li>
<li><strong>After midnight:</strong> blow out every candle and diya before anyone goes to bed.</li>
</ul>
<h2>10. Safety checks that keep the night happy</h2>
<p>Celebration and safety belong together. Keep candles and diyas away from curtains, balloons, paper decorations, and the edge of tables where elbows and sleeves pass. Trim wicks to about five millimetres so flames burn cleanly without smoking. Never leave a lit candle in an empty room, and keep a small bowl of water or a snuffer nearby. On balconies and terraces, watch the wind — a flame that keeps bending is a flame to move indoors. These small checks take two minutes and protect the whole evening.</p>
<h2>11. End the night by setting up a calmer 2027</h2>
<p>The best New Year decoration is the one that still makes sense on 2 January. Candles, a brass diya, a linen throw, a diffuser and good light are not single-night purchases; they become the way your home feels all year. After the guests leave, keep one corner exactly as it was — the tray, the candle, the soft light — and let it be your evening ritual for the first week of the year. A home that feels calm on an ordinary Tuesday is the real resolution.</p>
<p>However you celebrate tonight — a family dinner, a few close friends, or a quiet evening for two — we hope your home feels warm, welcoming and entirely yours. Happy New Year from all of us at Vianjali.</p>
<p>Planning the next winter gathering? Read our guide to the <a href="/posts/lohri-2027-date-13-or-14-january.html">Lohri 2027 date — 13 or 14 January, and why both appear</a> — before you send the invitations.</p>
<h2>Frequently asked questions</h2>
<h3>How can I decorate my home for New Year's Eve at the last minute?</h3>
<p>Pick two colours and one metal, switch off the tubelight, group three candles on a tray, dress one table with a runner and matching napkins, and set up one photo corner with fairy lights. Reusing Diwali diyas and lights covers most of the plan in under an hour.</p>
<h3>Which colours work best for New Year decoration at home?</h3>
<p>Black and gold is the classic celebration palette. Gold with deep green feels calm and premium, while ivory with brass suits Indian homes that already own diyas and marigolds. The key is repeating the same colours in three places.</p>
<h3>Are scented candles good for a New Year party at home?</h3>
<p>Yes — light a floral scented candle at the entrance about thirty minutes before guests arrive, and keep the dining table to softer fragrance so it does not compete with food. Always supervise flames and blow out every candle before bed.</p>
<h3>How do I make a small flat feel festive without clutter?</h3>
<p>Decorate only where people gather: the living room, the dining table and one photo corner. Clear surfaces, layer warm light, and use one candle cluster instead of scattered decorations. Comfort and clear walking space make a small home feel generous.</p>
"""}
,{"slug": "new-year-eve-events-in-delhi", "img": "delhi-nye", "cat": "Delhi guide",
"title": "New Year Eve Events in Delhi 2026: Best Parties Tonight, Ticket Prices and Free Places",
"desc": "New year eve events in Delhi tonight, 31 December 2026: best new year parties in Delhi by area with ticket prices and timings, plus free celebrations at India Gate and Connaught Place.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "DJ night party crowd dancing with confetti at a New Year Eve event in Delhi",
"caption": "Delhi tonight: DJ nights, hotel galas, heritage dinners — and free midnight crowds. Prices below as listed on 31 December 2026; confirm before booking.",
"keywords": "new year eve events in delhi, new year parties in delhi, new year celebration in delhi, delhi new year party tickets, free new year celebrations delhi",
"faq": [("What are the best New Year Eve events in Delhi tonight?", "For a big ticketed night, Sunanda Sharma live at The Leela Ambience Convention Hotel and the gala at Zone Connect by The Park, Saket lead the listings. For atmosphere without a hotel bill, Haveli Dharampura offers a heritage dinner in Old Delhi, and Connaught Place and India Gate draw the biggest free midnight crowds."),
("How much does a New Year party pass cost in Delhi?", "Listed passes tonight range from ₹299 onwards at The Darzi Bar to ₹42,500 for premium packages at The Leela, as listed by WanderOn on 31 December 2026. Most lounge parties sit between ₹499 and ₹2,699. Always check what a pass includes before paying."),
("Are there free New Year celebrations in Delhi?", "Yes. India Gate and Kartavya Path, Connaught Place and Hauz Khas Village are free to walk around on 31 December, and Gurdwara Bangla Sahib is open through the night for a quiet start to the year."),
("Where should couples celebrate New Year's Eve in Delhi?", "Couples who want dinner and music in one place can look at Haveli Dharampura's Old Delhi soiree or Zone Connect's gala dinner in Saket. For a calmer plan, a Connaught Place dinner followed by the free midnight crowd outside works well — book the table early."),
("How do I get home safely after midnight in Delhi?", "Plan the return before you leave: keep a metro card ready, fix a meeting point with your group, and expect cab prices and waiting times to rise after midnight. If you are drinking, do not drive — use a cab, metro or a designated driver.")],
"shop": "Staying in instead? Our Brass Ritual Diya is ₹1,300 (MRP ₹1,599) and the Floral Trio of scented candles is ₹1,600 (MRP ₹1,997), free delivery on orders of ₹999 and above, cash on delivery available.",
"body": """
<p>If you are still deciding where to be at midnight, Delhi has not run out of options. Tonight's new year eve events in Delhi range from Sunanda Sharma performing live at The Leela and a five-course heritage dinner in Old Delhi to a ₹299 DJ night and the free midnight crowds at Connaught Place and India Gate. This guide groups the best new year parties in Delhi by area, with ticket prices and timings as listed on 31 December 2026, so you can pick the celebration closest to home — and still make it back safely.</p>
<p>Across the city, 31 December 2026 brings Bollywood and Punjabi live acts, DJ and tech-house nights, hotel gala dinners, rooftop lounge parties and quiet family options, with celebrations continuing into 1 January. Prices below are taken from WanderOn's Delhi New Year listings checked today; passes sell out and prices change on the day, so confirm availability on the booking platform before you travel.</p>
<h2>Where to go tonight: quick picks by area</h2>
<table>
<tr><th>Area</th><th>Best for</th><th>Venues listed</th></tr>
<tr><td>Central Delhi</td><td>Budget DJ night or heritage dinner</td><td>The Darzi Bar, Haveli Dharampura</td></tr>
<tr><td>South Delhi</td><td>Hotel gala or tech-house party</td><td>Zone Connect by The Park Saket, Dirty Good</td></tr>
<tr><td>West Delhi</td><td>Lounge parties with friends</td><td>Salt and Smoke, Skyheart Lounge and Bar</td></tr>
<tr><td>East Delhi</td><td>Big concert night with dinner</td><td>The Leela Ambience Convention Hotel</td></tr>
<tr><td>North Delhi</td><td>Outdoor farm party</td><td>Rivera Green by Bhagya Farms</td></tr>
<tr><td>Free, all areas</td><td>Midnight crowds and prayer</td><td>India Gate, Connaught Place, Hauz Khas Village, Gurdwara Bangla Sahib</td></tr>
</table>
<figure><img src="/assets/img/nye-fireworks-1200.jpg" alt="Fireworks and sparklers over a New Year Eve party crowd at midnight in Delhi" width="1200" height="675" loading="lazy"><figcaption>Midnight in Delhi — fireworks, sparklers and the countdown crowd.</figcaption></figure>
<h2>Central Delhi New Year events</h2>
<h3>New Year's Eve Countdown at The Darzi Bar</h3>
<p>The most wallet-friendly ticketed option in the listings: a DJ-led dance floor, drinks and food, and a crowd countdown to 2027. A good pick if you want the party without the hotel price tag.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> The Darzi Bar and Kitchen, Delhi</li>
<li><strong>Ticket:</strong> ₹299 onwards</li>
<li><strong>Timings:</strong> 7 pm onwards</li>
</ul>
<h3>The Old Delhi New Year's Eve Soiree at Haveli Dharampura</h3>
<p>For a celebration with soul, this centuries-old Old Delhi haveli hosts a five-course dinner with Kathak, ghazals and a live band for the midnight countdown, with an alcohol pass option for signature cocktails. It suits couples and families who prefer heritage over a club floor.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> Haveli Dharampura, New Delhi</li>
<li><strong>Ticket:</strong> ₹6,500 onwards</li>
<li><strong>Timings:</strong> 7 pm to 11:59 pm</li>
</ul>
<h2>South Delhi New Year parties</h2>
<h3>NYE 27: The Midnight Hour at Zone Connect by The Park, Saket</h3>
<p>A classic hotel gala: live DJ with dhol, a gala dinner, and unlimited starters and drinks in the listed packages. Check which pass category you are buying, as prices vary widely by inclusion.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> Zone Connect by The Park, Saket, New Delhi</li>
<li><strong>Ticket:</strong> ₹4,720 to ₹20,060</li>
<li><strong>Timings:</strong> 7 pm onwards</li>
<li><strong>Age limit:</strong> 21+ years</li>
</ul>
<h3>NOW/NEXT at Dirty Good</h3>
<p>Tech-house fans get their own countdown here, with Paradox and Dirty Good taking the dance floor from the last hours of 2026 into the new year. Come for the music, not the buffet.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> Dirty Good, New Delhi</li>
<li><strong>Ticket:</strong> ₹1,500</li>
<li><strong>Timings:</strong> 8 pm onwards</li>
</ul>
<h2>West Delhi New Year parties</h2>
<h3>New Year Eve Bash at Salt and Smoke</h3>
<p>Music, dancing and gourmet food in a lounge setting — an easy plan for a friends' group that wants dinner and a countdown in one place.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> Salt and Smoke, New Delhi</li>
<li><strong>Ticket:</strong> ₹499 onwards</li>
<li><strong>Timings:</strong> 8 pm to 11:59 pm</li>
</ul>
<h3>The Grand NYE Affair at Skyheart Lounge and Bar, Punjabi Bagh</h3>
<p>Punjabi Bagh's lively lounge option, with food, drinks and dancing for couples and groups who would rather celebrate in West Delhi than cross the city at midnight.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> Skyheart Lounge and Bar, Punjabi Bagh, New Delhi</li>
<li><strong>Ticket:</strong> ₹499 onwards</li>
<li><strong>Timings:</strong> 8 pm to 11:59 pm</li>
</ul>
<h2>East Delhi: the big concert night</h2>
<h3>New Year 2027 with Sunanda Sharma at The Leela</h3>
<p>The headline act of the night: Sunanda Sharma live at The Leela Ambience Convention Hotel, joined by DJ Netin and Varun Ahlawat's band, with a buffet, live food counters and unlimited drinks in the listed packages. This is Delhi's premium ticket tonight, and prices reflect it.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026</li>
<li><strong>Venue:</strong> The Leela Ambience Convention Hotel, Delhi</li>
<li><strong>Ticket:</strong> ₹17,999 to ₹42,500</li>
<li><strong>Timings:</strong> 8 pm onwards</li>
</ul>
<h2>North Delhi: outdoor farm party</h2>
<h3>New Year Bash at Rivera Green by Bhagya Farms</h3>
<p>An open-air party in Alipur with high-energy music and a dance floor running past midnight — a different feel from hotel ballrooms, and a good option for groups in North Delhi.</p>
<ul>
<li><strong>Date:</strong> 31 December 2026 to 1 January 2027</li>
<li><strong>Venue:</strong> Rivera Green by Bhagya Farms, Delhi</li>
<li><strong>Ticket:</strong> ₹2,699 to ₹5,299</li>
<li><strong>Timings:</strong> 8 pm to 12:30 am</li>
<li><strong>Age limit:</strong> 18+ years</li>
</ul>
<h2>New Year party ticket prices in Delhi at a glance</h2>
<p>Listed passes tonight span ₹299 to ₹42,500. Before paying, check who the pass covers — stag, couple or female passes are priced differently at many venues — and whether it includes food and drinks or entry alone. If you see a cover charge, confirm whether it can be spent on food and drinks.</p>
<table>
<tr><th>Area</th><th>Event</th><th>Ticket price</th><th>Book on</th></tr>
<tr><td>Central Delhi</td><td>The Darzi Bar</td><td>₹299 onwards</td><td>BookMyShow</td></tr>
<tr><td>Central Delhi</td><td>Haveli Dharampura</td><td>₹6,500 onwards</td><td>District</td></tr>
<tr><td>South Delhi</td><td>Zone Connect by The Park</td><td>₹4,720 to ₹20,060</td><td>BookMyShow</td></tr>
<tr><td>South Delhi</td><td>Dirty Good</td><td>₹1,500</td><td>BookMyShow</td></tr>
<tr><td>West Delhi</td><td>Salt and Smoke</td><td>₹499 onwards</td><td>District</td></tr>
<tr><td>West Delhi</td><td>Skyheart Lounge and Bar</td><td>₹499 onwards</td><td>District</td></tr>
<tr><td>East Delhi</td><td>The Leela Ambience Convention Hotel</td><td>₹17,999 to ₹42,500</td><td>BookMyShow</td></tr>
<tr><td>North Delhi</td><td>Rivera Green by Bhagya Farms</td><td>₹2,699 to ₹5,299</td><td>District</td></tr>
</table>
<h2>Free places to celebrate New Year in Delhi</h2>
<p>No pass, no problem. India Gate and Kartavya Path stay open through the night, with families and friends gathering on the lawns well past midnight; the nearest metro is Central Secretariat, and parking is limited, so public transport is easier. Connaught Place builds its famous street crowd through the evening — arrive early, and remember Patel Chowk and Barakhamba Road stations are a short walk if Rajiv Chowk is packed. Hauz Khas Village is free to walk, though each cafe sets its own entry rules, and cabs get hard to find after midnight, so plan the ride home first. For a quiet beginning, Gurdwara Bangla Sahib is open day and night with free entry; cover your head and remove your shoes before entering.</p>
<h2>New Year celebration with family in Delhi</h2>
<p>With children or older relatives, tonight's heritage dinner or an early Connaught Place outing beats a late club night. The celebration can continue on 1 January with an easy family plan: a walk at Qutub Minar, the calm grounds of Lotus Temple, or a multi-state food lunch at Dilli Haat INA. Save Chandni Chowk for a daytime food walk on 1 January rather than the midnight crowd.</p>
<h2>Staying in? Make home the venue</h2>
<p>Plenty of Delhi will welcome 2027 at home, and honestly, it can be the best seat in the city. Our guide to <a href="/posts/new-year-decoration-ideas-at-home-india.html">new year decoration ideas at home in India</a> shows how candlelight, a brass diya midnight ritual and one dressed table turn a flat into a celebration — no pass, no cab surge, and your own bed at the end of the night.</p>
<h2>Before you head out: practical checks</h2>
<ul>
<li><strong>Confirm your pass:</strong> prices and availability above were listed on 31 December 2026 and can change or sell out during the day.</li>
<li><strong>Metro and traffic:</strong> check Delhi Metro and Delhi Traffic Police advisories before leaving; restrictions near Connaught Place and India Gate are common on New Year's Eve.</li>
<li><strong>Age and ID:</strong> several venues are 18+ or 21+; carry a government ID. The legal drinking age in Delhi is 25.</li>
<li><strong>Get home safely:</strong> fix a meeting point, keep phones charged, and never drive after drinking.</li>
</ul>
<p>However you spend tonight — front row at The Leela, dancing in Punjabi Bagh, standing with the crowd at Connaught Place, or lighting a diya at home — we wish you a safe, happy start to 2027. Happy New Year from Vianjali Reads.</p>
<h2>Frequently asked questions</h2>
<h3>What are the best New Year Eve events in Delhi tonight?</h3>
<p>For a big ticketed night, Sunanda Sharma live at The Leela Ambience Convention Hotel and the gala at Zone Connect by The Park, Saket lead the listings. Haveli Dharampura offers a heritage dinner in Old Delhi, and Connaught Place and India Gate draw the biggest free midnight crowds.</p>
<h3>How much does a New Year party pass cost in Delhi?</h3>
<p>Listed passes tonight range from ₹299 onwards at The Darzi Bar to ₹42,500 for premium packages at The Leela, as listed by WanderOn on 31 December 2026. Most lounge parties sit between ₹499 and ₹2,699. Always check what a pass includes before paying.</p>
<h3>Are there free New Year celebrations in Delhi?</h3>
<p>Yes. India Gate and Kartavya Path, Connaught Place and Hauz Khas Village are free to walk around on 31 December, and Gurdwara Bangla Sahib is open through the night for a quiet start to the year.</p>
<h3>Where should couples celebrate New Year's Eve in Delhi?</h3>
<p>Couples who want dinner and music in one place can look at Haveli Dharampura's Old Delhi soiree or Zone Connect's gala dinner in Saket. For a calmer plan, a Connaught Place dinner followed by the free midnight crowd outside works well — book the table early.</p>
<h3>How do I get home safely after midnight in Delhi?</h3>
<p>Plan the return before you leave: keep a metro card ready, fix a meeting point with your group, and expect cab prices and waiting times to rise after midnight. If you are drinking, do not drive — use a cab, metro or a designated driver.</p>
"""}
,{"slug": "new-year-eve-events-in-pune", "img": "pune-nye", "cat": "Pune guide",
"title": "New Year Eve Events in Pune 2026: Best Parties Tonight, Couple Prices and Free Plans",
"desc": "New year eve events in Pune tonight, 31 December 2026: best new year parties in Pune by area with couple ticket prices and timings, plus a free midnight plan.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "Rooftop carnival New Year Eve party with DJ and confetti in Pune",
"caption": "Pune tonight: rooftop carnivals, masquerade nights and budget lounge parties. Prices as listed on 27–31 December 2026; confirm before booking.",
"keywords": "new year eve events in pune, new year party in pune, new year parties in pune, pune new year couple price, free new year pune",
"faq": [("What are the best New Year Eve events in Pune tonight?", "Asilo's Grand New Year Carnival at The Westin Koregaon Park and Ballr's masquerade night in Kalyani Nagar lead the listings, while Flo Hinjawadi and Epitome at The Mills are the lowest-priced couple options found."),
("How much is a couple ticket for a New Year party in Pune?", "Listed couple prices range from ₹1,800 at Stellaris 3.0 near Kasarsai Dam to ₹6,000 at Ballr, Kalyani Nagar, checked 27 December 2026. Many 'from' prices are women-only tickets, so check the couple price before paying."),
("Is there a free New Year plan in Pune?", "Yes — the New Year's Eve kirtan at Sadhu Vaswani Mission is listed as free entry, 10:45 pm to 12:30 am, open to all ages."),
("Which area is best for New Year parties in Pune?", "Koregaon Park and Kalyani Nagar have the best-known parties, The Mills in Shivajinagar runs late, and Hinjawadi-Wakad-Baner suit west Pune residents who want to avoid crossing the city at midnight.")],
"shop": "Celebrating at home in Pune? Our Floral Trio of scented candles is ₹1,600 (MRP ₹1,997), free delivery on orders of ₹999 and above, cash on delivery available.",
"body": """
<p>Pune does New Year's Eve its own way: a rooftop carnival in Koregaon Park, a masquerade in Kalyani Nagar, parties at The Mills running towards 4 am, and budget lounge nights in Hinjawadi and Wakad so west Pune does not have to cross the city at midnight. Tonight's new year eve events in Pune span couple tickets from ₹1,800 to ₹6,000 in the listings checked this week — plus one genuinely free midnight plan. This guide groups the best new year parties in Pune by area, with couple prices first, because the headline 'from' price on most ticket pages is usually the women-only ticket.</p>
<p>Prices and timings below come from Pune New Year listings checked on 27 December 2026 and rechecked in search results on 31 December. Early-bird rates rise through the week and passes sell out, so open the ticket page and confirm inclusions — full cover, food, drinks or entry only — before you plan around a number.</p>
<h2>Where to go tonight: quick picks by area</h2>
<table>
<tr><th>Area</th><th>Best for</th><th>Venues listed</th></tr>
<tr><td>Koregaon Park</td><td>Open-air carnival, calm dinner</td><td>Asilo at The Westin, Santé, The Sassy Spoon</td></tr>
<tr><td>Kalyani Nagar</td><td>Masquerade night</td><td>Ballr</td></tr>
<tr><td>The Mills, Shivajinagar</td><td>Late-night parties</td><td>Epitome, Di Mora, 2BHK, FC Road Social nearby</td></tr>
<tr><td>Yerawada</td><td>Beer-garden party</td><td>Baraza Beer Garden</td></tr>
<tr><td>Hinjawadi / Wakad / Baner</td><td>Budget couple nights</td><td>Flo, Akasa, Talli, Knock Out</td></tr>
<tr><td>Free</td><td>Quiet midnight</td><td>Sadhu Vaswani Mission kirtan</td></tr>
</table>
<figure><img src="/assets/img/nye-fireworks-1200.jpg" alt="Fireworks over a New Year Eve party crowd celebrating midnight in Pune" width="1200" height="675" loading="lazy"><figcaption>Countdown energy, Pune style — pick your area first, then your party.</figcaption></figure>
<h2>Koregaon Park and Kalyani Nagar New Year parties</h2>
<h3>The Grand New Year Carnival at Asilo, The Westin</h3>
<p>Pune's best-known open-air party: a carnival theme with live acts, then DJ Krautek, dancing under the sky until 1:30 am. Book the couple ticket, not the headline price.</p>
<ul><li><strong>Date:</strong> 31 December 2026</li><li><strong>Venue:</strong> Asilo, The Westin Pune Koregaon Park</li><li><strong>Ticket:</strong> ₹2,000 women, ₹4,000 per couple, ₹6,000 men (District)</li><li><strong>Timings:</strong> 9 pm onwards</li><li><strong>Age limit:</strong> 21+</li></ul>
<h3>Masquerade Night at Ballr, Kalyani Nagar</h3>
<p>A masked, full-cover party night for couples who want the dress-up version of New Year's Eve.</p>
<ul><li><strong>Date:</strong> 31 December 2026</li><li><strong>Venue:</strong> Ballr, Kalyani Nagar</li><li><strong>Ticket:</strong> ₹2,000 women, ₹6,000 per couple, full cover</li><li><strong>Timings:</strong> 8:30 pm to 1:30 am</li></ul>
<h3>Calmer Koregaon Park plans: Santé and The Sassy Spoon</h3>
<p>Not everyone wants a dance floor. Santé lists live music with a ₹200 cover (food extra), 8 pm to 10:30 pm — dinner first, midnight wherever you like. The Sassy Spoon lists ₹3,500 per couple, 8 pm to midnight, for a dinner-led evening.</p>
<h2>The Mills and central Pune: the late crowd</h2>
<h3>2027 Unlocked at Epitome, The Mills</h3>
<p>One of the lowest couple prices in the central listings, with the party running deep into the night towards 4 am.</p>
<ul><li><strong>Venue:</strong> Epitome, The Mills, Shivajinagar</li><li><strong>Ticket:</strong> ₹2,999 per couple, full cover; ₹1,499 women</li></ul>
<h3>Di Mora and 2BHK at The Mills</h3>
<p>Di Mora's champagne-and-confetti night lists ₹5,000 per couple, while Red Royale 7.0 at 2BHK lists ₹4,000 per couple — same complex, different budgets, easy group coordination.</p>
<h3>Baraza Beer Garden, Yerawada</h3>
<p>A straightforward beer-garden party at ₹3,000 per couple (₹1,500 per person in low-cost listings) — good value on the east side.</p>
<h2>West Pune: Hinjawadi, Wakad and Baner</h2>
<h3>New York Countdown at Flo, Hinjawadi</h3>
<p>The lowest-priced couple ticket among the main party listings: ₹2,500 per couple, full cover, with women at ₹1,000. Ideal if you live or work in Hinjawadi.</p>
<h3>Akasa Poolbar, Wakad</h3>
<p>Best value found for two with food and drinks included: ₹2,000 per couple early bird, 7:30 pm to 12:30 am.</p>
<h3>Talli and Knock Out, Baner</h3>
<p>Talli's retro night lists ₹4,000 per couple, 8 pm to midnight; Knock Out sports bar starts at ₹1,500, 8:30 pm to 1:30 am, for a casual group night.</p>
<h2>New Year party couple prices in Pune at a glance</h2>
<table>
<tr><th>Area</th><th>Party</th><th>Couple price</th><th>Notes</th></tr>
<tr><td>Kasarsai Dam</td><td>Stellaris 3.0</td><td>₹1,800</td><td>Entry; food extra</td></tr>
<tr><td>Wakad</td><td>Akasa</td><td>₹2,000</td><td>Food and drinks included</td></tr>
<tr><td>Hinjawadi</td><td>Flo</td><td>₹2,500</td><td>Full cover</td></tr>
<tr><td>The Mills</td><td>Epitome</td><td>₹2,999</td><td>Full cover</td></tr>
<tr><td>Yerawada</td><td>Baraza</td><td>₹3,000</td><td>Beer garden</td></tr>
<tr><td>Koregaon Park</td><td>Asilo</td><td>₹4,000</td><td>21+, open air</td></tr>
<tr><td>The Mills</td><td>Di Mora</td><td>₹5,000</td><td>Champagne theme</td></tr>
<tr><td>Kalyani Nagar</td><td>Ballr</td><td>₹6,000</td><td>Masquerade, full cover</td></tr>
</table>
<p>Full cover means the ticket amount can usually be spent on food and drinks; entry-only tickets cannot. Check stag, couple and women categories separately, and whether taxes are included.</p>
<h2>Free and low-cost New Year plans in Pune</h2>
<p>The confirmed free plan is the New Year's Eve kirtan at Sadhu Vaswani Mission — kirtan, meditation and a talk timed for midnight, 10:45 pm to 12:30 am, free on AllEvents and open to all ages. For low cost, Santé's ₹200 cover dinner and Thikana Hinjawadi from ₹550 keep the night gentle on the wallet.</p>
<h2>Family New Year in Pune</h2>
<p>With children, Sneh Resort near Kasarsai Dam lists ₹1,650 per person with unlimited food, and The Orchid Balewadi lists a gala buffet at ₹4,720 for two with mocktails (₹7,080 with alcohol), 7 pm to 11 pm — home before the roads get busy.</p>
<h2>Before you head out</h2>
<ul><li><strong>Confirm the ticket:</strong> prices checked 27 December 2026; early-bird rates rise.</li><li><strong>Stay in your area:</strong> Koregaon Park lanes and Hinjawadi roads fill up; cab waits spike after midnight.</li><li><strong>ID and age:</strong> several parties are 21+; carry government ID. Legal drinking age in Maharashtra is 25 for spirits.</li><li><strong>Never drive after drinking</strong> — pre-book the ride home.</li></ul>
<p>However Pune rings in 2027 for you — rooftop carnival, masquerade, or a quiet kirtan — we wish you a safe, happy New Year. Also see our guides to <a href="/posts/new-year-eve-events-in-delhi.html">New Year Eve events in Delhi</a> and <a href="/posts/new-year-decoration-ideas-at-home-india.html">celebrating at home</a>.</p>
<h2>Frequently asked questions</h2>
<h3>What are the best New Year Eve events in Pune tonight?</h3>
<p>Asilo's Grand New Year Carnival at The Westin Koregaon Park and Ballr's masquerade in Kalyani Nagar lead the listings; Flo Hinjawadi and Epitome at The Mills are the lowest-priced couple options.</p>
<h3>How much is a couple ticket in Pune?</h3>
<p>From ₹1,800 at Stellaris 3.0 to ₹6,000 at Ballr, checked 27 December 2026. Headline 'from' prices are often women-only tickets.</p>
<h3>Is there a free New Year plan in Pune?</h3>
<p>Yes — Sadhu Vaswani Mission's New Year's Eve kirtan, 10:45 pm to 12:30 am, free entry, all ages.</p>
<h3>Which area is best?</h3>
<p>Koregaon Park–Kalyani Nagar for the best-known parties, The Mills for late nights, Hinjawadi-Wakad-Baner to stay west and skip the midnight drive.</p>
"""}

,{"slug": "new-year-eve-events-in-mumbai", "img": "mumbai-nye", "cat": "Mumbai guide",
"title": "New Year Eve Events in Mumbai 2026: Best Parties Tonight, Ticket Prices and Free Places",
"desc": "New year eve events in Mumbai tonight, 31 December 2026: best new year parties in Mumbai by area with ticket prices and timings, from Bandra rooftops to Juhu beach hotels.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "Rooftop New Year Eve party with DJ, confetti and Mumbai skyline and sea behind",
"caption": "Mumbai tonight: Bandra rooftops, Juhu beach hotels, BKC glamour. Prices as listed 5–29 December 2026; confirm before booking.",
"keywords": "new year eve events in mumbai, new year party in mumbai, new year parties in mumbai, mumbai new year tickets, free new year mumbai",
"faq": [("What are the best New Year Eve events in Mumbai tonight?", "Bandra's NYE Above The City rooftop, Bar Bank in Juhu, Four Seasons AER rooftop and Novotel Juhu Beach lead the listings, from ₹1,499 onwards to ₹30,000 per person with a table."),
("How much does a New Year party ticket cost in Mumbai?", "Listed tickets range from ₹799 onwards in Mulund and ₹1,499 onwards at Bar Stock Exchange venues to ₹25,000–30,000 per person at AER, Four Seasons, in listings checked 5–29 December 2026."),
("Are there free places to celebrate New Year in Mumbai?", "Marine Drive, Bandra Bandstand, Juhu Beach and Gateway of India area draw free midnight crowds; expect police restrictions and plan public transport."),
("Where should couples go in Mumbai?", "AER's Starlit Soirée or Novotel Juhu's coastal dinner for a splurge; Bar Bank Juhu or Bandra rooftops for party energy with a view.")],
"shop": "Staying in instead? Our Floral Trio of scented candles is ₹1,600 (MRP ₹1,997), free delivery on orders of ₹999 and above, cash on delivery available.",
"body": """
<p>Mumbai on 31 December is a city of rooftops and shorelines: a Bandra rooftop with fireworks, Juhu beach hotels pouring into the night, a black-tie gala in Worli, and the free midnight crowd along Marine Drive. Tonight's new year eve events in Mumbai run from ₹799 onwards in Mulund to ₹30,000 a head with a table at AER — so the real question is not whether to celebrate, but which Mumbai you want. This guide groups the best new year parties in Mumbai by area with listed ticket prices and timings, so you can stay near home and still end the year properly.</p>
<p>Prices below come from Mumbai New Year listings checked between 5 and 29 December 2026. They move fast in the last week — taxes, table packages and cover charges change the real bill — so confirm the final terms on the ticketing page before paying.</p>
<h2>Where to go tonight: quick picks by area</h2>
<table>
<tr><th>Area</th><th>Best for</th><th>Venues listed</th></tr>
<tr><td>Bandra / Khar</td><td>Rooftop party, SOCIAL night</td><td>Bar Stock Exchange Bandra, Khar SOCIAL</td></tr>
<tr><td>Juhu</td><td>Beach hotels, club takeover</td><td>Bar Bank, Novotel Juhu Beach, JW Marriott Juhu</td></tr>
<tr><td>Worli / Lower Parel</td><td>Glamour, rooftop views</td><td>Four Seasons AER and Opus, Lord of the Drinks, Nayra</td></tr>
<tr><td>Andheri / BKC</td><td>Hotel lawns, lounge nights</td><td>The LaLiT, 145 Andheri, BAĞLAMI BKC</td></tr>
<tr><td>Powai / Chembur / Mulund</td><td>Stay-local parties</td><td>Yuhi Lounge Powai, Bar Stock Exchange Chembur, The Basileio Mulund</td></tr>
<tr><td>Free</td><td>Midnight crowds</td><td>Marine Drive, Bandstand, Juhu Beach</td></tr>
</table>
<figure><img src="/assets/img/nye-fireworks-1200.jpg" alt="Fireworks over a New Year Eve crowd celebrating midnight in Mumbai" width="1200" height="675" loading="lazy"><figcaption>Midnight over Mumbai — rooftops, shoreline and fireworks.</figcaption></figure>
<h2>Bandra and Khar New Year parties</h2>
<h3>NYE Above The City at The Bar Stock Exchange, Bandra</h3>
<p>A rooftop bash on Linking Road with multiple DJs, food and drink packages and fireworks under the stars — Bandra's headline party in the listings.</p>
<ul><li><strong>Date:</strong> 31 December 2026</li><li><strong>Venue:</strong> The Bar Stock Exchange, Linking Road, Bandra</li><li><strong>Ticket:</strong> ₹1,499 onwards in early listings; ₹2,499 onwards in later listings</li><li><strong>Timings:</strong> 9:30 pm to 2 am</li><li><strong>Age limit:</strong> 21+</li></ul>
<h3>Never Have I Ever at Khar SOCIAL</h3>
<p>SOCIAL's themed night mixes curated cocktails, unconventional food and a confession card game — party with a twist, 8 pm to 1:30 am, listed from ₹2,000–3,000 onwards depending on outlet and date checked.</p>
<h2>Juhu: beach hotels and club nights</h2>
<h3>The Final Countdown at Bar Bank, Juhu</h3>
<p>Four DJs, live acts and a club-takeover countdown near Juhu Tara Road, listed ₹2,499–3,499 onwards, 9:30 pm to 2:30 am.</p>
<h3>Sea, Sand &amp; Stars at Novotel Mumbai Juhu Beach</h3>
<p>Three venues in one hotel: Gadda Da Vida's coastal affair with live band, DJ, buffet and premium beverages at ₹7,500 per adult (kids' buffet ₹3,500), The Square at ₹4,000 per adult (kids ₹2,000), and Sampan à la carte. Timings 8 pm onwards — the family-friendly splurge.</p>
<h3>Midnight in Rouge at JW Marriott Mumbai Juhu</h3>
<p>Lotus Café's sea-facing crimson-themed affair, 9 pm onwards, listed at ₹10,000 in early guides — confirm current pricing.</p>
<h2>Worli and Lower Parel: glamour and rooftops</h2>
<h3>Four Seasons Hotel Mumbai: AER and Opus</h3>
<p>Two ways to do it: Opus hosts Black Tie &amp; Bubbles gala dinner, 8 pm to midnight, ₹6,000 plus taxes food-only or ₹8,000 with select beverages (children ₹2,995 plus taxes). AER's Starlit Soirée rooftop runs 8 pm onwards at ₹25,000 plus taxes per person, ₹30,000 with a table — Mumbai's premium ticket tonight.</p>
<h3>Lord of the Drinks, Worli and Nayra, Lower Parel</h3>
<p>Lord of the Drinks lists its Vegas-themed night from ₹3,000 onwards, 8:30 pm, 21+. Nayra in Kamala Mills brings Afro beats and Bollywood DJs from 9 pm onwards, tickets on SortMyScene and District.</p>
<h2>Andheri, BKC and the suburbs</h2>
<h3>Bollywood New Year's Eve at The LaLiT Mumbai</h3>
<p>Hotel-lawn Bollywood night in Andheri East, listed ₹7,079 onwards — big production, easy for airport-side residents.</p>
<h3>Stay-local options</h3>
<p>Yuhi Lounge Powai's Mumbai's Manhattan lists ₹2,500 onwards, 8 pm, 18+. Bar Stock Exchange Chembur and Lower Parel list ₹1,499 onwards, 9:30 pm, 21+. The Basileio Mulund's Sin City 2027 is the budget pick at ₹799 onwards, 8 pm, 18+. 145 Andheri lists ₹2,000 onwards, 9 pm, 21+, and BAĞLAMI BKC lists ₹2,000 onwards from 10:45 pm, 21+.</p>
<h2>New Year party ticket prices in Mumbai at a glance</h2>
<table>
<tr><th>Area</th><th>Event</th><th>Listed ticket</th></tr>
<tr><td>Mulund</td><td>Sin City 2027, The Basileio</td><td>₹799 onwards</td></tr>
<tr><td>Bandra / Juhu / Chembur</td><td>Bar Stock Exchange parties</td><td>₹1,499 onwards</td></tr>
<tr><td>Andheri / BKC</td><td>145 Andheri, BAĞLAMI</td><td>₹2,000 onwards</td></tr>
<tr><td>Juhu</td><td>Bar Bank</td><td>₹2,499 onwards</td></tr>
<tr><td>Powai</td><td>Yuhi Lounge</td><td>₹2,500 onwards</td></tr>
<tr><td>Worli</td><td>Lord of the Drinks</td><td>₹3,000 onwards</td></tr>
<tr><td>Andheri East</td><td>The LaLiT Lawns</td><td>₹7,079 onwards</td></tr>
<tr><td>Juhu Beach</td><td>Novotel Gadda Da Vida</td><td>₹7,500 per adult</td></tr>
<tr><td>Worli</td><td>Four Seasons AER</td><td>₹25,000–30,000 plus taxes</td></tr>
</table>
<p>Check whether a ticket is entry, full cover, or a food-and-drink package, and whether taxes and convenience fees are included.</p>
<h2>Free places to celebrate New Year in Mumbai</h2>
<p>Marine Drive's promenade, Bandra Bandstand, Juhu Beach and the Gateway of India area draw Mumbai's free midnight crowds. Expect police barricades, traffic restrictions and packed local trains; go early, keep valuables minimal, and decide your station home before midnight.</p>
<h2>Family New Year in Mumbai</h2>
<p>Novotel Juhu's kids' buffet pricing and Four Seasons Opus children's pricing make hotel dinners the easiest family plan. Seven Eleven Club Mira-Bhayandar and Banjara at Goldfinch Andheri East list tickets for ages 5+ and 6+ respectively in early listings — verify age rules before booking.</p>
<h2>Before you head out</h2>
<ul><li><strong>Confirm price and inclusions</strong> on BookMyShow, District or the venue page — listings checked 5–29 December 2026.</li><li><strong>Transport:</strong> Western line crowds and cab surge after midnight; stay in your suburb if you can.</li><li><strong>ID and age:</strong> many parties are 21+; legal drinking age in Maharashtra is 25 for spirits.</li><li><strong>Never drive after drinking.</strong></li></ul>
<p>From a Bandra rooftop to the Marine Drive crowd, we wish you a safe, happy start to 2027. Also see <a href="/posts/new-year-eve-events-in-delhi.html">Delhi</a> and <a href="/posts/new-year-eve-events-in-pune.html">Pune</a> guides, or <a href="/posts/new-year-decoration-ideas-at-home-india.html">celebrate at home</a>.</p>
<h2>Frequently asked questions</h2>
<h3>What are the best New Year Eve events in Mumbai tonight?</h3>
<p>Bandra's rooftop NYE, Bar Bank Juhu, Four Seasons AER and Novotel Juhu Beach lead the listings.</p>
<h3>How much is a ticket?</h3>
<p>₹799 onwards in Mulund to ₹30,000 per person with a table at AER, in listings checked 5–29 December 2026.</p>
<h3>Free places?</h3>
<p>Marine Drive, Bandstand, Juhu Beach and Gateway of India area — free, crowded, plan transport.</p>
<h3>Best for couples?</h3>
<p>AER or Novotel Juhu for a splurge; Bar Bank or Bandra rooftops for energy with a view.</p>
"""}
,{"slug": "is-it-right-time-to-purchase-gold", "img": "gold-rate", "cat": "Money guide",
"title": "Is It Right Time to Purchase Gold? Gold Rate Today in India, Then vs Now and 2027 Expert View",
"desc": "Is it right time to purchase gold in India? Gold rate today 31 Dec 2026: 24K Rs 1,25,290 per 10g. See then vs now prices, expert expectations for 2027, buy vs wait, and FAQs.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "Gold coins and bars poster asking is it right time to purchase gold, gold rate today India 24K 125290 per 10 grams",
"caption": "Gold ends 2026 lower than it began — but still historically expensive. Rates as reported on 31 December 2026; confirm today's rate before buying.",
"keywords": "is it right time to purchase gold, gold rate today india, gold price today, 24k gold rate, 22k gold rate, gold price forecast 2027, should i buy gold now",
"faq": [("Is it right time to purchase gold in India right now?", "It depends on why you are buying. Gold on 31 December 2026 is about 7 percent below its 1 January 2026 rate and well below the reported January peak near Rs 1.8 lakh per 10 grams, so you are not buying at the top. But it is still historically expensive and experts disagree on 2027, so for investment, buying in parts is safer than one lump sum. This is information, not financial advice."),
("What is the gold rate today in India?", "On the morning of 31 December 2026, indicative shop rates reported by Jagran Josh were 24K gold at Rs 1,25,290 per 10 grams (Rs 12,529 per gram) and 22K at Rs 1,14,850 per 10 grams (Rs 11,485 per gram) in Mumbai and Chennai, with Delhi slightly higher at Rs 1,25,450 and Rs 1,15,000. Rates exclude 3 percent GST and making charges and change during the day."),
("Will gold price fall further in 2027?", "It can. The World Gold Council has outlined a scenario where higher interest rates and a stronger dollar could push gold down another 10 to 15 percent, and an opposite scenario where lower yields and uncertainty could lift it 10 to 20 percent. Indian experts quoted by ET Now mostly see Rs 1,30,000 to Rs 1,40,000 per 10 grams in the second half of 2027, but none of this is guaranteed."),
("How much can gold rise in 2027 and in how much time?", "Experts quoted in late December 2026 mostly expect a gradual, second-half recovery rather than a straight jump: Anand Rathi and ICICI Direct analysts see Rs 1,30,000 to Rs 1,40,000 per 10 grams in the second half of 2027, while the IBJA president spoke of a possible recovery toward 5,000 dollars an ounce. Treat these as scenarios over 6 to 12 months, not promises."),
("Should I buy gold jewellery now or wait?", "If the jewellery is for a wedding or a fixed occasion, waiting rarely helps because making charges of roughly 8 to 25 percent plus 3 percent GST matter more than small daily rate moves. Compare making charges between jewellers, insist on BIS hallmark with HUID, and buy when you need it. If there is no occasion and no hurry, you can watch rates and buy in parts."),
("Is gold a good investment for the long term?", "Gold has protected wealth over long periods and central banks keep buying it, which supports prices, but it pays no interest or dividend and can fall sharply, as 2026 showed. Many advisers keep gold as a small part of a diversified portfolio rather than the whole plan. Consider your goals and take advice from a SEBI-registered adviser for personal decisions."),
("What is the difference between 24K, 22K and 18K gold?", "24K is 99.9 percent pure gold, used for coins and bars but too soft for most jewellery. 22K is 91.6 percent gold mixed with alloys for strength, and is the standard for Indian ornaments. 18K is 75 percent gold, common in diamond and studded jewellery. Price per gram follows purity, so always compare the same karat."),
("How much GST and making charges apply on gold jewellery?", "Gold jewellery in India attracts 3 percent GST on the metal value and 5 percent GST on making charges, as Business Today notes. Making charges themselves vary by design and jeweller, commonly about 8 to 25 percent, and they are not recovered on resale, which is why the bill is always higher than the day's rate."),
("Digital gold, gold ETF, SGB or physical gold — which is better?", "For pure investment, gold ETFs and exchange-traded options avoid making charges and storage worry, while sovereign gold bonds have offered interest in past tranches but availability depends on government issues. Digital gold is convenient for small amounts but check the platform, spread and tax. Physical jewellery suits wearing and gifting, not efficient investing."),
("What is the gold rate in Delhi, Mumbai and Chennai today?", "As reported on 31 December 2026 morning, Delhi shop rates were 24K Rs 1,25,450 and 22K Rs 1,15,000 per 10 grams, while Mumbai and Chennai were 24K Rs 1,25,290 and 22K Rs 1,14,850 per 10 grams, excluding GST and making charges. City rates differ slightly every day, so confirm with your jeweller."),
("Why did gold fall in 2026?", "After a record run near Rs 1.8 lakh per 10 grams in January 2026, gold corrected as the US dollar strengthened, bond yields stayed high, the Federal Reserve signalled more rate hikes, and investors booked profits, according to reports by Business Today, Jagran Josh and Mint. Higher interest rates make non-yielding gold less attractive.")],
"shop": "Celebrating at home while you decide? Our Brass Ritual Diya is Rs 1,300 (MRP Rs 1,599) and the Floral Trio of scented candles is Rs 1,600 (MRP Rs 1,997), free delivery on orders of Rs 999 and above, cash on delivery available.",
"body": """
<p>If you are asking <strong>is it right time to purchase gold</strong> on the last day of 2026, you are not alone. Gold rate today in India is the search on every jeweller's board and every family WhatsApp group, because this year did something unusual: gold first ran to a record near <strong>Rs 1.8 lakh per 10 grams</strong> in January, then fell hard, and is ending the year near <strong>Rs 1.25 lakh per 10 grams</strong>. So is this the dip to buy, or a falling knife to avoid? The honest answer depends on one question first — are you buying to wear, or buying to invest? This guide puts today's verified rate, the then-versus-now picture, and what named experts actually expect in 2027 in one place, so you can decide with numbers instead of noise. <em>This article is information only, not financial advice.</em></p>
<h2>Gold rate today in India: 31 December 2026</h2>
<p>Indicative shop rates reported on the morning of <strong>31 December 2026</strong> by Jagran Josh put <strong>24K gold at Rs 1,25,290 per 10 grams (Rs 12,529 per gram)</strong> and <strong>22K gold at Rs 1,14,850 per 10 grams (Rs 11,485 per gram)</strong> in Mumbai and Chennai, with 18K at Rs 93,970 per 10 grams. Delhi was slightly higher at 24K Rs 1,25,450 and 22K Rs 1,15,000 per 10 grams. Business Today reported benchmark rates near Rs 1,23,460 per 10 grams and MCX gold futures near Rs 1,23,120 per 10 grams the same morning, which shows why two shops can quote two rates: benchmark, shop board and jeweller premium are different things. All these rates <strong>exclude 3% GST and making charges</strong>, and gold moves during the day, so always ask which rate your jeweller is using and get the breakup in writing.</p>
<table><thead><tr><th>City (31 Dec 2026 morning)</th><th>24K / 10g</th><th>22K / 10g</th><th>18K / 10g</th></tr></thead><tbody>
<tr><td>Delhi</td><td>Rs 1,25,450</td><td>Rs 1,15,000</td><td>Rs 94,120</td></tr>
<tr><td>Mumbai</td><td>Rs 1,25,290</td><td>Rs 1,14,850</td><td>Rs 93,970</td></tr>
<tr><td>Chennai</td><td>Rs 1,25,290</td><td>Rs 1,14,850</td><td>Rs 94,000</td></tr>
</tbody></table>
<p><small>Source: Jagran Josh gold rate report, 31 December 2026. Indicative retail rates, excluding GST and making charges.</small></p>
<h2>Then vs now: what gold cost before, what it costs today</h2>
<figure><img src="/assets/img/gold-chart-1200.jpg" alt="Pictorial bar chart of gold price in India then vs now: 1 January 2026 Rs 1.35 lakh, January peak near Rs 1.8 lakh, 31 December 2026 Rs 1.25 lakh, expert range for 2027 Rs 1.30 to 1.40 lakh per 10 grams" width="1200" height="675" loading="lazy"><figcaption>Then, now, and the expert range for 2027 — 24K gold per 10 grams. Forecast bars are expert scenarios, not promises.</figcaption></figure>
<table><thead><tr><th>When</th><th>24K gold / 10g</th><th>What it means</th></tr></thead><tbody>
<tr><td>1 January 2026</td><td>Rs 1,35,060</td><td>Year began already expensive (Jagran Josh)</td></tr>
<tr><td>January 2026 peak (reported)</td><td>Near Rs 1,80,000</td><td>Record run; about 35% fall since (Mint)</td></tr>
<tr><td>31 December 2026, today</td><td>Rs 1,25,290</td><td>About 7.2% below 1 January rate</td></tr>
<tr><td>2027 expert range (H2)</td><td>Rs 1,30,000–1,40,000</td><td>Most Indian experts quoted by ET Now</td></tr>
</tbody></table>
<p>Read that table carefully, because it cuts both ways. Yes, gold is roughly <strong>Rs 9,780 per 10 grams cheaper than on 1 January 2026</strong> and far below the January peak, so a buyer today is not chasing the record. But Rs 1.25 lakh is still a very high price by any long historical standard — families who bought at Rs 60,000–80,000 in earlier years are sitting on large gains, while anyone who bought near Rs 1.8 lakh this January is waiting to recover. The same price can be a relief and a risk at the same time.</p>
<h2>Why gold fell in 2026</h2>
<p>Reports through the year point to the same forces. The US Federal Reserve stayed hawkish and signalled further rate hikes, the dollar strengthened, and bond yields stayed elevated — all headwinds for gold, which pays no interest. Business Today noted exactly these pressures on 31 December, and Jagran Josh cited year-end profit booking and changing rate expectations. Spot gold was near <strong>3,519 dollars an ounce</strong> on the last morning of the year. On the other side, central bank buying and geopolitical tension kept a floor under prices, which is why gold corrected sharply but did not collapse.</p>
<h2>What experts expect in 2027: how much, and in how much time?</h2>
<p>No honest expert gives one number. Here is the range of named views published in late December 2026. <strong>Vedika Narvekar of Anand Rathi</strong> told ET Now she expects Rs 1,30,000–1,40,000 per 10 grams in the <strong>second half of 2027</strong>, with the first quarter nearer Rs 1,15,000–1,35,000. <strong>Anup Sahu of ICICI Direct</strong> also sees gold regaining momentum toward Rs 1,30,000–1,40,000 in 2027 as the Fed eventually eases. <strong>Gaurav Arora of SAHI</strong> calls Rs 1,20,000 the level to watch, with Rs 1,10,000 next if it breaks, and a range-bound first half. <strong>Prithviraj Kothari, President of IBJA</strong>, told Hindu BusinessLine a recovery of about 40% toward 5,000 dollars an ounce is possible, while the <strong>World Gold Council</strong> outlines both a further 10–15% fall if rates and the dollar rise, and a 10–20% rebound if yields fall and uncertainty grows. Jagran Josh summarises analyst projections of 4,500–5,000 dollars an ounce, equivalent to roughly Rs 1.33–1.50 lakh per 10 grams. In plain words: most experts expect <strong>gradual recovery over 6–12 months, stronger in the second half</strong>, with real downside risk first.</p>
<h2>Buy now or wait? Three honest scenarios</h2>
<ul>
<li><strong>You need jewellery for a wedding or occasion:</strong> buy when you need it. Making charges of about 8–25% plus GST matter more than a Rs 500 daily move. Spend your energy comparing making charges and checking BIS hallmark with HUID.</li>
<li><strong>You are investing for years:</strong> do not put everything in one day. Buying in parts — monthly, or on dips toward support levels experts cite — averages your price and removes the guess-the-bottom gamble.</li>
<li><strong>You are only chasing a quick profit:</strong> be careful. Gold fell about 35% from its peak this year; it can fall further if the Fed hikes and the dollar rises. Money you need soon does not belong in a volatile metal.</li>
</ul>
<h2>Jewellery, coins, digital gold, ETF or SGB?</h2>
<p>For wearing and gifting, BIS-hallmarked 22K jewellery is the Indian standard, but making charges are never recovered on resale. For investment, 24K minted coins avoid making charges but carry premiums and storage worry; gold ETFs track the price without physical handling; sovereign gold bonds have paid interest in past tranches, subject to government issues; digital gold allows tiny amounts but demands checking the platform's spread, purity backing and tax treatment. Whichever route you choose, keep bills, hallmark details and purity in writing.</p>
<h2>Before you pay: a 2-minute checklist</h2>
<ul>
<li>Confirm today's rate, karat and weight breakup on the bill.</li>
<li>Check BIS hallmark and HUID on every jewellery piece.</li>
<li>Compare making charges per gram or percent across two jewellers.</li>
<li>Remember the bill: metal value + making charges + 3% GST on metal and 5% GST on making.</li>
<li>Ask the buyback/exchange policy before buying, not after.</li>
</ul>
<p><strong>Bottom line:</strong> is it right time to purchase gold? For a needed purchase, yes — prices are well off the peak and waiting has its own cost. For investment, it is a reasonable time to start buying in parts, not a guaranteed bottom. For speculation, nobody knows, and anyone who promises certainty is selling something. Decide by your reason, not by the forecast.</p>
<h2>Frequently asked questions</h2>
<h3>Is it right time to purchase gold in India right now?</h3>
<p>It depends on why you are buying. Gold on 31 December 2026 is about 7 percent below its 1 January 2026 rate and well below the reported January peak near Rs 1.8 lakh per 10 grams, so you are not buying at the top. But it is still historically expensive and experts disagree on 2027, so for investment, buying in parts is safer than one lump sum. This is information, not financial advice.</p>
<h3>What is the gold rate today in India?</h3>
<p>On the morning of 31 December 2026, indicative shop rates reported by Jagran Josh were 24K gold at Rs 1,25,290 per 10 grams (Rs 12,529 per gram) and 22K at Rs 1,14,850 per 10 grams (Rs 11,485 per gram) in Mumbai and Chennai, with Delhi slightly higher at Rs 1,25,450 and Rs 1,15,000. Rates exclude 3 percent GST and making charges and change during the day.</p>
<h3>Will gold price fall further in 2027?</h3>
<p>It can. The World Gold Council has outlined a scenario where higher interest rates and a stronger dollar could push gold down another 10 to 15 percent, and an opposite scenario where lower yields and uncertainty could lift it 10 to 20 percent. Indian experts quoted by ET Now mostly see Rs 1,30,000 to Rs 1,40,000 per 10 grams in the second half of 2027, but none of this is guaranteed.</p>
<h3>How much can gold rise in 2027 and in how much time?</h3>
<p>Experts quoted in late December 2026 mostly expect a gradual, second-half recovery rather than a straight jump: Anand Rathi and ICICI Direct analysts see Rs 1,30,000 to Rs 1,40,000 per 10 grams in the second half of 2027, while the IBJA president spoke of a possible recovery toward 5,000 dollars an ounce. Treat these as scenarios over 6 to 12 months, not promises.</p>
<h3>Should I buy gold jewellery now or wait?</h3>
<p>If the jewellery is for a wedding or a fixed occasion, waiting rarely helps because making charges of roughly 8 to 25 percent plus 3 percent GST matter more than small daily rate moves. Compare making charges between jewellers, insist on BIS hallmark with HUID, and buy when you need it. If there is no occasion and no hurry, you can watch rates and buy in parts.</p>
<h3>Is gold a good investment for the long term?</h3>
<p>Gold has protected wealth over long periods and central banks keep buying it, which supports prices, but it pays no interest or dividend and can fall sharply, as 2026 showed. Many advisers keep gold as a small part of a diversified portfolio rather than the whole plan. Consider your goals and take advice from a SEBI-registered adviser for personal decisions.</p>
<h3>What is the difference between 24K, 22K and 18K gold?</h3>
<p>24K is 99.9 percent pure gold, used for coins and bars but too soft for most jewellery. 22K is 91.6 percent gold mixed with alloys for strength, and is the standard for Indian ornaments. 18K is 75 percent gold, common in diamond and studded jewellery. Price per gram follows purity, so always compare the same karat.</p>
<h3>How much GST and making charges apply on gold jewellery?</h3>
<p>Gold jewellery in India attracts 3 percent GST on the metal value and 5 percent GST on making charges, as Business Today notes. Making charges themselves vary by design and jeweller, commonly about 8 to 25 percent, and they are not recovered on resale, which is why the bill is always higher than the day's rate.</p>
<h3>Digital gold, gold ETF, SGB or physical gold — which is better?</h3>
<p>For pure investment, gold ETFs and exchange-traded options avoid making charges and storage worry, while sovereign gold bonds have offered interest in past tranches but availability depends on government issues. Digital gold is convenient for small amounts but check the platform, spread and tax. Physical jewellery suits wearing and gifting, not efficient investing.</p>
<h3>What is the gold rate in Delhi, Mumbai and Chennai today?</h3>
<p>As reported on 31 December 2026 morning, Delhi shop rates were 24K Rs 1,25,450 and 22K Rs 1,15,000 per 10 grams, while Mumbai and Chennai were 24K Rs 1,25,290 and 22K Rs 1,14,850 per 10 grams, excluding GST and making charges. City rates differ slightly every day, so confirm with your jeweller.</p>
<h3>Why did gold fall in 2026?</h3>
<p>After a record run near Rs 1.8 lakh per 10 grams in January 2026, gold corrected as the US dollar strengthened, bond yields stayed high, the Federal Reserve signalled more rate hikes, and investors booked profits, according to reports by Business Today, Jagran Josh and Mint. Higher interest rates make non-yielding gold less attractive.</p>
<p>Gifting gold this Lohri? First check the <a href="/posts/lohri-2027-date-13-or-14-january.html">Lohri 2027 date confusion, 13 or 14 January</a>, so the gift reaches on the right evening.</p>
<p><small>Sources checked 31 December 2026: Jagran Josh and Business Today gold rate reports of 31 December 2026; ET Now expert views updated 24 December 2026; Hindu BusinessLine, 27 December 2026; Mint gold price prediction 2027, 30 December 2026. Rates are indicative and change during the day. This article is for information only and is not financial or investment advice.</small></p>
"""}
,{"slug": "lohri-2027-date-13-or-14-january", "img": "lohri-2027", "cat": "Festival guide",
"title": "Lohri 2027 Date: 13 or 14 January? Why the Confusion, Bonfire Time and Makar Sankranti Link",
"desc": "Lohri 2027 date in India is Thursday 14 January by the panchang, while many calendars show 13 January. Here is why both dates appear, bonfire time, and how to celebrate at home.",
"date": "2026-12-31", "datestr": "31 December 2026",
"alt": "Lohri 2027 bonfire celebration in Punjab with family dancing around the fire with dhol, til, rewri and peanuts",
"caption": "Lohri 2027: the bonfire night of Punjab, Haryana, Himachal, Jammu and Delhi — dhol, til, rewri and winter warmth.",
"keywords": "lohri 2027 date, lohri 2027 13 or 14 january, lohri date 2027 india, makar sankranti 2027 date, lohri bonfire time, lohri celebration at home",
"faq": [("Is Lohri on 13 or 14 January 2027?", "By the panchang, Lohri 2027 in India is the evening of Thursday, 14 January 2027, because Makar Sankranti is observed on Friday, 15 January. The Punjab government holiday list and the Nanakshahi calendar keep the customary Wednesday, 13 January, so both dates are genuinely in use — follow your family and local tradition."),
("Why is Lohri 2027 not on 13 January like most years?", "Lohri is always the evening before Makar Sankranti, and Sankranti follows the Sun entering Makara rashi. In 2027 that moment is about 9:10 to 9:14 PM IST on 14 January, after sunset, so the Sankranti observance moves to 15 January and Lohri moves to the evening of 14 January."),
("When is Makar Sankranti 2027?", "Makar Sankranti is observed on Friday, 15 January 2027 in India, because the Sun enters Makara late on the night of 14 January. The snan, daan and punya kaal are kept the next morning."),
("What time should the Lohri bonfire be lit in 2027?", "After sunset in your city on 14 January 2027 — around 5:45 PM in Delhi, 5:43 PM in Chandigarh and 5:48 PM in Amritsar, as listed by panchang sources. Families usually gather between 6 and 8 PM."),
("Is Lohri a government holiday in 2027?", "Punjab's 2027 holiday list keeps Lohri on Wednesday, 13 January as a restricted holiday, even though the panchang date is 14 January. Check your state and office holiday list before planning leave."),
("What is offered in the Lohri fire?", "Til (sesame), gur (jaggery), rewri, peanuts, popcorn, makhana and sugarcane pieces are offered while circling the fire, with prayers for prosperity, a good harvest and warmth through the rest of winter."),
("Why is Lohri celebrated?", "Lohri marks the end of the coldest part of winter and the ripening of rabi crops such as wheat and sugarcane. It is the eve of Maghi (Makar Sankranti), celebrated above all in Punjab, Haryana, Himachal Pradesh, Jammu and Delhi, and by Punjabi families everywhere."),
("How can we celebrate Lohri at home in a flat?", "Use the society courtyard or terrace with permission, a small controlled fire in a metal drum or angeethi, or a symbolic diya-and-candle circle indoors. Add til-gur sweets, rewri, peanuts, dhol or Lohri songs, and warm drinks — and keep fire safety first."),
("What should we wear on Lohri?", "Bright winter ethnic wear: salwar suits, phulkari dupattas, kurtas with Nehru jackets or shawls, and warm layers for the cold evening. New brides and babies celebrating their first Lohri are traditionally dressed up and blessed.")],
"shop": "For a cosy Lohri evening at home, our Brass Ritual Diya is ₹1,300 (MRP ₹1,599) and the Floral Trio of scented candles is ₹1,600 (MRP ₹1,997), with free delivery on orders of ₹999 and above and cash on delivery available.",
"body": """
<p>If you have checked two calendars for Lohri 2027 and found two different dates, you are not alone. One says Wednesday, 13 January 2027. Another says Thursday, 14 January 2027. Both cannot be a printing mistake — and, honestly, neither side has made a silly error. The short answer: <strong>by the panchang, Lohri 2027 in India is the evening of Thursday, 14 January 2027</strong>, because Makar Sankranti is observed on Friday, 15 January. At the same time, the Punjab government holiday list and the Nanakshahi calendar keep the customary 13 January, so many families will light the bonfire that evening instead. This guide explains exactly why the confusion happens, what time to light the fire, and how to celebrate Lohri beautifully at home — whether your family follows the 13th or the 14th.</p>
<p>Lohri is the great winter bonfire night of Punjab, Haryana, Himachal Pradesh, Jammu and Delhi: dhol beats in the cold air, phulkari dupattas, bowls of til, rewri, peanuts and popcorn, sugarcane, and the whole neighbourhood circling one warm fire. It is also, for many homes, the first big festival gathering of the new year — which is why getting the date right matters for invitations, leave plans and family travel.</p>
<h2>Lohri 2027 date at a glance</h2>
<table><tr><th>Question</th><th>Answer for 2027</th></tr>
<tr><td>Lohri date (panchang, India)</td><td><strong>Thursday, 14 January 2027</strong> (evening)</td></tr>
<tr><td>Customary / Punjab holiday-list date</td><td>Wednesday, 13 January 2027 (restricted holiday)</td></tr>
<tr><td>Makar Sankranti / Maghi observed</td><td>Friday, 15 January 2027</td></tr>
<tr><td>Sun enters Makara (Sankranti moment)</td><td>About 9:10–9:14 PM IST, 14 January 2027</td></tr>
<tr><td>Bonfire time</td><td>After sunset — about 5:45 PM Delhi, 5:48 PM Amritsar</td></tr></table>
<h2>Why is there confusion between 13 and 14 January?</h2>
<p>Lohri has no tithi of its own. It is fixed to the Sun, not the Moon: it is always the evening before Makar Sankranti (Maghi), the day the Sun enters Makara rashi, sidereal Capricorn, and begins its northward journey, Uttarayana. In most years the Sun makes that entry during the day on 14 January, so Sankranti is on the 14th and Lohri falls neatly on the evening of 13 January. That is what happened in 2025 and 2026, and it is the date printed in most people's memory.</p>
<p>2027 is one of the years when the Sun is late. Panchang calculations put the Sankranti moment at about 9:10 to 9:14 PM IST on Thursday, 14 January 2027 — well after sunset. When a Sankranti happens after sunset, panchang practice moves the festival observance — the holy dip, charity and punya kaal — to the next morning. So Makar Sankranti is observed on Friday, 15 January 2027, and Lohri, being the evening before it, lands on Thursday, 14 January. That is the date Drik Panchang gives for New Delhi and Amritsar, and panchang sites for cities across India list the same evening.</p>
<p>So why do so many calendars still show 13 January? Two reasons. First, habit: some printed calendars and websites simply repeat 13 January every year, which is correct only in years when Sankranti is on the 14th. Second, tradition: the Punjab government's 2027 holiday list keeps Lohri on Wednesday, 13 January as a restricted holiday, and the Nanakshahi calendar puts 1 Magh on 14 January, which again makes the Lohri evening the 13th. In Canada, the USA and the UK, Lohri 2027 is also kept on Wednesday, 13 January local time. The practical rule is simple: if your family follows the panchang, light the fire on the evening of the 14th; if your family, society or office follows the Punjab holiday list, celebrate on the 13th — and do not argue about it over the rewri. Both evenings carry the same warmth.</p>
<figure><img src="/assets/img/lohri-offerings-1200.jpg" alt="Hands offering til, rewri, peanuts and popcorn into the Lohri bonfire flames with a brass thali and marigolds" width="1200" height="675" loading="lazy"><figcaption>Til, gur, rewri, peanuts and popcorn — the classic Lohri offerings circled into the fire with prayers for prosperity.</figcaption></figure>
<h2>What Lohri really celebrates</h2>
<p>Lohri closes the coldest stretch of winter, the month of Poh, and celebrates the ripening rabi harvest — wheat standing green in the fields and sugarcane ready to cut. Fire is thanked for warmth and life; the Sun is welcomed back as days slowly lengthen after Maghi. The songs remember Dulla Bhatti, the folk hero of Punjab who rescued girls from forced marriage and arranged their weddings, which is why his name is sung at every Lohri fire and why the festival is especially dear to families with a new bride or a newborn baby. A baby's first Lohri and a bride's first Lohri after marriage are celebrated with extra blessings, gifts and sweets — if that is your home this year, the evening deserves a little extra planning.</p>
<h2>Bonfire time and simple Lohri vidhi at home</h2>
<p>Light the fire after sunset in your city: around 5:45 PM in Delhi, 5:43 PM in Chandigarh and 5:48 PM in Amritsar on 14 January 2027, with families usually gathering between 6 and 8 PM. The home vidhi is simple and joyful rather than formal:</p>
<ul>
<li><strong>Prepare the fire:</strong> a courtyard or terrace bonfire, a metal drum, or an angeethi; indoors, a symbolic circle of diyas and candles works for flats.</li>
<li><strong>Offerings thali:</strong> til, gur, rewri, peanuts, popcorn, makhana and small sugarcane pieces.</li>
<li><strong>Circle the fire:</strong> walk around it, offering a handful each round, praying for health, prosperity and a good harvest.</li>
<li><strong>Sing and dance:</strong> Lohri songs, Dulla Bhatti, dhol or a good playlist, and bhangra or gidda around the warmth.</li>
<li><strong>Share the prasad:</strong> til-gur sweets, rewri and peanuts for everyone, plus hot chai, coffee or kahwa against the January cold.</li>
</ul>
<p>Safety first, always: keep the fire away from curtains, parked vehicles and dry decorations, keep children supervised, keep water or sand nearby, and make sure the fire is fully out before everyone goes in. In societies, take permission for common areas and follow local rules on open fires.</p>
<h2>How to make Lohri at home feel special</h2>
<p>You do not need a village courtyard to make the evening glow. Dress one corner in phulkari colours, lay out brass bowls of rewri and peanuts, light a brass diya and scented candles as the sky darkens, and serve til-gur ladoos with hot drinks. Our guide to <a href="/posts/new-year-decoration-ideas-at-home-india.html">warm, last-minute home decoration with candlelight</a> works just as well for a Lohri gathering — one colour story, layered warm light, and one photo corner. If you are gifting this Lohri, gold is on many minds in January; our honest guide on <a href="/posts/is-it-right-time-to-purchase-gold.html">whether it is the right time to purchase gold</a> explains the current rate before you buy. And if your January also includes a Delhi outing, see our <a href="/posts/new-year-eve-events-in-delhi.html">Delhi celebration guide</a> for how the city marks winter evenings.</p>
<blockquote>Lohri's real offering is not til or rewri — it is everyone you love standing in one warm circle.</blockquote>
<h2>Lohri, Makar Sankranti and Maghi: how they connect</h2>
<p>Think of it as one turning point with three names. Lohri is the bonfire evening; the next morning is Maghi in Punjab and Makar Sankranti across India, when the Sun's entry into Makara is observed with snan, daan, til sweets and, in many regions, kites. In 2027 that morning is Friday, 15 January. The same solar turning is Pongal in Tamil Nadu and Uttarayan in Gujarat. Lohri also closes Kharmas, the inauspicious month for weddings, so the wedding season reopens right after — one more reason January calendars fill up fast.</p>
<h2>Frequently asked questions</h2>
<h3>Is Lohri on 13 or 14 January 2027?</h3>
<p>By the panchang, Lohri 2027 in India is the evening of Thursday, 14 January 2027, because Makar Sankranti is observed on Friday, 15 January. The Punjab government holiday list and the Nanakshahi calendar keep the customary Wednesday, 13 January, so both dates are genuinely in use — follow your family and local tradition.</p>
<h3>Why is Lohri 2027 not on 13 January like most years?</h3>
<p>Lohri is always the evening before Makar Sankranti, and Sankranti follows the Sun entering Makara rashi. In 2027 that moment is about 9:10 to 9:14 PM IST on 14 January, after sunset, so the Sankranti observance moves to 15 January and Lohri moves to the evening of 14 January.</p>
<h3>When is Makar Sankranti 2027?</h3>
<p>Makar Sankranti is observed on Friday, 15 January 2027 in India, because the Sun enters Makara late on the night of 14 January. The snan, daan and punya kaal are kept the next morning.</p>
<h3>What time should the Lohri bonfire be lit in 2027?</h3>
<p>After sunset in your city on 14 January 2027 — around 5:45 PM in Delhi, 5:43 PM in Chandigarh and 5:48 PM in Amritsar, as listed by panchang sources. Families usually gather between 6 and 8 PM.</p>
<h3>Is Lohri a government holiday in 2027?</h3>
<p>Punjab's 2027 holiday list keeps Lohri on Wednesday, 13 January as a restricted holiday, even though the panchang date is 14 January. Check your state and office holiday list before planning leave.</p>
<h3>What is offered in the Lohri fire?</h3>
<p>Til (sesame), gur (jaggery), rewri, peanuts, popcorn, makhana and sugarcane pieces are offered while circling the fire, with prayers for prosperity, a good harvest and warmth through the rest of winter.</p>
<h3>Why is Lohri celebrated?</h3>
<p>Lohri marks the end of the coldest part of winter and the ripening of rabi crops such as wheat and sugarcane. It is the eve of Maghi (Makar Sankranti), celebrated above all in Punjab, Haryana, Himachal Pradesh, Jammu and Delhi, and by Punjabi families everywhere.</p>
<h3>How can we celebrate Lohri at home in a flat?</h3>
<p>Use the society courtyard or terrace with permission, a small controlled fire in a metal drum or angeethi, or a symbolic diya-and-candle circle indoors. Add til-gur sweets, rewri, peanuts, dhol or Lohri songs, and warm drinks — and keep fire safety first.</p>
<h3>What should we wear on Lohri?</h3>
<p>Bright winter ethnic wear: salwar suits, phulkari dupattas, kurtas with Nehru jackets or shawls, and warm layers for the cold evening. New brides and babies celebrating their first Lohri are traditionally dressed up and blessed.</p>
<p>Questions about this guide, or a Lohri story from your home? Write to us through our <a href="/contact.html">contact page</a> — and read more about who we are on our <a href="/about.html">about page</a>. Happy Lohri from all of us at Vianjali.</p>
<p><small>Sources checked 31 December 2026: panchang listings for Lohri 2027 (Drik Panchang dates as reported for New Delhi and Amritsar; MyPanchang city pages; Ask Astro and Shrimad Astro Lohri 2027 explainers). Sankranti moment and sunset times vary slightly by city and calculation; confirm with your local panchang.</small></p>
"""}
]

ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Vianjali Lifestyle Co.",
       "url": "https://vianjali.in/", "logo": f"{SITE}/assets/img/logo.png",
       "email": "admin@vianjali.in",
       "sameAs": ["https://www.instagram.com/vianjali_co/", "https://products.vianjali.in/"]}
PERSON = {"@type": "Person", "@id": f"{SITE}/author/vivek-kumar.html#person", "name": "Vivek Kumar",
          "jobTitle": "Founder, Vianjali Lifestyle Co.", "url": f"{SITE}/author/vivek-kumar.html",
          "worksFor": {"@id": f"{SITE}/#org"}}

def head(title, desc, url, img=None, ld=None, typ="website", noindex=False):
    img = img or f"{SITE}/assets/img/trio-1200.jpg"
    if len(desc)>155: desc=desc[:152].rsplit(' ',1)[0]+'…'
    robots="noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="en-IN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#33473a">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="Vianjali Reads">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta property="og:image:alt" content="{html.escape(title)}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon.ico"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://reads.vianjali.in">
<link rel="alternate" type="application/rss+xml" title="Vianjali Reads" href="{SITE}/feed.xml">
<style>{CSS}</style>
{lds}</head><body>
<a class="skip" href="#main">Skip to content</a>"""

HEADER = """<header><div class="wrap nav">
<a class="brand" href="/" aria-label="Vianjali Reads home"><img src="/assets/img/logo.png" alt="Vianjali logo" width="46" height="46">
<span class="wordmark"><b>VIANJALI <em>Reads</em></b><span>Lifestyle • Wellness • Home</span></span></a>
<nav class="main" aria-label="Main"><a href="/">Home</a><a href="/about.html">About</a><a href="/editorial-policy.html">Editorial</a><a href="/contact.html">Contact</a><a class="shop" href="https://products.vianjali.in/">Shop</a></nav>
</div></header>"""

COOKIE = """<div class="cookie" id="cookie-notice" role="region" aria-label="Cookie notice"><p>We use cookies to run this site and, if advertising is enabled, Google and its partners may use cookies to serve and measure ads. Read our <a href="/privacy-policy.html">Privacy Policy</a>.</p><button type="button" onclick="document.getElementById('cookie-notice').remove();try{localStorage.setItem('vr-cookie-ok','1')}catch(e){}">Got it</button></div><script>try{if(localStorage.getItem('vr-cookie-ok'))document.getElementById('cookie-notice').remove()}catch(e){}</script>"""

FOOTER = COOKIE + """<footer><div class="wrap"><div class="cols">
<div><div class="fbrand"><img src="/assets/img/logo.png" alt="Vianjali logo" width="48" height="48">
<span><b>VIANJALI <em>Reads</em></b><span>Lifestyle • Wellness • Home</span></span></div>
<p>Stories and practical guides for calmer Indian homes — fragrance, light, styling and small everyday rituals, from Vianjali Lifestyle Co., New Delhi.</p></div>
<div><h3>Explore</h3><ul><li><a href="/">Home</a></li><li><a href="/about.html">About</a></li>
<li><a href="/author/vivek-kumar.html">Author</a></li><li><a href="/contact.html">Contact</a></li>
<li><a href="/feed.xml">RSS feed</a></li></ul></div>
<div><h3>Policies</h3><ul><li><a href="/privacy-policy.html">Privacy Policy</a></li>
<li><a href="/terms.html">Terms of Use</a></li><li><a href="/disclaimer.html">Disclaimer</a></li>
<li><a href="/editorial-policy.html">Editorial Policy</a></li></ul></div>
<div><h3>Visit &amp; contact</h3><ul>
<li><a href="https://products.vianjali.in/">Shop — products.vianjali.in</a></li>
<li><a href="https://vianjali.in/">vianjali.in</a></li>
<li>Email: <a href="mailto:admin@vianjali.in">admin@vianjali.in</a></li>
<li>WhatsApp: <a href="https://wa.me/917808816874">7808816874</a></li>
<li>Instagram: <a href="https://www.instagram.com/vianjali_co/">@vianjali_co</a></li></ul></div>
</div><div class="bottom"><span>© 2026 Vianjali Lifestyle Co. All rights reserved.</span>
<span>Made with care in New Delhi, India</span></div></div></footer></body></html>"""

def write(path, content):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)

def render_post(post):
    """Article template kept ready for future posts."""
    date = post.get('date', DATE); datestr = post.get('datestr', '31 December 2026')
    url = f"{SITE}/posts/{post['slug']}.html"; img = f"{SITE}/assets/img/{post['img']}-1200.jpg"
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": post['title'],
           "description": post['desc'], "image": [img], "datePublished": date, "dateModified": date,
           "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
           "articleSection": post['cat'], "inLanguage": "en-IN", "keywords": post.get('keywords',''), "wordCount": len(post['body'].split())},
          ({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in post["faq"]]} if post.get("faq") else {"@context": "https://schema.org", "@type": "WebPage", "name": post["title"]}),
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
           {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
           {"@type": "ListItem", "position": 2, "name": post['cat'], "item": SITE + "/"},
           {"@type": "ListItem", "position": 3, "name": post['title'], "item": url}]}]
    shop = ""
    if post.get('shop'):
        shop = f"""<div class="shop"><p><strong>Our product:</strong> {post['shop']} This is a Vianjali product mentioned in our own article — see our <a href="/disclaimer.html">Disclaimer</a>.</p>
<p><a class="btn" href="https://products.vianjali.in/">Shop at products.vianjali.in</a></p>
<p>Order help on WhatsApp: <a href="https://wa.me/917808816874">7808816874</a></p></div>"""
    progress = """<div class="progress" id="progress" aria-hidden="true"></div>
<script>addEventListener('scroll',function(){var h=document.documentElement;var m=h.scrollHeight-h.clientHeight;document.getElementById('progress').style.width=(m>0?h.scrollTop/m*100:0)+'%'},{passive:true})</script>"""
    body = f"""{head((post['title'].split(':')[0].split('?')[0][:62].strip() + ' | Vianjali Reads'), post['desc'], url, img, ld, 'article')}{progress}{HEADER}
<main id="main"><article class="reading">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › {post['cat']}</nav>
<p class="kicker" style="margin-top:18px">{post['cat']}</p><h1>{post['title']}</h1>
<div class="byline"><img src="/assets/img/logo.png" alt="Vivek Kumar, Vianjali Reads author" width="44" height="44">
<p class="meta" style="margin:0">By <a href="/author/vivek-kumar.html">Vivek Kumar</a>, Founder, Vianjali Lifestyle Co.<br><time datetime="{date}">{datestr}</time></p></div>
<figure><img src="/assets/img/{post['img']}-1200.jpg" alt="{html.escape(post.get('alt', post['title']))}" width="1200" height="675" fetchpriority="high"><figcaption>{html.escape(post.get('caption','Vianjali — Lifestyle • Wellness • Home'))}</figcaption></figure>
<div class="prose">{post['body']}</div>
{shop}
<h2>Related stories</h2><ul>{''.join(f'<li><a href="/posts/{q["slug"]}.html">{q["title"]}</a></li>' for q in [x for x in POSTS if x["slug"]!=post["slug"]][:3])}</ul><p>More from Vianjali Reads: <a href="/">all stories</a> · <a href="/contact.html">contact us</a> · <a href="https://vianjali.in/">vianjali.in</a></p>
</article></main>{FOOTER}"""
    write(f"posts/{post['slug']}.html", body)


# --- Poster size enforcement: every cover exactly 1200x675, card 600x338 ---
def enforce_poster_sizes():
    try:
        from PIL import Image
    except ImportError:
        print("WARN: Pillow missing, poster size check skipped"); return
    for post in POSTS:
        cover = os.path.join(ROOT, "assets/img", f"{post['img']}-1200.jpg")
        if not os.path.exists(cover):
            raise SystemExit(f"Missing cover {cover} (must be 1200x675)")
        im = Image.open(cover).convert("RGB")
        if im.size != (1200, 675):
            # center-crop to 16:9 then resize to exactly 1200x675
            w,h = im.size; target = 16/9
            if w/h > target:
                nw = int(h*target); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
            else:
                nh = int(w/target); y=(h-nh)//2; im=im.crop((0,y,w,y+nh))
            im = im.resize((1200,675), Image.LANCZOS); im.save(cover, quality=88)
            print(f"Resized cover {cover} -> 1200x675")
        if os.path.getsize(cover)>180000:
            Image.open(cover).convert("RGB").save(cover, quality=78, optimize=True, progressive=True)
        card = os.path.join(ROOT, "assets/img", f"{post['img']}-600.jpg")
        Image.open(cover).convert("RGB").resize((600,338), Image.LANCZOS).save(card, quality=85)
    # also normalize every other -1200/-600 pair in assets
    for f in glob.glob(os.path.join(ROOT,"assets/img/*-1200.jpg")):
        im=Image.open(f).convert("RGB")
        if im.size!=(1200,675):
            w,h=im.size; t=16/9
            if w/h>t:
                nw=int(h*t); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
            else:
                nh=int(w/t); y=(h-nh)//2; im=im.crop((0,y,w,y+nh))
            im.resize((1200,675),Image.LANCZOS).save(f,quality=88)
        im.resize((600,338),Image.LANCZOS).save(f.replace("-1200.jpg","-600.jpg"),quality=85)
enforce_poster_sizes()

# clean previously published posts, then render current POSTS (none for now)
for f in glob.glob(os.path.join(ROOT, "posts", "*.html")):
    os.remove(f)
for post in POSTS:
    render_post(post)

# home
if POSTS:
    cards = "".join(f"""<div class="card"><a href="/posts/{p['slug']}.html"><img src="/assets/img/{p['img']}-600.jpg" alt="{html.escape(p['title'])}" width="600" height="338" loading="lazy"><div class="pad"><p class="kicker">{p['cat']}</p><h2>{p['title']}</h2><p>{p['desc']}</p><p class="meta">Vivek Kumar · {p.get('datestr','')}</p></div></a></div>""" for p in POSTS)
    listing = f'<section class="wrap section"><div class="grid">{cards}</div></section>'
else:
    listing = """<section class="wrap section"><div class="empty">
<p class="kicker">The journal</p><h2>Stories coming soon</h2>
<p>We are writing our first pieces slowly and properly — home fragrance, candle care, styling small Indian homes, gifting and quiet rituals. No filler, nothing rushed.</p>
<ul class="chips"><li>Home styling</li><li>Fragrance</li><li>Candle care</li><li>Rituals</li><li>Gifting</li><li>Wellness</li></ul>
<p>Until then, explore the collection the stories are about.</p>
<p><a class="btn" href="https://products.vianjali.in/">Shop Vianjali</a><a class="btn ghost" href="/about.html">About us</a></p>
</div></section>"""

ld = [{"@context": "https://schema.org", "@type": "WebSite", "@id": f"{SITE}/#website",
       "name": "Vianjali Reads", "url": SITE + "/", "publisher": ORG, "inLanguage": "en-IN"},
      {"@context": "https://schema.org", "@type": "Blog", "name": "Vianjali Reads",
       "url": SITE + "/", "publisher": ORG, "author": PERSON}]
write("index.html", f"""{head('Vianjali Reads — Stories for a Calmer Home', 'Vianjali Reads: stories and practical guides on Indian home styling, candle care, home fragrance, gifting and wellness rituals from Vianjali Lifestyle Co.', SITE + '/', None, ld)}{HEADER}
<main id="main"><section class="masthead"><div class="rule" aria-hidden="true"></div>
<p class="kicker">Vianjali Reads · The Journal</p>
<h1>Stories for a <em>calmer</em>, more beautiful home</h1>
<p class="lede">Fragrance, light, styling and small rituals — written slowly, for Indian homes, by the people behind Vianjali.</p></section>
{listing}</main>{FOOTER}""")

pages = {
"about.html": ("About Vianjali Reads", "About Vianjali Reads, the lifestyle, wellness and home journal of Vianjali Lifestyle Co., founded by Vivek Kumar in New Delhi.",
"<p class='kicker'>About</p><h1>About Vianjali Reads</h1><div class='prose'><p>Vianjali Reads is the journal of <strong>Vianjali Lifestyle Co.</strong>, a lifestyle, wellness and home brand from New Delhi, India. We write practical, honest guides on home fragrance, candle care, styling small Indian homes, gifting, and everyday rituals.</p><blockquote>A home does not need more things. It needs light, scent, and one corner that feels intentional.</blockquote><p>Our products — floral candles, home decor and wellness essentials — are available at <a href='https://products.vianjali.in/'>products.vianjali.in</a>, with free delivery on orders of ₹999 and above and cash on delivery available.</p><p>Founded by <a href='/author/vivek-kumar.html'>Vivek Kumar</a>. Contact: <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a> · WhatsApp <a href='https://wa.me/917808816874'>7808816874</a>.</p></div>"),
"contact.html": ("Contact Vianjali Reads", "Contact Vianjali Lifestyle Co. — email admin@vianjali.in, WhatsApp 7808816874, Instagram @vianjali_co.",
"<p class='kicker'>Contact</p><h1>Write to us</h1><div class='prose'><p>We read every message — story ideas, corrections, orders and collaborations alike.</p><ul><li>Email: <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a></li><li>WhatsApp: <a href='https://wa.me/917808816874'>7808816874</a></li><li>Instagram: <a href='https://www.instagram.com/vianjali_co/'>@vianjali_co</a></li><li>Shop: <a href='https://products.vianjali.in/'>products.vianjali.in</a></li></ul><p>Vianjali Lifestyle Co., New Delhi, India.</p></div>"),
"editorial-policy.html": ("Editorial Policy — Vianjali Reads", "How Vianjali Reads writes, reviews and corrects articles, and how product mentions and prices are handled.",
"<p class='kicker'>Editorial</p><h1>Editorial Policy</h1><div class='prose'><p>Vianjali Reads publishes original articles written for Indian homes. We do not copy content from other publications, and we do not invent ratings, reviews, or health claims.</p><h2>Product mentions</h2><p>Articles may mention Vianjali products with their current prices from <a href='https://products.vianjali.in/'>products.vianjali.in</a>. Prices can change; the store page is the final reference. Where a link is commercial, the article makes that clear in context.</p><h2>Corrections</h2><p>If you spot an error, email <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a> and we will review and correct it promptly, updating the article date.</p><h2>Authorship</h2><p>Articles are published under named authors. Our founder and primary author is <a href='/author/vivek-kumar.html'>Vivek Kumar</a>.</p></div>"),
"author/vivek-kumar.html": ("Vivek Kumar — Founder, Vianjali Lifestyle Co.", "Vivek Kumar is the founder of Vianjali Lifestyle Co., a lifestyle, wellness and home brand from New Delhi, and the primary author of Vianjali Reads.",
"<p class='kicker'>Author</p><h1>Vivek Kumar</h1><p class='meta'>Founder, Vianjali Lifestyle Co. · New Delhi, India</p><div class='prose'><p>Vivek Kumar founded Vianjali, a lifestyle, wellness and home brand making floral candles, home decor and wellness essentials for Indian homes. On Vianjali Reads he writes about home fragrance, candle care, styling, and gifting — the same details that go into Vianjali products.</p><p>Contact: <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a> · <a href='https://www.instagram.com/vianjali_co/'>@vianjali_co</a> · <a href='https://products.vianjali.in/'>Shop Vianjali</a></p></div>"),
"privacy-policy.html": ("Privacy Policy — Vianjali Reads", "Privacy Policy for Vianjali Reads: cookies, Google AdSense and third-party advertising cookies, personalised ads opt-out, data use, and contact.",
"""<p class='kicker'>Privacy</p><h1>Privacy Policy</h1><p class='meta'>Last updated: 31 December 2026</p><div class='prose'>
<p>Vianjali Reads (reads.vianjali.in) is published by Vianjali Lifestyle Co., New Delhi, India. This policy explains what information is collected when you visit this website and how it is used.</p>
<h2>Cookies and similar technologies</h2><p>This website uses cookies and similar technologies to operate the site, remember preferences (such as dismissing the cookie notice), and understand how visitors use our pages. You can control or delete cookies in your browser settings at any time.</p>
<h2>Advertising and Google AdSense</h2><p>Third-party vendors, including Google, use cookies to serve ads on this website based on a user's prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet. Third parties may place and read cookies on your browser, or use web beacons to collect information, as a result of ad serving on this website; this can include your IP address, browser and device information, and pages visited.</p>
<p>You may opt out of personalised advertising by visiting <a href='https://www.google.com/settings/ads' rel='noopener'>Google Ads Settings</a>. You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href='https://www.aboutads.info/choices/' rel='noopener'>aboutads.info</a>. Learn more about <a href='https://policies.google.com/technologies/partner-sites' rel='noopener'>how Google uses data when you use our partners' sites or apps</a>.</p>
<h2>Information you give us</h2><p>If you email us or message us on WhatsApp, we receive the details you choose to share (such as your name, email address, or order questions) and use them only to reply and to fulfil orders you place through our store. We do not sell your personal information.</p>
<h2>Analytics and logs</h2><p>Like most websites, our hosting and analytics tools may record standard log data such as IP address, browser type, referring page, and time of visit, used in aggregate to keep the site secure and improve content.</p>
<h2>External links</h2><p>Articles link to our store (products.vianjali.in), our main site (vianjali.in), and occasionally to other websites. Those sites have their own privacy policies; we are not responsible for their practices.</p>
<h2>Children</h2><p>This website is intended for a general adult audience and is not directed at children under 13.</p>
<h2>Your choices and contact</h2><p>You may request access to, correction of, or deletion of personal information you have shared with us by emailing <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a>. We may update this policy from time to time; the date above shows the latest version.</p></div>"""),
"terms.html": ("Terms of Use — Vianjali Reads", "Terms of use for Vianjali Reads, the lifestyle, wellness and home journal of Vianjali Lifestyle Co.",
"""<p class='kicker'>Terms</p><h1>Terms of Use</h1><p class='meta'>Last updated: 31 December 2026</p><div class='prose'>
<p>By using Vianjali Reads (reads.vianjali.in), published by Vianjali Lifestyle Co., New Delhi, India, you agree to these terms.</p>
<h2>Content</h2><p>Articles are original content provided for general information about home styling, fragrance, and everyday rituals. They are not medical, health, or professional advice. Always follow candle and diya safety guidance, keep flames away from children, pets, and flammable materials, and never leave a lit candle or diya unattended.</p>
<h2>Intellectual property</h2><p>Text, images, and branding on this site belong to Vianjali Lifestyle Co. unless stated otherwise. You may share links to our articles; please do not republish full articles or images without written permission.</p>
<h2>Products and prices</h2><p>Product names and prices mentioned in articles refer to our store at <a href='https://products.vianjali.in/'>products.vianjali.in</a> and may change. The store page, including delivery and cash-on-delivery terms shown there, is the final reference for any order.</p>
<h2>Advertising</h2><p>This site may display third-party advertising, clearly presented as advertising. We do not control the content of third-party ads and are not responsible for products or services offered by advertisers. See our <a href='/privacy-policy.html'>Privacy Policy</a> for how advertising cookies work and how to opt out of personalised ads.</p>
<h2>Liability</h2><p>We work to keep information accurate and the site available, but we do not guarantee either. To the extent permitted by law, Vianjali Lifestyle Co. is not liable for loss arising from use of this website.</p>
<h2>Contact</h2><p>Questions about these terms: <a href='mailto:admin@vianjali.in'>admin@vianjali.in</a> · WhatsApp <a href='https://wa.me/917808816874'>7808816874</a>.</p></div>"""),
"disclaimer.html": ("Disclaimer — Vianjali Reads", "Disclaimer and disclosure for Vianjali Reads: product mentions, affiliate disclosure, prices, and advertising.",
"""<p class='kicker'>Disclosure</p><h1>Disclaimer &amp; Disclosure</h1><p class='meta'>Last updated: 31 December 2026</p><div class='prose'>
<h2>Our own products</h2><p>Vianjali Reads is published by Vianjali Lifestyle Co. Articles may mention and link to our own products sold at <a href='https://products.vianjali.in/'>products.vianjali.in</a>. Those mentions are clearly presented as our products, with current prices; prices and availability can change and the store page is the final reference.</p>
<h2>Affiliate disclosure</h2><p>Our main website, <a href='https://vianjali.in/'>vianjali.in</a>, may contain affiliate links to third-party retailers, meaning we may earn a commission if you buy through those links, at no extra cost to you. Affiliate relationships never change the price you pay, and we aim to recommend only products we genuinely believe are useful.</p>
<h2>Advertising</h2><p>This blog may display third-party advertisements (for example through Google AdSense), labelled as advertising where a label is used. Advertisers do not influence our editorial content, and we never ask readers to interact with ads. See our <a href='/privacy-policy.html'>Privacy Policy</a> for cookie and personalised-ads opt-out details.</p>
<h2>General information</h2><p>Content here is general information, not medical or professional advice. Fragrance and wellness experiences vary by person; discontinue use of any scented product that causes discomfort, and follow all flame-safety guidance in our articles.</p>
<h2>Contact</h2><p><a href='mailto:admin@vianjali.in'>admin@vianjali.in</a> · WhatsApp <a href='https://wa.me/917808816874'>7808816874</a></p></div>"""),
}

for path, (t, d, b) in pages.items():
    url = f"{SITE}/{path}"
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": t, "description": d, "url": url, "publisher": ORG}]
    if "author" in path:
        ld.append({"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": PERSON})
    write(path, f"{head(t + ' | Vianjali Reads', d, url, None, ld)}{HEADER}<main id=\"main\"><article class=\"reading\">{b}</article></main>{FOOTER}")

write("404.html", f"{head('Page not found | Vianjali Reads', 'This page could not be found on Vianjali Reads.', SITE + '/404.html', noindex=True)}{HEADER}<main id=\"main\"><article class=\"reading\" style=\"text-align:center\"><p class='kicker'>404</p><h1>This page has wandered off</h1><p>Try the <a href='/'>homepage</a>, or shop at <a href='https://products.vianjali.in/'>products.vianjali.in</a>.</p></article></main>{FOOTER}")
write("CNAME", "reads.vianjali.in\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/news-sitemap.xml\n")
urls = [SITE + "/"] + [f"{SITE}/posts/{p['slug']}.html" for p in POSTS] + [f"{SITE}/{p}" for p in pages]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' +
      f"<url><loc>{SITE}/</loc><lastmod>{DATE}</lastmod></url>\n" + "".join(f"<url><loc>{SITE}/posts/{q['slug']}.html</loc><lastmod>{q.get('date',DATE)}</lastmod><image:image><image:loc>{SITE}/assets/img/{q['img']}-1200.jpg</image:loc><image:title>{html.escape(q['title'])}</image:title></image:image></url>\n" for q in POSTS) + "".join(f"<url><loc>{SITE}/{q}</loc><lastmod>{DATE}</lastmod></url>\n" for q in pages) + "</urlset>\n")
write("news-sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' +
      "".join(f"""<url><loc>{SITE}/posts/{p['slug']}.html</loc><news:news><news:publication><news:name>Vianjali Reads</news:name><news:language>en</news:language></news:publication><news:publication_date>{p.get('date', DATE)}</news:publication_date><news:title>{html.escape(p['title'])}</news:title></news:news></url>\n""" for p in POSTS) + "</urlset>\n")
from datetime import date as _date
def _pubdate(p):
    y,m,d = map(int, p.get('date', DATE).split('-'))
    return _date(y,m,d).strftime('%a, %d %b %Y') + ' 09:00:00 +0530'
items = "".join(f"""<item><title>{html.escape(p['title'])}</title><link>{SITE}/posts/{p['slug']}.html</link><guid>{SITE}/posts/{p['slug']}.html</guid><pubDate>{_pubdate(p)}</pubDate><author>admin@vianjali.in (Vivek Kumar)</author><description>{html.escape(p['desc'])}</description></item>\n""" for p in POSTS)
write("feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Vianjali Reads</title><link>{SITE}/</link><description>Lifestyle, wellness and home stories from Vianjali Lifestyle Co. </description><language>en-IN</language>
{items}</channel></rss>
""")
write("README.md", "# Vianjali Reads\n\nReading-first journal for Vianjali Lifestyle Co. — https://reads.vianjali.in/\n\nStatic, lightweight HTML (inline CSS, no frameworks). No posts published yet — homepage shows a 'Stories coming soon' state. Add a post by appending a dict to `POSTS` in `build.py` (slug, img, cat, title, desc, body, shop, date, datestr) and re-running `python3 build.py`; cards, sitemap, news-sitemap and feed update automatically.\n\nDeploy: GitHub Pages (main branch, root) with custom domain reads.vianjali.in; Cloudflare CNAME `reads` -> `vianjali.github.io` (DNS only).\n")
print("built", len(POSTS), "posts")
