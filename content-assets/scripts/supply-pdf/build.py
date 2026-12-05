# Is Abu Dhabi Overbuilding? - the SUPPLY lead document. Source of truth for the PDF. Content agent, 5 Dec 2026.
C='#1FA5C8';G='#C9CED3';K='#111'
def bars(title,sub,rows,maxv,unit='',w=760,lab=250,cap=None):
    h=58+len(rows)*38+8;o=f'<figure><svg viewBox="0 0 {w} {h}" width="100%" font-family="Carlito,Calibri,sans-serif" font-size="13"><text x="0" y="18" font-family="Montserrat" font-weight="700" font-size="14" fill="{K}">{title}</text><text x="0" y="38" fill="#666">{sub}</text>'
    y=58
    for name,v,txt,hi in rows:
        bw=max(2,(w-lab-150)*v/maxv)
        o+=f'<text x="{lab-10}" y="{y+17}" text-anchor="end" fill="{K}">{name}</text><rect x="{lab}" y="{y}" width="{bw:.0f}" height="24" rx="2" fill="{C if hi else G}"/><text x="{lab+bw+8:.0f}" y="{y+17}" font-weight="700" fill="{K}">{txt}</text>'
        y+=38
    o+='</svg>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
    return o
ch1=bars('Home sales, first half of the year','Abu Dhabi nearly tripled. Dubai fell.',[('Abu Dhabi, H1 2025',6.64,'$6.6bn',0),('Abu Dhabi, H1 2026',18.46,'$18.5bn (+178%)',1),('Dubai, H1 2025',71.4,'$71.4bn',0),('Dubai, H1 2026',60.3,'$60.3bn (-16%)',0)],71.4,cap='Cavendish Maxwell, Abu Dhabi and Dubai residential market reports, H1 2026. AED converted at 3.6725 to the dollar')
ch2=bars('People arriving against homes planned','If arrivals hold at the 2024 pace for 2027-2030, at 4 people a home',[('People arriving, 2027-2030',1153600,'1.15 million',1),('Room in 71,000 homes (ADREC)',284000,'284,000',0),('Room in 53,000 homes (Cavendish)',212000,'212,000',0),('Room in 36,900 homes (Knight Frank)',147600,'147,600',0)],1153600,cap='My arithmetic from the sources below. 288,400 arrivals a year is the 2024 figure, the latest published')
S=[('Sales, Abu Dhabi','Cavendish Maxwell, Abu Dhabi Residential Market Report H1 2026, via TradeArabia, 26 August 2026','https://tradearabia.com/News/466962/Abu-Dhabi-residential-sales-value-soars-178_Percent-to-%2418.46bn-in-H1'),
('Sales, Dubai','Cavendish Maxwell, Dubai Residential Market Report H1 2026, via Zawya, July 2026','https://www.zawya.com/en/business/real-estate/dubai-residential-sector-records-60bln-sales-in-h1-june-signals-sharp-recovery-hov2ku02'),
('Hudayriyat Golf Estates','Modon press release, 7 July 2026: more than AED 13 billion in sales within days of launch','https://www.modon.com/media-centre/details/2026/07/07/modon\'s-hudayriyat-golf-estates-sets-uae-record-with-more-than-aed-13-billion-in-sales-within-days-of-launch'),
('Homes under construction','Knight Frank, Abu Dhabi Residential and Office Market Review, 22 July 2026: about 36,900 units under construction for 2026-2030','https://www.knightfrank.ae/newsroom/article/2026/7/abu-dhabi-residential-and-office-market-review'),
('Homes due by end of 2028','Cavendish Maxwell H1 2026 (as above): 5,700 delivered in H1 2026, 10,500 more due in 2026, more than 53,000 by the end of 2028',None),
('Homes projected by 2030','Abu Dhabi Real Estate Centre (ADREC), H1 2026 market report, via Gulf News, 19 August 2026: about 409,000 homes today, 71,000 more projected by 2030, peak of about 21,800 in 2028','https://gulfnews.com/business/property/abu-dhabi-to-add-71000-homes-by-2030-with-biggest-delivery-wave-in-2028-1.500645274'),
('Population','Statistics Centre Abu Dhabi, 30 June 2025: 4,135,985 people at the end of 2024, up 7.5% from a revised 3,847,585','https://scad.gov.ae/w/abu-dhabi-population-in-2024-grows-7-5-to-reach-4-14m'),
('Currency','$1 = 3.6725 dirhams',None)]
src=''.join(f'<li><b>{a}:</b> '+(f'<a href="{u}">{b}</a>' if u else b)+'</li>' for a,b,u in S)
html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Is Abu Dhabi Overbuilding?</title><style>
@font-face{{font-family:Montserrat;src:url(../../../design-system/fonts/Montserrat.ttf);font-weight:100 900}}
@page{{size:210mm 297mm;margin:20mm 22mm 22mm}}@page cover{{margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}
body{{font-family:Carlito,Calibri,sans-serif;font-size:11pt;line-height:1.5;color:#111}}
.cover{{page:cover;width:210mm;height:297mm;page-break-after:always;overflow:hidden;position:relative;background:#05080c;font-family:Montserrat;color:#fff}}
.g1{{position:absolute;left:-50mm;top:-35mm;width:190mm;height:150mm;background:radial-gradient(ellipse at center,rgba(56,216,248,.22) 0%,rgba(56,216,248,0) 60%)}}
.g2{{position:absolute;right:-60mm;bottom:-45mm;width:200mm;height:170mm;background:radial-gradient(ellipse at center,rgba(56,216,248,.16) 0%,rgba(0,0,0,0) 60%)}}
.bt{{position:absolute;left:0;right:0;top:0;height:1mm;background:linear-gradient(90deg,#38D8F8,rgba(56,216,248,0))}}.bb{{position:absolute;left:0;right:0;bottom:0;height:1mm;background:linear-gradient(270deg,#F8B048,rgba(248,176,72,0))}}
.top{{position:absolute;left:15mm;top:15mm;font-weight:800;font-size:9.5pt;letter-spacing:.3em;text-transform:uppercase;color:#38D8F8}}.top span{{color:#9aa4ad;margin-left:4mm}}
.ti{{position:absolute;left:15mm;top:48mm;right:15mm}}.h{{font-weight:800;text-transform:uppercase;font-size:53pt;line-height:.98;letter-spacing:.015em}}.h .g{{color:#F8B048}}.h .c{{color:#38D8F8}}
.sub{{margin-top:8mm;font-weight:800;text-transform:uppercase;font-size:21pt;line-height:1.14;letter-spacing:.02em;max-width:150mm}}
.nums{{position:absolute;left:15mm;top:172mm;right:15mm;display:flex;gap:9mm}}.n b{{display:block;font-weight:800;font-size:27pt;color:#38D8F8;line-height:1.1}}.n:nth-child(2) b{{color:#F8B048}}.n span{{display:block;font-weight:700;font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase;color:#cfd6dc;margin-top:1.5mm;line-height:1.35}}
.by{{position:absolute;left:15mm;bottom:20mm;font-weight:800;font-size:11pt;letter-spacing:.22em;text-transform:uppercase}}.by small{{display:block;font-weight:600;font-size:8pt;letter-spacing:.28em;color:#9aa4ad;margin-top:2mm}}
h1{{font-family:Montserrat;font-weight:800;font-size:22pt;line-height:1.15;margin:0 0 2mm}}
.byl{{font-size:10pt;color:#666;margin:0 0 8mm;padding-bottom:4mm;border-bottom:2px solid #111}}
h2{{font-family:Montserrat;font-weight:700;font-size:14pt;margin:9mm 0 3mm;page-break-after:avoid}}
p{{margin:0 0 3.2mm}}ul{{margin:0 0 3.5mm 5mm;padding:0}}li{{margin:0 0 1.6mm}}
table{{width:100%;border-collapse:collapse;margin:2mm 0 5mm;font-size:10.5pt;page-break-inside:avoid}}
th{{text-align:left;font-family:Montserrat;font-weight:700;font-size:9pt;padding:2mm 2mm 2mm 0;border-bottom:1.5px solid #111}}td{{padding:2mm 2mm 2mm 0;border-bottom:1px solid #d9dde2;vertical-align:top}}
td.r,th.r{{text-align:right;padding-right:0}}
figure{{margin:3mm 0 6mm;page-break-inside:avoid}}figure svg{{display:block}}figcaption{{font-size:9pt;color:#666;margin-top:1.5mm}}
.box{{border-left:3px solid {C};background:#f3f8fa;padding:3.5mm 5mm;margin:2mm 0 5mm;page-break-inside:avoid}}.box p:last-child{{margin:0}}
ul.src{{font-size:9.5pt}}a{{color:#0b6f8a}}
.cta{{margin-top:8mm;padding-top:4mm;border-top:2px solid #111;font-family:Montserrat;font-weight:700;font-size:11pt}}.cta span{{display:block;font-family:Carlito,Calibri,sans-serif;font-weight:400;font-size:10.5pt;color:#444;margin-top:1mm}}
</style></head><body>
<div class="cover"><div class="g1"></div><div class="g2"></div><div class="bt"></div>
<div class="top">Report<span>Abu Dhabi real estate · December 2026</span></div>
<div class="ti"><div class="h">Is <span class="c">Abu Dhabi</span><br><span class="g">over</span>building?</div><div class="sub">The data behind the reel, with every source</div></div>
<div class="nums"><div class="n"><b>+178%</b><span>Home sales,<br>first half of 2026</span></div><div class="n"><b>288,400</b><span>New residents<br>in 2024</span></div><div class="n"><b>37-71K</b><span>Homes due<br>by 2030</span></div></div>
<div class="by">Calum MacLeod<small>@calumlmacleod</small></div><div class="bb"></div></div>
<h1>Is Abu Dhabi Overbuilding? The Data Behind The Reel</h1>
<div class="byl">Calum MacLeod · 5 December 2026 · all figures in US dollars, indicative</div>
<h2>Why I wrote this</h2>
<p>I said in a reel that Abu Dhabi is not building enough homes for the people arriving. Some of you asked for the numbers, so here they are, with a source for every one.</p>
<p>I've kept in the parts that don't flatter my argument, including two lines from the reel that I'd now say more carefully. I own an off-plan apartment on Reem Island, so I have a stake in this. Judge the numbers, not me.</p>
<h2>Why it looks like overbuilding</h2>
<p>Home sales in Abu Dhabi reached $18.5 billion in the first half of 2026, up 178% on the first half of 2025. The number of sales roughly doubled to 15,500, and 83% of them were off-plan.</p>
<p>Dubai went the other way: $71.4 billion down to $60.3 billion, a fall of 16%. A year ago Dubai sold almost 11 times as much as Abu Dhabi. In the first half of 2026 it was just over 3 times.</p>
{ch1}
<p>The single biggest launch was Hudayriyat Golf Estates. Modon reported more than $3.5 billion in sales within days, a record for a residential project in the UAE.</p>
<p>Numbers like that are what a bubble looks like from the outside. So the question is whether there are people to live in what's being sold.</p>
<h2 style="page-break-before:always;margin-top:0">What is actually being built</h2>
<p>There isn't one number. Three firms count three different things:</p>
<table><tr><th>Who</th><th>What they count</th><th class="r">Homes</th></tr>
<tr><td>Knight Frank, July 2026</td><td>Under construction now, due 2026-2030</td><td class="r">about 36,900</td></tr>
<tr><td>Cavendish Maxwell, August 2026</td><td>Scheduled to hand over by the end of 2028</td><td class="r">more than 53,000</td></tr>
<tr><td>Abu Dhabi Real Estate Centre, August 2026</td><td>Projected new homes by 2030</td><td class="r">about 71,000</td></tr></table>
<div class="box"><p><b>What I said in the reel:</b> 37 thousand properties under construction, due by 2030. That's the Knight Frank figure, and it's the lowest of the three because it only counts what is physically being built today.</p><p>The government's own projection is 71,000. So the fair range is 37,000 to 71,000, and I've run the maths on all three below.</p></div>
<p>For scale, Abu Dhabi has about 409,000 homes today. 71,000 more would be 17% growth in the housing stock over about four and a half years.</p>
<h2>Who is arriving</h2>
<p>Abu Dhabi's population grew from 3,847,585 to 4,135,985 in 2024. That's 288,400 more people in one year, up 7.5%.</p>
<div class="box"><p><b>What I said in the reel:</b> "288 thousand new residents arrived last year." The precise version is 2024. It's the latest official count: the 2025 figure hadn't been published when I wrote this.</p></div>
<h2>The maths</h2>
<p>I've assumed 4 people a home, which is generous to the supply side. On that basis:</p>
<table><tr><th>Count</th><th class="r">Homes</th><th class="r">People housed</th><th class="r">Years of 2024's arrivals covered</th></tr>
<tr><td>Knight Frank</td><td class="r">36,900</td><td class="r">147,600</td><td class="r">0.5</td></tr>
<tr><td>Cavendish Maxwell</td><td class="r">53,000</td><td class="r">212,000</td><td class="r">0.7</td></tr>
<tr><td>Abu Dhabi Real Estate Centre</td><td class="r">71,000</td><td class="r">284,000</td><td class="r">1.0</td></tr></table>
<p>Even the highest count houses about one year of arrivals at the 2024 pace. If that pace held for 2027 to 2030, another 1.15 million people would arrive.</p>
{ch2}
<p>In the reel I said the gap was 8 times. That's right on the Knight Frank count (1.15 million people against room for 147,600). On the government's wider count it's about 4 times. Either way, on these numbers the city is not building more homes than it has people arriving.</p>
<h2>What could prove me wrong</h2>
<ul>
<li><b>Growth could slow.</b> I've stretched one year's figure across four. 7.5% was a fast year, and nobody has published 2025 yet.</li>
<li><b>Not everyone arriving needs a home on the open market.</b> Many workers live in accommodation their employer provides. That shrinks the gap, and I can't tell you by how much.</li>
<li><b>Supply lands in waves.</b> Deliveries are expected to peak at about 21,800 homes in 2028. Knight Frank says around 70% of the apartments under construction complete in 2026 and 2027.</li>
<li><b>It's uneven by island.</b> Yas has about 7,700 homes under construction, more than any other island. Villa prices on Reem fell 22% in the year to June 2026 while apartments there rose 18%.</li>
<li><b>The pipeline grows with every launch.</b> Sales up 178% means more homes are being added to these counts all the time.</li>
<li><b>A sale isn't a resident.</b> 83% of sales were off-plan, and many of those are investors, not people moving in.</li>
</ul>
<h2 style="page-break-before:always;margin-top:0">My view</h2>
<p>Across the city, I don't think Abu Dhabi is overbuilding. The risk is local and it's about timing: which island, and how many homes hand over there in the same year. That matters more to what you buy than the citywide total.</p>
<h2>Sources</h2>
<ul class="src">{src}</ul>
<div class="cta">Want to talk through a specific island or project?<span>WhatsApp +971 55 350 2699 · Instagram @calumlmacleod</span></div>
</body></html>'''
open('report.html','w',encoding='utf-8').write(html)
