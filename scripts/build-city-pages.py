#!/usr/bin/env python3
"""
Generate city-specific landing pages under services/investigations/.
One-shot generator: edit the CITIES list, run the script, commit the output.
Not part of deploy pipeline.

Usage:  python3 scripts/build-city-pages.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "services" / "investigations"

CITIES = [
    {
        "slug": "annapolis",
        "name": "Annapolis",
        "county": "Anne Arundel County",
        "title": "Private Investigator Annapolis MD | Search & Locate Detective Agency",
        "meta": "Licensed private investigator in Annapolis, MD. Discreet surveillance, background checks, infidelity investigations, and litigation support throughout Annapolis and Anne Arundel County.",
        "hero_intro": "When sensitive matters arise, you need answers you can trust. At <strong>Search and Locate Detective Agency</strong>, our licensed private investigators provide discreet, professional services for clients in <strong>Annapolis</strong> and across <strong>Anne Arundel County</strong>.",
        "services_lead": "Our Annapolis investigators handle a wide range of cases with professionalism and precision:",
        "local_knowledge": "We are familiar with Annapolis neighborhoods, the U.S. Naval Academy area, and surrounding Anne Arundel County.",
        "attorney_partnerships": "We are trusted by attorneys to support civil and criminal cases in Maryland courts.",
        "neighborhoods": "Severna Park, Edgewater, Arnold, and Crofton",
        "faqs": [
            ("Do you only serve Annapolis?", "No, we provide investigative services throughout Anne Arundel County, including Severna Park, Edgewater, Arnold, and Crofton."),
            ("Can your investigators work with local attorneys?", "Yes. We frequently partner with law firms in Annapolis and throughout Maryland to strengthen cases with reliable evidence."),
            ("How fast can an investigation start?", "In most situations, our team can begin within 24 hours of your call."),
        ],
        "cta_close": 'If you\'re searching for a <strong>private investigator in Annapolis, MD</strong>, don\'t wait — time is critical in most investigations.',
    },
    {
        "slug": "baltimore",
        "name": "Baltimore",
        "county": "Baltimore City and Baltimore County",
        "title": "Private Investigator Baltimore MD | Search & Locate Detective Agency",
        "meta": "Trusted private investigator in Baltimore, MD. Surveillance, infidelity investigations, background checks, and litigation support across Baltimore City and Baltimore County.",
        "hero_intro": "When you need discreet, <strong>professional investigation services in Baltimore</strong>, trust Search and Locate Detective Agency. We help individuals, families, attorneys, and businesses uncover the truth with licensed private investigators who know Maryland inside and out.",
        "services_lead": "We provide a full range of investigative services to clients throughout Baltimore and Baltimore County, including:",
        "local_knowledge": "We understand Baltimore neighborhoods, from Federal Hill and Canton to Towson and Catonsville.",
        "attorney_partnerships": "We regularly assist Maryland law firms with litigation and trial preparation.",
        "neighborhoods": "Towson, Catonsville, Dundalk, Parkville, and Essex",
        "faqs": [
            ("Do you handle cases throughout Baltimore County?", "Yes. We serve clients in Baltimore City and surrounding areas including Towson, Catonsville, Dundalk, Parkville, and Essex."),
            ("Can you testify in Maryland courts?", "Absolutely. Our investigators are experienced in providing clear, professional testimony in Baltimore City and County courts."),
            ("How quickly can you begin an investigation?", "In most cases, we can start within 24 hours of your consultation."),
        ],
        "cta_close": 'If you\'re searching for a <strong>private investigator in Baltimore, MD</strong>, don\'t wait — evidence and opportunities can disappear quickly.',
    },
    {
        "slug": "bethesda",
        "name": "Bethesda",
        "county": "Montgomery County",
        "title": "Private Investigator Bethesda MD | Search & Locate Detective Agency",
        "meta": "Licensed private investigator in Bethesda, MD. Discreet surveillance, background checks, infidelity investigations, and litigation support across Bethesda and Montgomery County.",
        "hero_intro": "Sensitive situations require facts, not guesswork. <strong>Search and Locate Detective Agency</strong> provides discreet, results-driven investigations for clients in <strong>Bethesda</strong> and throughout <strong>Montgomery County</strong> — from Downtown Bethesda and Woodmont Triangle to Chevy Chase and North Bethesda.",
        "services_lead": "We support individuals, families, attorneys, and businesses in Bethesda with:",
        "local_knowledge": "We are familiar with Bethesda business districts, residential neighborhoods, and the surrounding Chevy Chase and North Bethesda corridors.",
        "attorney_partnerships": "We are trusted by Maryland law firms for case preparation and courtroom testimony.",
        "neighborhoods": "Chevy Chase, North Bethesda, Rockville, Silver Spring, and the broader Montgomery County area",
        "faqs": [
            ("Do you only serve Bethesda?", "We cover Bethesda, Chevy Chase, North Bethesda, Rockville, Silver Spring, and the broader Montgomery County area."),
            ("Can your investigators testify in Maryland courts?", "Yes. Our team is experienced providing clear, professional testimony and court-ready reports."),
            ("What does an investigation cost?", "Pricing depends on scope and urgency. We'll outline a clear plan and estimate after your consultation. Standard surveillance starts at $125/hour."),
        ],
        "cta_close": 'If you need a trusted <strong>private investigator in Bethesda, MD</strong>, contact us today — we move quickly when evidence is on the line.',
    },
    {
        "slug": "columbia",
        "name": "Columbia",
        "county": "Howard County",
        "title": "Private Investigator Columbia MD | Search & Locate Detective Agency",
        "meta": "Licensed private investigator in Columbia, MD. Discreet surveillance, background checks, infidelity investigations, and litigation support throughout Columbia and Howard County.",
        "hero_intro": "When difficult questions demand clear answers, <strong>Search and Locate Detective Agency</strong> delivers. Our licensed investigators provide discreet and professional private investigation services in <strong>Columbia</strong> and across <strong>Howard County</strong>.",
        "services_lead": "We help individuals, families, businesses, and attorneys in Columbia with:",
        "local_knowledge": "We are familiar with Columbia neighborhoods from Wilde Lake and Owen Brown to Ellicott City and the Route 29 corridor.",
        "attorney_partnerships": "We have experienced litigation support in Howard County courts.",
        "neighborhoods": "Ellicott City, Elkridge, Savage, Laurel, and the broader Howard County area",
        "faqs": [
            ("Do you only serve Columbia?", "No, we also cover Ellicott City, Elkridge, Savage, Laurel, and the broader Howard County area."),
            ("Are your services admissible in court?", "Yes. We prepare all findings to hold up in legal settings, and our investigators can testify if needed."),
            ("How quickly can you begin?", "Most cases can be started within 24 hours of your call."),
        ],
        "cta_close": 'If you need a <strong>private investigator in Columbia, MD</strong>, act quickly — opportunities and evidence may disappear if you do not act now.',
    },
    {
        "slug": "silver-spring",
        "name": "Silver Spring",
        "county": "Montgomery County",
        "title": "Private Investigator Silver Spring MD | Search & Locate Detective Agency",
        "meta": "Licensed private investigator in Silver Spring, MD. Discreet surveillance, infidelity investigations, background checks, and litigation support across Silver Spring and Montgomery County.",
        "hero_intro": "When you need clarity, trust, and discretion, <strong>Search and Locate Detective Agency</strong> is here to help. Our licensed Maryland investigators serve <strong>Silver Spring</strong> and surrounding <strong>Montgomery County</strong> with professionalism and results-driven service.",
        "services_lead": "We offer a full range of investigative solutions for individuals, families, attorneys, and businesses in Silver Spring:",
        "local_knowledge": "We know the Silver Spring area, from Downtown Silver Spring to neighborhoods like Four Corners, White Oak, and Takoma Park.",
        "attorney_partnerships": "We have strong experience supporting civil and criminal cases in Montgomery County courts.",
        "neighborhoods": "Bethesda, Rockville, Wheaton, Takoma Park, and the greater Montgomery County area",
        "faqs": [
            ("Do you only serve Silver Spring?", "No, we also serve nearby communities including Bethesda, Rockville, Wheaton, Takoma Park, and the greater Montgomery County area."),
            ("Are your investigators licensed in Maryland?", "Yes. Our entire team is fully licensed and operates under Maryland state law."),
            ("How soon can you begin an investigation?", "Most cases can begin within 24 hours of your initial consultation."),
        ],
        "cta_close": 'If you\'re searching for a <strong>private investigator in Silver Spring, MD</strong>, don\'t wait — critical evidence can disappear quickly.',
    },
]

SERVICES = [
    ("Surveillance & Monitoring", "Discreet surveillance for domestic, custody, and fraud cases."),
    ("Infidelity & Domestic Investigations", "Evidence-gathering for sensitive family-law matters."),
    ("Background Checks", "Criminal records, employment, address history."),
    ("Litigation & Attorney Support", "Court-ready evidence for civil and criminal cases."),
    ("Missing Persons & Locates", "Skip tracing, missing person investigations."),
    ("Fraud & Insurance Investigations", "Insurance fraud, workers' comp fraud, claim verification."),
]


def render(city):
    slug = city["slug"]
    name = city["name"]
    county = city["county"]
    url = f"https://searchandlocate.com/services/investigations/private-investigator-{slug}-md/"

    service_items = "\n".join(
        f'<li class="flex items-start"><i class="fa-solid fa-check text-brand-primary mt-1 mr-3 text-[14px]"></i><div><strong>{n}</strong> &mdash; {d}</div></li>'
        for n, d in SERVICES
    )

    faq_visible = "\n".join(
        f'''<details class="bg-brand-gray border border-gray-200 group"><summary class="p-4 flex justify-between items-center cursor-pointer hover:bg-gray-200 transition-colors list-none"><span class="font-body font-medium text-[15px]">{q}</span><i class="fa-solid fa-chevron-right text-gray-400 text-sm group-open:rotate-90 transition-transform"></i></summary><div class="px-4 pb-4 text-[14px] leading-relaxed">{a}</div></details>'''
        for q, a in city["faqs"]
    )

    faq_schema = ",".join(
        f'{{"@type":"Question","name":{json_str(q)},"acceptedAnswer":{{"@type":"Answer","text":{json_str(strip_html(a))}}}}}'
        for q, a in city["faqs"]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{city["title"]}</title>
<meta name="description" content="{city["meta"]}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/webp" href="/assets/favicons/favicon-300.webp">
<link rel="apple-touch-icon" href="/assets/favicons/favicon-300.webp">
<meta property="og:type" content="website">
<meta property="og:title" content="{city["title"]}">
<meta property="og:description" content="{city["meta"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://searchandlocate.com/wp-content/uploads/2024/09/Searching-Documents-Banner.webp">
<meta property="og:site_name" content="Search &amp; Locate Detective Agency">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{city["title"]}">
<meta name="twitter:description" content="{city["meta"]}">
<meta name="twitter:image" content="https://searchandlocate.com/wp-content/uploads/2024/09/Searching-Documents-Banner.webp">
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Saira:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<script>tailwind.config={{theme:{{extend:{{colors:{{brand:{{primary:'#D6B45E',secondary:'#0274BE',dark:'#111111',black:'#000000',white:'#FFFFFF',gray:'#F5F5F5'}}}},fontFamily:{{heading:['Saira','sans-serif'],body:['Poppins','sans-serif']}}}}}}}}</script>
<style>
body{{font-family:'Poppins',sans-serif;color:#000;-webkit-font-smoothing:antialiased}}
h1,h2,h3,h4,h5,h6,.font-heading{{font-family:'Saira',sans-serif}}
.btn-gold-cut{{background:linear-gradient(110deg,#D6B45E 85%,#000 85%);color:#fff;text-transform:uppercase;font-weight:600;letter-spacing:.05em;transition:all .3s ease;display:inline-block}}
.btn-gold-cut:hover{{background:linear-gradient(110deg,#c2a255 85%,#000 85%)}}
.hero-bg{{background-image:linear-gradient(rgba(0,0,0,.7),rgba(0,0,0,.55)),url('/assets/heroes/Searching-Documents-Banner.webp');background-size:cover;background-position:center}}
</style>

<!-- LocalBusiness with areaServed = this city -->
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","@id":"{url}#localbusiness","name":"Search & Locate Detective Agency — {name} Private Investigator","parentOrganization":{{"@id":"https://searchandlocate.com/#organization"}},"url":"{url}","telephone":"+1-410-353-5656","email":"pi@searchandlocate.com","priceRange":"$$","address":{{"@type":"PostalAddress","streetAddress":"163 Mitchells Chance Rd","addressLocality":"Edgewater","addressRegion":"MD","postalCode":"21037","addressCountry":"US"}},"areaServed":{{"@type":"City","name":"{name}","containedInPlace":{{"@type":"State","name":"Maryland"}}}},"serviceArea":{{"@type":"GeoCircle","geoMidpoint":{{"@type":"GeoCoordinates","addressLocality":"{name}","addressRegion":"MD"}},"geoRadius":25000}}}}
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"ProfessionalService","@id":"https://searchandlocate.com/#organization","name":"Search & Locate Detective Agency","url":"https://searchandlocate.com/","logo":"https://searchandlocate.com/wp-content/uploads/2024/06/SandL-Logo-PNG-removebg-preview.png","telephone":"+1-410-353-5656","email":"pi@searchandlocate.com","priceRange":"$$","address":{{"@type":"PostalAddress","streetAddress":"163 Mitchells Chance Rd","addressLocality":"Edgewater","addressRegion":"MD","postalCode":"21037","addressCountry":"US"}}}}
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://searchandlocate.com/"}},{{"@type":"ListItem","position":2,"name":"Services","item":"https://searchandlocate.com/services/"}},{{"@type":"ListItem","position":3,"name":"Investigations","item":"https://searchandlocate.com/services/investigations/"}},{{"@type":"ListItem","position":4,"name":"{name}","item":"{url}"}}]}}
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_schema}]}}
</script>
</head>
<body class="bg-brand-white">

<div class="bg-brand-black text-white py-2 px-4 text-sm font-body"><div class="max-w-7xl mx-auto flex justify-end items-center space-x-6"><div class="flex items-center space-x-2"><i class="fa-solid fa-phone text-brand-primary"></i><a href="tel:+14103535656" class="hover:text-brand-primary">410-353-5656</a></div><div class="flex items-center space-x-2"><i class="fa-solid fa-envelope text-brand-primary"></i><a href="mailto:pi@searchandlocate.com" class="hover:text-brand-primary">pi@searchandlocate.com</a></div><div><a href="https://www.facebook.com/searchandlocate" aria-label="Facebook" rel="noopener" target="_blank"><i class="fa-brands fa-facebook-f hover:text-brand-primary cursor-pointer"></i></a></div></div></div>

<header class="bg-brand-white sticky top-0 z-40 shadow-sm relative h-20"><div class="max-w-7xl mx-auto h-full flex justify-end items-center px-4"><nav class="flex items-center space-x-8 font-heading font-semibold text-lg text-brand-black" aria-label="Main navigation"><a href="/" class="hover:text-brand-primary uppercase">Home</a><a href="/about-us/" class="hover:text-brand-primary uppercase">About Us</a><a href="/services/" class="bg-brand-primary text-white px-4 py-1 uppercase">Services</a><a href="/contact/" class="btn-gold-cut px-8 py-2 text-sm">Contact</a></nav></div><div class="absolute top-0 left-0 w-full h-full pointer-events-none"><div class="max-w-7xl mx-auto relative h-full"><div class="absolute -top-10 left-10 pointer-events-auto"><a href="/"><img src="/assets/logo/sandl-logo.png" alt="Search and Locate Detective Agency badge logo" class="w-36 drop-shadow-lg"></a></div></div></div></header>

<section class="hero-bg py-24 px-4 relative">
<div class="max-w-7xl mx-auto relative z-10 pl-[250px] md:pl-[300px]">
<h1 class="font-heading italic font-bold text-white text-[44px] leading-tight mb-4 uppercase drop-shadow-md">Private Investigator {name} MD</h1>
<div class="w-16 h-1 bg-brand-primary mb-6"></div>
<p class="text-white text-[17px] font-body max-w-3xl drop-shadow-sm leading-relaxed mb-6">{city["hero_intro"]}</p>
<a href="tel:+14103535656" class="btn-gold-cut px-8 py-3 text-sm"><i class="fa-solid fa-phone mr-2"></i> Call Us Today &mdash; 410-353-5656</a>
</div>
</section>

<nav class="bg-brand-gray py-3 px-4 text-sm font-body" aria-label="Breadcrumb"><div class="max-w-7xl mx-auto"><ol class="flex items-center space-x-2 text-gray-600"><li><a href="/" class="hover:text-brand-primary">Home</a></li><li><i class="fa-solid fa-chevron-right text-[10px]"></i></li><li><a href="/services/" class="hover:text-brand-primary">Services</a></li><li><i class="fa-solid fa-chevron-right text-[10px]"></i></li><li><a href="/services/investigations/" class="hover:text-brand-primary">Investigations</a></li><li><i class="fa-solid fa-chevron-right text-[10px]"></i></li><li aria-current="page" class="text-brand-black font-medium">{name}</li></ol></div></nav>

<section class="py-16 px-4 bg-brand-white"><div class="max-w-5xl mx-auto">
<h2 class="font-heading font-bold text-[28px] uppercase mb-4">Local Private Investigation Services in {name}</h2>
<div class="w-12 h-1 bg-brand-primary mb-6"></div>
<p class="text-[16px] leading-relaxed mb-6">{city["services_lead"]}</p>
<ul class="space-y-3 text-[15px] leading-relaxed">
{service_items}
</ul>
</div></section>

<section class="py-16 px-4 bg-brand-gray"><div class="max-w-7xl mx-auto">
<div class="text-center mb-12"><h2 class="font-heading font-bold text-[28px] uppercase mb-3">Why Choose Search &amp; Locate in {name}?</h2><div class="w-16 h-1 bg-brand-primary mx-auto"></div></div>
<div class="grid grid-cols-1 md:grid-cols-5 gap-6">
<div class="text-center"><div class="w-16 h-16 bg-brand-primary rounded-full flex items-center justify-center text-white text-2xl mx-auto mb-3"><i class="fa-solid fa-certificate"></i></div><h3 class="font-heading font-bold text-[15px] uppercase mb-2">Maryland Licensed &amp; Trusted</h3><p class="text-[13px]">Search and Locate has decades of combined investigative experience and is trusted throughout {county}.</p></div>
<div class="text-center"><div class="w-16 h-16 bg-brand-primary rounded-full flex items-center justify-center text-white text-2xl mx-auto mb-3"><i class="fa-solid fa-location-dot"></i></div><h3 class="font-heading font-bold text-[15px] uppercase mb-2">Local Knowledge</h3><p class="text-[13px]">{city["local_knowledge"]}</p></div>
<div class="text-center"><div class="w-16 h-16 bg-brand-primary rounded-full flex items-center justify-center text-white text-2xl mx-auto mb-3"><i class="fa-solid fa-scale-balanced"></i></div><h3 class="font-heading font-bold text-[15px] uppercase mb-2">Attorney Partnerships</h3><p class="text-[13px]">{city["attorney_partnerships"]}</p></div>
<div class="text-center"><div class="w-16 h-16 bg-brand-primary rounded-full flex items-center justify-center text-white text-2xl mx-auto mb-3"><i class="fa-solid fa-lock"></i></div><h3 class="font-heading font-bold text-[15px] uppercase mb-2">Confidential Results</h3><p class="text-[13px]">Your privacy and security are protected at every stage of the investigation.</p></div>
<div class="text-center"><div class="w-16 h-16 bg-brand-primary rounded-full flex items-center justify-center text-white text-2xl mx-auto mb-3"><i class="fa-solid fa-gavel"></i></div><h3 class="font-heading font-bold text-[15px] uppercase mb-2">Court-Tested Evidence</h3><p class="text-[13px]">We produce detailed reports designed to stand up in court.</p></div>
</div>
</div></section>

<section class="bg-brand-primary py-12 px-4"><div class="max-w-4xl mx-auto text-center"><h2 class="font-heading font-bold text-[24px] uppercase mb-4 text-brand-black">Need a Private Investigator in {name}?</h2><p class="text-[15px] text-brand-black mb-6">We serve {city["neighborhoods"]}.</p><a href="/contact/" class="bg-brand-black text-brand-primary hover:bg-gray-900 px-10 py-3 font-heading font-bold uppercase text-sm tracking-wider inline-block transition-colors">Discuss Your Case</a></div></section>

<section class="py-16 px-4 bg-brand-white"><div class="max-w-4xl mx-auto">
<div class="text-center mb-10"><h2 class="font-heading font-bold text-[28px] uppercase mb-3">{name} Private Investigator FAQs</h2><div class="w-16 h-1 bg-brand-primary mx-auto"></div></div>
<div class="space-y-3">
{faq_visible}
</div>
</div></section>

<section class="bg-[#0a0a0a] py-16 px-4"><div class="max-w-3xl mx-auto text-center"><h3 class="font-heading font-bold text-[28px] uppercase text-white mb-4">Take the Next Step</h3><div class="w-16 h-1 bg-brand-primary mx-auto mb-6"></div><p class="text-[15px] text-white mb-8 leading-relaxed">{city["cta_close"]}</p><a href="/contact/" class="btn-gold-cut px-10 py-3 text-sm">Request a Consultation</a></div></section>

<footer class="bg-[#fcfcfc] border-t border-gray-200 pt-16 relative" style="background-image:radial-gradient(#e5e5e5 1px,transparent 1px);background-size:20px 20px"><div class="max-w-7xl mx-auto px-4 grid grid-cols-1 md:grid-cols-4 gap-8 pb-12 relative z-10"><div class="flex justify-center md:justify-start"><img src="/assets/logo/sandl-logo.png" alt="Search and Locate Detective Agency badge logo" class="w-32 drop-shadow-md"></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Useful Links</h4><ul class="font-body text-brand-black space-y-3 text-[14px]"><li><a href="/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Home</a></li><li><a href="/about-us/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> About Us</a></li><li><a href="/services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Services</a></li><li><a href="/contact/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Contact</a></li></ul></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Services</h4><ul class="font-body text-brand-black space-y-3 text-[14px]"><li><a href="/services/surveillance/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Surveillance</a></li><li><a href="/services/investigations/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Investigations</a></li><li><a href="/services/process-legal-services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Process &amp; Legal</a></li><li><a href="/services/automobile-accident-investigation-services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Accident Investigations</a></li></ul></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Contact Us</h4><ul class="font-body text-brand-black space-y-4 text-[14px]"><li class="flex items-start"><i class="fa-solid fa-phone text-brand-primary mt-1 mr-3"></i><a href="tel:+14103535656" class="hover:text-brand-primary">410-353-5656</a></li><li class="flex items-start"><i class="fa-solid fa-envelope text-brand-primary mt-1 mr-3"></i><a href="mailto:pi@searchandlocate.com" class="hover:text-brand-primary">pi@searchandlocate.com</a></li><li class="flex items-start"><i class="fa-solid fa-location-dot text-brand-primary mt-1 mr-3"></i><span>163 Mitchells Chance Rd<br>Edgewater, MD 21037</span></li></ul></div></div><div class="bg-brand-primary border-t-4 border-brand-black/10 py-4 px-4 text-brand-black font-body text-[13px] relative z-10"><div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center"><p>Copyright &copy; 2026 - <strong>Search &amp; Locate Detective Agency</strong> - All Rights Reserved.</p><div class="space-x-4 mt-2 md:mt-0"><a href="/privacy-policy/" class="hover:underline">Privacy Policy</a><span>|</span><a href="/accessibility/" class="hover:underline">Accessibility</a><span>|</span><a href="/terms-and-conditions/" class="hover:underline">Terms</a><span>|</span><a href="/disclaimer/" class="hover:underline">Disclaimer</a></div></div></div></footer>
</body>
</html>
"""


import re
def strip_html(s):
    return re.sub(r'<[^>]+>', '', s)

def json_str(s):
    import json
    return json.dumps(s)


def main():
    for city in CITIES:
        slug = city["slug"]
        out_dir = OUT / f"private-investigator-{slug}-md"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        out_file.write_text(render(city))
        print(f"  wrote {out_file.relative_to(ROOT)}")
    print(f"\nGenerated {len(CITIES)} city pages.")


if __name__ == "__main__":
    main()
