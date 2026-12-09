from pathlib import Path
import json, html, re
import xml.etree.ElementTree as ET
from hashlib import sha256
from urllib.parse import quote
D=Path(__file__).parent/'dist'
ORIGIN='https://visionairelab.com'
nav=[('','Home'),('about','About'),('products','Products'),('portfolio','Portfolio'),('contact','Contact Us')]
products=[('Benchtop Fume Hood', 'Fume hoods', 'catalogue-2-1.abbd88df67.jpg', 'An enclosed, mechanically ventilated workspace for handling processes that release vapours, gases, dust and fumes.', 'CAV and VAV airflow configurations; post-installation validation.'), ('Distillation Fume Hood', 'Fume hoods', 'catalogue-2-2.892bd897d5.jpg', 'A fume hood configuration for distillation laboratory requirements.', 'Discuss apparatus dimensions, exhaust requirements and utilities with our team.'), ('Walk-in Fume Hood', 'Fume hoods', 'catalogue-2-0.bfc7553da4.jpg', 'A walk-in configuration for laboratory processes requiring a larger enclosure.', 'Specify equipment footprint and process requirements for a tailored proposal.'), ('Lab Furniture', 'Furniture', 'lab-furniture.f425191aaa.webp', 'Laboratory worktops, base cabinets and storage planned around your equipment and daily workflow.', 'Discuss worktop materials, storage and utility requirements with our team.'), ('Modular Laboratory Furniture', 'Furniture', 'modular-furniture.90a4b5adb7.webp', 'Plan a coordinated laboratory around benches, sinks, storage and integrated services.', 'Floor-mounted and C-frame systems; wall and suspended cabinets; service carriers.'), ('Laboratory Accessories', 'Accessories', 'lab-accessories.6846cd769a.webp', 'Bring the essential utilities of a laboratory together in a considered installation.', 'Gas distribution, utility panels, eyewash stations, safety showers, faucets, sinks and drainage.')]
services=[('Fume Hoods & Exhaust','Hoods, exhaust systems and ducting coordinated around your laboratory processes.'),('Laboratory Furniture','Modular workspaces with integrated accessories and safety cabinets.'),('HVAC Systems','Supply, installation and commissioning for laboratory climate control.'),('Electrical Distribution','Electrical supply and power distribution for laboratory facilities.'),('Cleanroom Partitions','Modular partitions and installation for controlled laboratory environments.'),('Gas Distribution System','Laboratory utilities coordinated with your equipment and layout.'),('Fire And Safety Systems','Fire alarms, access control and building management systems.'),('Office Furniture Systems','Office furniture systems for research and administrative spaces.'),('Building Management System','Integrates all the above services into one coordinated system.')]
def img(name,alt,cls=''):
 return f'<img class="{cls}" src="/assets/{name}" alt="{alt}" loading="lazy" width="1000" height="700">'
def link(label,url,cls='button'):
 return f'<a class="{cls}" href="{url}">{label}</a>'
def intro(k,title,desc):
 return f'<section class="page-intro wrap"><p class="eyebrow">{k}</p><h1>{title}</h1><p class="lead">{desc}</p></section>'
lab_points = [
 ('extraction', 'Local extraction hood', 62, 58, 'An articulated extraction arm can be positioned over a bench task to draw fumes away near their source.', 'Explore fume hoods and exhaust', '/services/#fume-hoods-exhaust'),
 ('benches', 'Laboratory benches', 33, 65, 'The continuous worktop gives instruments and preparation tasks a dedicated surface, with services positioned close to the work.', 'Explore modular laboratory furniture', '/products/#modular-laboratory-furniture'),
 ('storage', 'Underbench storage', 36, 79, 'Cabinets and drawers keep frequently used supplies within reach and clear the work surface.', 'Explore laboratory furniture', '/products/#modular-laboratory-furniture'),
 ('utilities', 'Utility panels', 91, 70, 'Bench-mounted outlets bring equipment connections close to the instruments that need them.', 'Explore laboratory accessories', '/products/#laboratory-accessories'),
]

def item_id(name):
 return '-'.join(re.findall(r'[a-z0-9]+', name.lower()))

def lab_tour():
 hotspots = ''.join(
  f'<button class="lab-pin" type="button" data-point="{key}" aria-label="{name}" aria-controls="lab-{key}" aria-pressed="false" style="--x:{x}%;--y:{y}%">{i:02}</button>'
  for i, (key, name, x, y, *_rest) in enumerate(lab_points, 1)
 )
 controls = ''.join(
  f'<button type="button" data-point="{key}" aria-controls="lab-{key}" aria-pressed="false">{i:02} {name}</button>'
  for i, (key, name, *_rest) in enumerate(lab_points, 1)
 )
 panels = ''.join(
  f'<article class="lab-point" id="lab-{key}" data-panel="{key}"><p class="eyebrow">SYSTEM {i:02} / {len(lab_points):02}</p><h3>{name}</h3><p>{description}</p>{link(label, href, "text-link")}</article>'
  for i, (key, name, _x, _y, description, label, href) in enumerate(lab_points, 1)
 )
 return f'''<section class="lab-tour section" id="explore-lab">
  <div class="wrap">
   <p class="eyebrow">INSIDE THE LAB</p>
   <h2>Explore a laboratory.</h2>
   <p>Swipe sideways or drag to rotate. Tap a numbered point to explore the equipment.</p>
   <div class="lab-tour-grid">
    <div class="lab-visual">
     <div class="lab-viewport" hidden>
      <canvas width="840" height="650" aria-label="Interactive 3D illustration of laboratory equipment"></canvas>
      <div class="lab-model-pins"></div>
      <div class="lab-orbit-controls" role="group" aria-label="Rotate the lab model">
       <button type="button" data-orbit="-1">Rotate left</button>
       <button type="button" data-orbit="1">Rotate right</button>
       <button type="button" data-orbit="0">Reset</button>
      </div>
      <span class="lab-model-label">INTERACTIVE MODEL / LAB 01</span>
     </div>
     <details class="lab-reference" open>
      <summary>View the installation photo</summary>
      <figure class="lab-tour-image">
     <div class="lab-tour-photo">
      <img src="/assets/catalogue-3-2.e08873e780.jpg" width="1078" height="1475" loading="lazy" decoding="async" alt="Laboratory bench with articulated extraction arms, utility outlets, and underbench cabinets">
      <div class="lab-pins" hidden>{hotspots}</div>
     </div>
     <figcaption>Laboratory installation · Visionaire catalogue</figcaption>
      </figure>
     </details>
    </div>
    <div class="lab-tour-copy">
     <div class="lab-tour-options" role="group" aria-label="Choose laboratory equipment" hidden>{controls}</div>
     <p class="tour-announcement" role="status"></p>
     {panels}
    </div>
   </div>
  </div>
 </section>'''


def product_specifications(category):
 specifications = {
  'Fume hoods': [
   ('Applications', 'R&D centres, chemistry laboratories, QA & QC laboratories, scale-up laboratories and kilo laboratories.'),
   ('Sizes', '1200, 1500, 1800 and 2400 sizes, with depth and height customised to user requirements.'),
   ('Construction', 'Double-wall construction with a steel outer shell and inner hood liner. Epoxy-coated cold-rolled sheet steel panels in 1.2, 1.5 and 2 mm thicknesses. Removable panels provide maintenance access.'),
   ('Liner & Worktops', 'Standard laboratory-grade HPL or phenolic sheets, 6 mm thick. Worktop choices include HPL, epoxy and granite.'),
   ('Base Structure', 'Floor-mounted, movable or frame-mounted base structures.'),
   ('Services', 'Provision for water, gases, vacuum and electrical systems, configured to the application.'),
   ('Airflow Configurations', 'Constant bypass, variable air volume (VAV) and low-volume configurations. Aerodynamically designed exhaust minimises turbulence within the chamber and exhaust flow.'),
   ('Testing & Validation', 'Designed and validated in accordance with ASHRAE-110 standards.'),
  ],
  'Furniture': [
   ('Materials & Finish', 'GI, CRCA and stainless steel in 16G, 18G and 20G, with pure epoxy powder coating of 70–80 microns. Double-skin doors and drawers.'),
   ('Configurations', 'Floor-mounted, C-frame-mounted and movable furniture for sitting and standing heights, with configurable door and drawer combinations.'),
   ('Storage Cabinet Sizes', 'Standard lengths of 450L, 600L, 750L and 900L; custom depths of 500, 550 and 600 to suit user requirements.'),
   ('Hardware', 'Stainless steel butt hinges, aluminium recessed or D-type handles, stainless steel locks and hardware. Drawer slides from DORSET, EBCO and HETTICH.'),
   ('Worktops', 'Granite, epoxy and HPL options in 13, 18 and 22 mm thicknesses.'),
   ('Frames', 'C-frame and H-frame assemblies using 60 × 40, 50 × 25 and 25 × 25 rectangular tubes in 16G, 18G and 20G. Horizontal and vertical assemblies follow the laboratory layout.'),
   ('Integrated Components', 'Service carriers, electrical raceways, reagent shelves, knee-space panels, filler panels and wall panels.'),
   ('Safety Storage', 'Safety cabinets, chemical-resistant storage cabinets, and acid- and flammable-resistant storage cabinets.'),
   ('Design Standards', 'Laboratories designed to GLP (Good Laboratory Practices). Laboratory furniture is SEFA Compliant.'),
  ],
  'Accessories': [
   ('Service Valves', 'Raw water, gas and vacuum valves; stainless steel valves for RO water. Three-way, 180-degree and 90-degree on-bench valves with colour-coded outlets.'),
   ('Sinks', 'Polypropylene sinks with bottle traps in various sizes, plus ceramic and stainless steel sinks.'),
   ('Extraction & Organisation', 'Polypropylene pegboards and moulded polypropylene spot extractors.'),
   ('Safety Equipment', 'Eyewash units and Emergency Showers in floor-, ceiling- or bench-mounted configurations.'),
   ('Fume Hood Exhaust', 'GI powder-coated or PP-FRP ducting with moulded polypropylene centrifugal blowers, sized to CFM and static-pressure requirements.'),
   ('Electrical Fittings', 'Standard fittings from ANCHOR, NORTH-WEST and NORISYS.'),
  ],
 }
 return '<div class="product-specifications"><dl>' + ''.join('<div><dt>' + html.escape(label) + '</dt><dd>' + html.escape(value) + '</dd></div>' for label, value in specifications[category]) + '</dl></div>'

def cards(items):
 groups = []
 for category, title in [('Fume hoods', 'Fume Hoods'), ('Furniture', 'Laboratory Furniture'), ('Accessories', 'Lab Accessories')]:
  batch = [item for item in items if item[1] == category]
  posters = ''.join(f'<figure class="product-poster"><a href="#{item_id(n)}" aria-label="Read about {html.escape(n)}"><div class="product-poster-image">{img(im,n)}</div><figcaption>{html.escape(n)}</figcaption></a></figure>' for n,cat,im,desc,detail in batch)
  introduction = '<p>' + {
   'Fume hoods': 'A fume hood is an enclosed, ventilated workspace designed to protect the operator from harmful fumes and vapours generated inside the enclosure. Its aerodynamically designed exhaust system minimises turbulence within the chamber and exhaust flow.',
   'Furniture': 'Laboratory furniture brings together worktops, storage cabinets and service carriers to create a workspace suited to the laboratory layout and user requirements. Floor-mounted, C-frame and movable configurations are available for both sitting and standing work, with a choice of materials, worktops, doors and drawers.',
   'Accessories': 'Laboratory accessories provide the water, gas, vacuum, electrical and safety services required within a laboratory. The range includes valves, sinks, pegboards, spot extractors, eyewash units, Emergency Showers and fume hood exhaust systems, configured to suit the application.'
  }[category] + '</p>'
  anchors = ''.join(f'<span id="{item_id(n)}" class="product-anchor"></span>' for n,cat,im,desc,detail in batch)
  description = '<article class="product-description" data-category="' + category + '">' + anchors + '<h2>' + title + '</h2>' + introduction + product_specifications(category) + link('Enquire about this', '/contact/?product=' + quote(title), 'text-link') + '</article>'
  groups.append('<div class="product-poster-group" data-category="' + category + '"><div class="product-posters">' + posters + '</div><div class="product-descriptions">' + description + '</div></div>')
 return '<div class="product-collection">' + ''.join(groups) + '</div>'
def cta():return '<section class="cta wrap"><p class="eyebrow">YOUR NEXT LAB STARTS HERE</p><div><h2>Let’s Make Laboratory</h2>'+link('Discuss your project','/contact/')+'</div></section>'
client_data = json.loads(Path(__file__).with_name('clients.json').read_text())

def client_logos(entries, lazy=True):
 loading = 'loading="lazy"' if lazy else ""
 return ''.join(
  f'<li><img src="/assets/clients/{asset}" alt="" width="120" height="46" decoding="async" {loading}><span>{html.escape(name)}</span></li>'
  if asset else f'<li><span>{html.escape(name)}</span></li>'
  for name, asset in entries
 )

def client_section(show_link=True):
 names = client_data['logos']
 rows = []
 for row in [names[::2], names[1::2]]:
  logos = client_logos(row)
  rows.append(f'<div class="client-lane"><div class="client-track"><ul class="logo-grid">{logos}</ul><ul class="logo-grid" aria-hidden="true">{logos}</ul></div></div>')
 showcase = '<div class="client-marquee" id="client-marquee">' + ''.join(rows) + '</div><button type="button" class="client-motion" aria-controls="client-marquee" hidden>Pause client logos</button>'
 more = link("View all clients", "/portfolio/#clients", "text-link") if show_link else ""
 return f'<section class="client-section section" id="clients"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">OUR CLIENTS</p><h2>Across research and industry.</h2></div>{more}</div>{showcase}</div></section>'


def asset_version(name):
 return sha256((D/name).read_bytes()).hexdigest()[:12]

hero_poster = '/assets/hero-poster.47452400cd23.webp'
hero_film = '/assets/manufacturing-fume-hood.f77523692f26.mp4'
whatsapp_url = 'https://wa.me/919632987799'
whatsapp_icon = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11 20L3 29l6-2A13 13 0 1 0 16 3Z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 9c-3 0-2 5 1 8s8 5 10 2l-4-3-2 1c-2-1-3-2-4-4l1-1Z" fill="currentColor"/></svg>'

assembly_steps = [
 ('Support frame', 'The support frame carries the layers above it.'),
 ('Base cabinet', 'Storage sits beneath the work surface.'),
 ('Worktop', 'A dedicated surface for laboratory work.'),
 ('Containment enclosure', 'Rear and side panels define the work chamber.'),
 ('Rear baffle', 'The baffle guides air toward the exhaust.'),
 ('Glazed sash', 'The sash controls the working opening.'),
 ('Exhaust plenum', 'The plenum collects air from the chamber.'),
 ('Duct collar', 'The hood connects to the building exhaust.'),
 ('One integrated system', 'The layers come together as one fume hood.')
]

def assembly_section():
 return Path(__file__).with_name('assembly.html').read_text().replace('ASSEMBLY_FRAMES', Path(__file__).with_name('assembly-model.svg').read_text())


def company_testimonial_cards():
 cards = []
 for (company, logo), photo in zip(client_data['logos'][:3], ['anita', 'arjun', 'meera']):
  cards.append(f'<article class="quote-placeholder reference-card"><div class="reference-logo"><img src="/assets/clients/{logo}" width="150" height="60" alt="{html.escape(company)}"></div><span class="placeholder-tag">Client card concept · quote placeholder</span><blockquote>“An approved client quote will appear here, describing the project, the working experience and the finished laboratory.”</blockquote><div class="quote-person"><div class="quote-portrait"><img src="/assets/testimonials/{photo}.jpg" width="144" height="176" alt="AI-generated sample portrait"></div><div><strong>Representative name</strong><p>{html.escape(company)}</p><small>Placeholder identity · AI sample photo</small></div></div></article>')
 return ''.join(cards)

def testimonials():
 return '<section class="testimonials section"><div class="wrap"><p class="eyebrow">CLIENT PERSPECTIVES</p><h2>Built around the people<br>who use the lab.</h2><div class="client-stories"><article class="client-story"><div class="client-story-photo"><span class="client-story-frame"><img src="/assets/testimonials/client-52e49d1ab0.webp" alt="Vinayak Nadiger" width="600" height="600" loading="lazy"></span></div><div class="client-story-body"><div class="client-story-identity"><h3>Vinayak Nadiger</h3><p class="client-story-company">Leonid Chemicals Pvt. Ltd.</p><p class="client-story-role">CEO</p></div><blockquote>“Visionaire team have designed our R&amp;D Facility as per global standard and have maintained excellent Quality, Completed as per timelines.”</blockquote></div></article><article class="client-story"><div class="client-story-photo"><span class="client-story-frame"><img src="/assets/testimonials/vadiraj-studio.4bf7e91957.webp" alt="Vadiraj Gopinath" width="600" height="600" loading="lazy"></span></div><div class="client-story-body"><div class="client-story-identity"><h3>Vadiraj Gopinath</h3><p class="client-story-company">Vachichem International Pvt. Ltd.</p><p class="client-story-role">Managing Director</p></div><blockquote>“For us, a laboratory needs to be practical, organised and safe environment to work every day. The project was delivered on schedule and that attention to engineering details and the timeline is something we value.”</blockquote></div></article><article class="client-story"><div class="client-story-photo"><span class="client-story-frame"><img src="/assets/testimonials/client-473b2b3dce.webp" alt="Dr. Pundalik Pednekar" width="600" height="600" loading="lazy"></span></div><div class="client-story-body"><div class="client-story-identity"><h3>Dr. Pundalik Pednekar</h3><p class="client-story-company">Sattvam Life Science Pvt. Ltd.</p><p class="client-story-role">Founder &amp; Managing Director</p></div><blockquote>“A good laboratory should support the people working in it. The quality of the furniture was excellent, Its adaptability suited the way we needed to use the space.”</blockquote></div></article></div></div></section>'


def portfolio_placeholders():
 return '<section class="section soft"><div class="wrap"><p class="eyebrow">PROJECT STORIES</p><h2>A closer look at the work.</h2><div class="placeholder-grid">' + ''.join(
  f'<article class="content-placeholder"><h3>{name}</h3></article>'
  for name in ['Research Laboratory', 'Turnkey Laboratory', 'Laboratory Modernisation']
 ) + '</div></div></section>'


def people_placeholders():
 return '<section class="section soft"><div class="wrap"><p class="eyebrow">BEHIND THE SYSTEMS</p><h2>People. Process. Precision.</h2><div class="photo-placeholder-grid"><figure class="photo-placeholder"><img src="/assets/team.9359a5c4ea.webp" alt="The Visionaire team" width="1600" height="1207" loading="lazy" decoding="async"><figcaption>Our Team</figcaption></figure><figure class="photo-placeholder"><img src="/assets/factory.4a6a9e1be3.webp" alt="Visionaire manufacturing facility with fabrication machinery" width="1600" height="1207" loading="lazy" decoding="async"><figcaption>Our Manufacturing Facility</figcaption></figure></div></div></section>'

def key_offerings():
 groups = [
  ('Laboratory Equipment & Furniture', ['Laboratory Fume Hoods', 'Laboratory Furniture', 'Laminar Air Flow / Clean Benches', 'Bio-Safety Cabinets']),
  ('Cleanroom & Utility Systems', ['Modular Cleanroom Partitions', 'HVAC Systems', 'Electrical Distribution', 'Gas Distribution Systems']),
  ('Facility Systems', ['Fire Hydrant Systems', 'Ductless Green Fume Hoods', 'Safety Cabinets', 'Office Furniture Systems']),
 ]
 columns = ''.join('<article class="offering-points"><ul>' + ''.join('<li>' + html.escape(point) + '</li>' for point in points) + '</ul></article>' for title, points in groups)
 return '<section class="section soft" id="key-offerings"><div class="wrap"><div class="section-heading"><h2>Key Offerings</h2>' + link('Explore all products', '/products/', 'text-link') + '</div><div class="offering-points-grid">' + columns + '</div></div></section>'

home=f'''<section class="hero"><img class="hero-poster" fetchpriority="high" src="{hero_poster}" alt="A bright laboratory with integrated equipment"><video id="hero-video" autoplay muted playsinline preload="auto" poster="{hero_poster}" aria-label="Laboratory walkthrough"><source src="/assets/manufacturing-fume-hood-mobile.56b8beb016aa.mp4" type="video/mp4" media="(max-width: 760px)"><source src="{hero_film}" type="video/mp4"></video><div class="hero-shade"></div><div class="hero-grid" aria-hidden="true"></div><div class="hero-copy wrap"><p class="eyebrow">Precision Engineering, Safe</p><h1>Built for science.<br>Designed for<br><em>what’s next.</em></h1><p>Laboratory Fume Hoods, Reliable, Safe Furnitures and Turnkey Solutions.<br>Engineered in Bengaluru. Since 2007.</p><dl class="hero-milestones" aria-label="Visionaire milestones"><div><dt>Celebrating</dt><dd>Two decades</dd></div><div><dt>Customers served</dt><dd>1,000+</dd></div></dl><div class="hero-actions">'''+link('Explore our solutions','/products/')+link('Download catalogue','/assets/visionaire-catalogue.pdf','button ghost')+'''</div><ul class="hero-industries" aria-label="Industries we serve"><li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h6m-5 0v7L4 20q-.5 1 1 1h14q1.5 0 1-1l-6-10V3M7 16h10"/></svg><span>Pharmaceutical labs</span></li><li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3c0 9 14 9 14 18M19 3c0 9-14 9-14 18M6 6h12M9 9h6m-6 6h6M6 18h12"/></svg><span>Biotechnology labs</span></li><li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m11 3 4 2-4 7-4-2zm3 7a5 5 0 0 1-3 10H6m-2 1h16M5 15h7"/></svg><span>Research institutes</span></li><li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 21V4h10v17M3 21V10h4m10 0h4v11M2 21h20M12 6v6m-3-3h6m-5 12v-5h4v5"/></svg><span>Hospitals &amp; cleanrooms</span></li></ul></div><div class="hero-bottom wrap"><a href="#lab-systems">Explore below</a></div></section>'''+assembly_section()+''''''+client_section()+testimonials()+'''<section id="intro" class="split wrap section"><div><p class="eyebrow">THE VISIONAIRE APPROACH</p><h2>Great science needs<br>a considered space.</h2></div><div><p class="lead">From a single fume hood to a complete research facility, we bring laboratory equipment, furniture and engineering together.</p><p>Established in Bengaluru in March 2007, Visionaire Lab Systems serves research centres, pilot plants and technology facilities with solutions shaped around the work that happens inside them.</p>'''+link('Discover Visionaire','/about/','text-link')+'''</div></section>'''+key_offerings()+''''''+cta()
about=intro('ABOUT VISIONAIRE','A foundation for<br><em>better science.</em>','Laboratory engineering from Bengaluru, India. Since March 2007.').replace('</section>', '<p class="about-standards">SEFA compliant · Designed in accordance with applicable ASHRAE standards</p></section>')+'<section class="split wrap section image-section">'+img('catalogue-0-0.9eed30169c.jpg','Laboratory featured in Visionaire’s catalogue')+'<div><p class="eyebrow">NEARLY 20 YEARS IN THE MAKING</p><h2>Precision in every detail.<br>Purpose in every space.</h2><p>Visionaire Lab Systems Pvt. Ltd. manufactures Laboratory Fume Hoods and Laboratory Furniture.</p><p>We Design, Manufacture &amp; Supply for the Research &amp; Development Center, CRO’s, Pilot Plants, Scale-up Labs &amp; Kilo Labs on Turnkey basis.</p></div></section><section class="soft section"><div class="wrap vision-layout"><div><p class="eyebrow">OUR VISION</p><h2>Clean, safe spaces.<br>New possibilities.</h2></div><div class="vision-details"><div><h3>Engineering for discovery</h3><p>To support laboratory innovation through quality equipment, thoughtful engineering and a clean working environment.</p></div><div><h3>From Bengaluru, with expertise</h3><p>Our manufacturing unit is in Machohalli Industrial Area, Magadi Main Road, Bengaluru.</p></div><div><h3>Institutions we’ve worked with</h3><ul><li>Indian Institute of Science, Bengaluru</li><li>IIT Dharwad</li><li>Indian Institute of Biotechnology &amp; Toxicology, Chennai</li><li>Institute of Science &amp; Technology, West Bengal</li></ul></div><div><h3>Industries we serve</h3><p>Pharmaceuticals · Biotechnology · Chemicals · Healthcare · Aerospace · Agrochemicals</p></div></div></div></section>'+people_placeholders()+cta()
productpage=intro('OUR PRODUCTS','The building blocks<br>of <em>your laboratory.</em>','Explore fume hoods, modular furniture and integrated laboratory accessories.').replace('</section>', '<a class="button product-catalogue" href="/assets/visionaire-catalogue.pdf" download>Download Catalogue</a></section>')+'<section class="wrap section compact"><div class="filter-bar" role="group" aria-label="Filter products">'+''.join(f'<button class="filter {"active" if x=="All products" else ""}" data-filter="{x}" aria-pressed="{"true" if x=="All products" else "false"}">{x}</button>' for x in ['All products','Fume hoods','Furniture','Accessories'])+'</div>'+cards(products)+'''<div class="product-poster-group airflow-product" data-category="Fume hoods"><div><h2>Fume Hood Airflow</h2></div><article class="product-description" data-category="Fume hoods"><h3>Constant Air Volume (CAV)</h3><p>Exhaust air volume remains constant as the sash position changes.</p><h3>Variable Air Volume (VAV)</h3><p>Airflow is modulated in relation to sash height. Fume hood validation is performed after installation.</p></article></div><div class="download-panel"><div><h3>The complete product catalogue</h3><p>Original Visionaire brochure · PDF · 2.3 MB</p></div>'''+link('Download catalogue','/assets/visionaire-catalogue.pdf')+'''</div></section>'''+cta()
servicepage=intro('TURNKEY SERVICES','One partner.<br><em>The complete laboratory.</em>','Bring the building services, equipment and interiors of your laboratory into one coordinated project.')+'''<section class="split wrap section image-section">'''+img('catalogue-3-0.64f26f9146.jpg','Laboratory furniture installation from the Visionaire catalogue')+'''<div><p class="eyebrow">ONE COORDINATED VISION</p><h2>From first drawing<br>to final installation.</h2><p>Laboratory planning, equipment manufacturing, interiors and building services. Explore a coordinated approach to your next laboratory.</p>'''+link('Explore turnkey services','#service-process','text-link')+'''<div class="mini-steps"><span>01 — Plan</span><span>02 — Design</span><span>03 — Manufacture</span><span>04 — Install</span></div></div></section>'''+ '<section class="wrap section compact"><div class="service-list">'+''.join(f'<article id="{item_id(name)}"><span class="service-number">0{i+1}</span><h2>{name}</h2><p>{desc}</p></article>' for i,(name,desc) in enumerate(services))+'</div></section><section class="soft section" id="service-process"><div class="wrap"><p class="eyebrow">FROM CONCEPT TO COMPLETION</p><h2>A clear path to your new lab.</h2><div class="process">'+''.join(f'<div><span>0{i+1}</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate([('Understand','Share your application, site, equipment and project requirements.'),('Plan & design','Coordinate workflow, furniture layout and laboratory utilities.'),('Manufacture','Bring the equipment and furniture specification into production.'),('Install','Integrate laboratory systems at your project site.')]))+'</div></div></section>'+cta()
portfolio_clients = client_section(show_link=False)
portfolio = intro('OUR PORTFOLIO','Spaces that put<br><em>science to work.</em>','Selected projects from Visionaire’s company profile.').replace('page-intro wrap', 'page-intro wrap portfolio-opening') + portfolio_clients + portfolio_placeholders() + '<section class="wrap section compact"><div class="portfolio-grid profile-projects"><figure><img src="/assets/project-90a4b5adb7.webp" alt="EI DuPont (I) Pvt. Ltd. project in Hyderabad from Visionaire’s company profile" width="623" height="831" loading="lazy" decoding="async"><figcaption><strong>EID</strong><span>Hyderabad</span></figcaption></figure><figure><img src="/assets/project-6846cd769a.webp" alt="Rallis India Pvt. Ltd. (Tata Group) project in Bengaluru from Visionaire’s company profile" width="544" height="408" loading="lazy" decoding="async"><figcaption><strong>Rallis India Pvt. Ltd. (Tata Group)</strong><span>Bengaluru</span></figcaption></figure><figure><img src="/assets/project-2b987d9f16.webp" alt="Alstom India Pvt. Ltd. project in Hosur, Tamil Nadu from Visionaire’s company profile" width="1306" height="979" loading="lazy" decoding="async"><figcaption><strong>Alstom India Pvt. Ltd.</strong><span>Hosur, Tamil Nadu</span></figcaption></figure><figure><img src="/assets/project-46f3055f19.webp" alt="Lupin India Ltd. project in Pune from Visionaire’s company profile" width="640" height="480" loading="lazy" decoding="async"><figcaption><strong>Lupin India Ltd.</strong><span>Pune</span></figcaption></figure><figure><img src="/assets/project-9322e1a40a.webp" alt="IIBAT project in Chennai from Visionaire’s company profile" width="546" height="431" loading="lazy" decoding="async"><figcaption><strong>IIBAT - Animal House</strong><span>Chennai</span></figcaption></figure><figure><img src="/assets/project-74ff244803.webp" alt="Haselmeier project in German Project from Visionaire’s company profile" width="801" height="450" loading="lazy" decoding="async"><figcaption><strong>Haselmeier</strong><span>German Project</span></figcaption></figure><figure><img src="/assets/project-8b110c88f2.webp" alt="Dr. Reddy’s Laboratories Ltd. project in Visakhapatnam from Visionaire’s company profile" width="1032" height="581" loading="lazy" decoding="async"><figcaption><strong>Dr. Reddy’s Laboratories Ltd.</strong><span>Visakhapatnam</span></figcaption></figure><figure><img src="/assets/project-0c34d2022f.webp" alt="FRND project in Bengaluru from Visionaire’s company profile" width="1152" height="544" loading="lazy" decoding="async"><figcaption><strong>FNRD - BSL 3 Facility</strong><span>Bengaluru</span></figcaption></figure></div><div class="portfolio-download"><a class="button" href="/assets/visionaire-catalogue.pdf" download>Download Catalogue</a></div></section>'
contact = '<section class="contact-opening wrap"><p class="eyebrow">LET’S BUILD YOUR LAB</p><h1>Your next laboratory<br>starts here.</h1><div class="contact-actions"><a href="tel:+919632987799"><span>Call our team</span><strong>+91 96329 87799</strong></a><a href="mailto:rajashekarck@visionairelab.com"><span>Email us</span><strong>rajashekarck@visionairelab.com</strong></a><a href="' + whatsapp_url + '" target="_blank" rel="noopener" class="contact-whatsapp">' + whatsapp_icon + '<span>Chat on WhatsApp</span></a></div></section><section class="wrap contact-form-section">' + '''<div class="form-panel"><p class="eyebrow">PROJECT INQUIRY</p><h2>Tell us about your project.</h2><form id="inquiry-form"><div class="form-grid">'''+''.join(f'<label>{label}<input name="{name}" type="{typ}" autocomplete="{auto}" required maxlength="{limit}" {extra}></label>' for name,label,typ,auto,limit,extra in [('phone','Mobile number *','tel','tel',25,'pattern="[+0-9 ()-]{7,25}"'),('name','Full name *','text','name',100,''),('company','Company *','text','organization',160,''),('email','Email address *','email','email',254,''),('location','Project location *','text','address-level2',200,'')])+'''<label>Product / service *<select name="product" required><option value="">Select your interest</option>'''+''.join(f'<option>{n}</option>' for n in [x[0] for x in products]+['Specialist laboratory systems','Turnkey Laboratory','Other / help me choose'])+'''</select></label><label class="full">Project requirements *<textarea name="requirements" rows="5" required minlength="10" maxlength="4000" placeholder="Tell us about your application, laboratory size, equipment needs and timeline."></textarea></label></div><label class="consent"><input type="checkbox" required> I agree to share these details with Visionaire through WhatsApp.</label><p class="small">This form prepares a WhatsApp message. You must press Send in WhatsApp to submit your inquiry. This website does not store your details.</p><button class="button" type="submit">Prepare WhatsApp inquiry</button><noscript><p>Enable JavaScript to prepare a message, or contact us by phone or email above.</p></noscript></form><div id="inquiry-result" hidden role="status"><h3>Your inquiry is ready.</h3><p>Review your message, then open WhatsApp and press Send. Nothing has been sent yet.</p><pre id="message-preview"></pre><a id="whatsapp-send" class="button" target="_blank" rel="noopener">Open WhatsApp</a><button id="copy-message" class="text-link" type="button">Copy message</button><p id="copy-status" class="small"></p></div></div>''' + '</section><section class="wrap section contact-locations"><h2>Visit Visionaire.</h2><div class="location-grid">' + '''<div class="address"><h3>Manufacturing unit</h3><p>Machohalli Industrial Area, Magadi Main Road, Bengaluru</p></div>''' + '</div></section>'
def testimonial_reference():
 return '<section class="wrap page-intro reference-intro"><p class="eyebrow">DESIGN REFERENCE</p><h1>Client testimonial<br>card concepts.</h1><p class="lead">Company names and logos are shown to preview the layout. Quotes and portraits are placeholders and do not represent endorsements from these companies.</p></section><section class="testimonials section"><div class="wrap"><div class="placeholder-grid">' + company_testimonial_cards() + '</div></div></section>'


pages={'testimonial-reference':('Testimonial Design Reference', testimonial_reference(), 'Clearly labelled design mockup of client testimonial cards.'), 'explore-lab':('Interactive Laboratory', lab_tour(), 'Explore an interactive 3D laboratory and its equipment.'), '':('Laboratory Systems & Turnkey Solutions',home,'Laboratory fume hoods, modular furniture and turnkey engineering from Bengaluru. Visionaire Lab Systems, since 2007.'),'about':('About',about,'Learn about Visionaire Lab Systems, established in Bengaluru in March 2007. Nearly 20 years of laboratory engineering expertise.'),'products':('Products',productpage,'Explore benchtop, distillation and walk-in fume hoods, modular laboratory furniture, storage and accessories.'),'services':('Turnkey Laboratory Services',servicepage,'Laboratory planning, manufacturing and installation with HVAC, exhaust, electrical works, cleanrooms and integrated utilities.'),'portfolio':('Portfolio',portfolio,'Explore Visionaire laboratory interiors, equipment installations and selected project organisations.'),'contact':('Contact & Project Inquiry',contact,'Discuss your laboratory project with Visionaire. Prepare a detailed WhatsApp inquiry or contact our Bengaluru team.')}

for slug,(title,body,desc) in pages.items():
 url=ORIGIN+('/'+slug+'/' if slug else '/')
 header='<a class="skip" href="#main">Skip to content</a><header><div class="nav-wrap"><a class="brand" href="/" aria-label="Visionaire home"><img src="/assets/logo.png" alt="Visionaire Lab Systems" width="250" height="52"></a><button id="menu-toggle" aria-expanded="false" aria-controls="navigation" aria-label="Open navigation">Menu ☰</button><nav id="navigation" aria-label="Main navigation">'+''.join(f'<a href="/{s+"/" if s else ""}" {"aria-current=page" if s==slug else ""}>{n}</a>' for s,n in nav if s != "services")+'</nav>'+'</div></header>'
 footer='<footer><div class="wrap footer-grid"><div><img src="/assets/logo.png" alt="Visionaire Lab Systems" width="240" height="50"><p>Built for science.<br>Designed for what’s next.</p><p class="small">Bengaluru, India · Since 2007</p></div><div><p class="eyebrow">EXPLORE</p>'+''.join(f'<a href="/{s+"/" if s else ""}">{n}</a>' for s,n in nav)+'</div><div><p class="eyebrow">LET’S BUILD SOMETHING</p><a href="mailto:rajashekarck@visionairelab.com">rajashekarck@visionairelab.com</a><a href="tel:+919632987799">+91 96329 87799</a><a href="https://wa.me/919632987799" target="_blank" rel="noopener">WhatsApp: +91 96329 87799</a><a href="/assets/visionaire-catalogue.pdf" download>Download catalogue</a></div></div><div class="wrap footer-bottom"><span>© 2026 Visionaire Lab Systems Pvt. Ltd.</span><span>Laboratory Fumehoods · Furniture · Turnkey projects</span></div></footer>'
 schema={'@context':'https://schema.org','@type':'Organization','name':'Visionaire Lab Systems Pvt. Ltd.','url':'https://visionairelab.com/','foundingDate':'2007-03','telephone':'+91-9632987799','email':'rajashekarck@visionairelab.com','logo':ORIGIN+'/assets/logo.png'}
 home_start = """<script>
 (() => {
   const mobile = matchMedia('(max-width: 760px)').matches;
   const hash = location.hash;
   if (hash && !(mobile && hash === '#lab-systems')) return;
   if (!mobile && performance.getEntriesByType('navigation')[0]?.type === 'back_forward') return;

   history.scrollRestoration = 'manual';
   if (hash) history.replaceState(history.state, '', location.pathname + location.search);
   const showOpeningHero = () => {
     if (!location.hash) window.scrollTo({top: 0, behavior: 'instant'});
   };
   showOpeningHero();
   addEventListener('pageshow', () => requestAnimationFrame(showOpeningHero));
 })();
 </script>""" if not slug else ''
 model_version = asset_version("lab-model.js") if slug == "explore-lab" else ''
 model_script = f'<script defer src="/lab-model.js?v={model_version}"></script>' if slug == "explore-lab" else ''
 reference_robots = '<meta name="robots" content="noindex,nofollow">' if slug == 'testimonial-reference' else ''
 doc=f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8">{reference_robots}<meta name="viewport" content="width=device-width,initial-scale=1">{home_start}<title>{title} | Visionaire Lab Systems</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#172b31"><meta property="og:type" content="website"><meta property="og:title" content="{title} | Visionaire Lab Systems"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ORIGIN}/assets/catalogue-0-0.9eed30169c.jpg"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/refresh.css?v={asset_version("refresh.css")}"><script defer src="/app.js?v={asset_version("app.js")}"></script>{model_script}<script type="application/ld+json">{json.dumps(schema)}</script></head><body>{header}<main id="main">{body}</main>{footer}<a class="floating-whatsapp" href="{whatsapp_url}" target="_blank" rel="noopener" aria-label="Chat with Visionaire on WhatsApp">{whatsapp_icon}<span>WhatsApp</span></a></body></html>'
 target=D/slug;target.mkdir(exist_ok=True);(target/'index.html').write_text(doc)
(D/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{ORIGIN}/{s+"/" if s else ""}</loc></url>' for s in pages if s != 'testimonial-reference')+'</urlset>')
(D/'assets/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#172b31"/><path d="M12 16h10l10 27 10-27h10L36 51h-8z" fill="#eb793f"/></svg>')
print('Built all six pages.')
