#!/usr/bin/env python3
"""Generate legal pages: accessibility, privacy-policy, terms-and-conditions, disclaimer."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGES = {
    "accessibility": {
        "title": "Accessibility | Search & Locate Detective Agency",
        "meta": "Search and Locate Detective Agency is committed to maintaining a website accessible and consistent with ADA and WCAG guidelines.",
        "h1": "Accessibility",
        "body_html": """
<p class="text-[16px] leading-relaxed mb-6">As a small business we strive to maintain a website that is as technologically accessible and consistent with the <strong>ADA and WCAG guidelines</strong>. As the guidelines are updated, we will strive to update and/or otherwise amend from time to time.</p>

<p class="text-[16px] leading-relaxed mb-6">We recognize that usability may not function perfectly in every area of the website. We have conducted and continue to conduct ongoing accessibility reviews of our website and remediation of any functionality issues. Please be aware that our efforts are ongoing.</p>

<p class="text-[16px] leading-relaxed mb-6">If, at any time, you have difficulty using this website, or with a particular web page or function on this site, please contact us by phone <a href="tel:+14103535656" class="text-brand-primary font-semibold hover:underline">410-353-5656</a> or email <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a> and we will make efforts to assist you.</p>
""",
    },
    "privacy-policy": {
        "title": "Privacy Policy | Search & Locate Detective Agency",
        "meta": "Privacy Policy for Search and Locate Detective Agency. Learn how we collect, use, disclose, and safeguard your personal information.",
        "h1": "Privacy Policy",
        "body_html": """
<p class="text-[16px] leading-relaxed mb-6">At Search and Locate Detective Agency, we are committed to maintaining the trust and confidence of our clients and website visitors. This Privacy Policy outlines how we collect, use, disclose, and safeguard your personal information when you visit our website or use our services. This policy applies to all data collected through our website and in connection with our services.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">1. Information We Collect</h2>
<p class="text-[15px] leading-relaxed mb-3">We may collect different types of information to better provide you with our services:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>Personal Information:</strong> your name, contact information (phone number, email address), and any other personal details that you provide directly or via our website forms.</li>
<li><strong>Case Information:</strong> specific information related to investigations, such as subject details, case documentation, and relevant supporting materials.</li>
<li><strong>Technical Data:</strong> information collected through technology, such as your IP address, browser type, and usage data through cookies and similar tracking technologies.</li>
</ul>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">2. How Collected Information Is Used</h2>
<p class="text-[15px] leading-relaxed mb-3">The information we collect is used for various purposes, including:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>To Provide Services:</strong> to manage and perform the private investigation and legal services you request from us.</li>
<li><strong>Communication:</strong> to communicate with you regarding your case, respond to inquiries, provide updates, and offer support.</li>
<li><strong>Marketing:</strong> to send promotional material related to our services, if you have opted to receive such information.</li>
<li><strong>Improving Our Services:</strong> to analyze website performance, user interactions, and improve our overall service offerings.</li>
</ul>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">3. Sharing of Information</h2>
<p class="text-[15px] leading-relaxed mb-3">We respect your privacy and will only share your personal information in limited circumstances:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>Service Providers:</strong> we may share information with third-party vendors and service providers who perform services on our behalf and agree to protect your data.</li>
<li><strong>Legal Requirements:</strong> we may disclose your information when legally required, such as in response to a court order, subpoena, or other government or law enforcement request.</li>
<li><strong>Business Transfers:</strong> in the event of a merger, acquisition, or asset sale, your data may be transferred, subject to the acquirer's agreement to maintain its protection.</li>
</ul>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">4. Opt-Out Choices</h2>
<p class="text-[15px] leading-relaxed mb-3">You have choices regarding your information:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>Marketing Communications:</strong> you can opt out of receiving marketing communications at any time by following the unsubscribe instructions or by contacting us directly.</li>
<li><strong>Cookies and Tracking:</strong> most web browsers automatically accept cookies. You can modify your browser settings to decline cookies if you prefer, though some website features may not function properly as a result.</li>
</ul>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">5. Cookies Policy</h2>
<p class="text-[15px] leading-relaxed mb-3">Our website uses cookies and similar tracking technologies to enhance your experience:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>Session Cookies:</strong> temporary cookies that are erased when you close your browser.</li>
<li><strong>Persistent Cookies:</strong> cookies that remain on your device for a set period or until deleted by you.</li>
<li><strong>Purpose of Cookies:</strong> used for website functionality, analytics, and personalization of content.</li>
</ul>
<p class="text-[15px] leading-relaxed mb-6">You may refuse to accept browser cookies by activating the appropriate settings on your browser. However, if you do not accept cookies, you may be unable to access certain parts of our website.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">6. Security</h2>
<p class="text-[15px] leading-relaxed mb-3">We take data security seriously and use industry-standard measures to protect your personal information:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-6">
<li><strong>Encryption:</strong> data is transmitted over secure SSL connections to prevent unauthorized access.</li>
<li><strong>Data Storage:</strong> information is stored on secure servers with restricted access.</li>
<li><strong>Access Controls:</strong> only authorized personnel have access to sensitive information.</li>
</ul>
<p class="text-[15px] leading-relaxed mb-6">Despite our best efforts, no security measure is completely foolproof, and we cannot guarantee absolute security.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">7. Children's Privacy</h2>
<p class="text-[15px] leading-relaxed mb-6">Our services are not directed at children under the age of 13. We do not knowingly collect personal information from children. If we become aware that we have inadvertently collected data from a child under 13, we will take steps to delete such information as soon as possible.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">8. Changes to This Policy</h2>
<p class="text-[15px] leading-relaxed mb-6">We may update this Privacy Policy periodically to reflect changes in our practices, technology, or legal requirements. When we update the policy, we will revise the "last updated" date at the top of this page. We encourage you to review this policy regularly to stay informed about how we are protecting your information.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">9. Company Contact Information</h2>
<p class="text-[15px] leading-relaxed mb-3">If you have any questions about this Privacy Policy or wish to exercise your data protection rights, please contact us:</p>
<div class="bg-brand-gray border-l-4 border-brand-primary p-5 mb-6 text-[15px]">
<p><strong>Search and Locate Detective Agency</strong></p>
<p>Address: 163 Mitchells Chance Rd, Edgewater, MD 21037</p>
<p>Email: <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a></p>
<p>Phone: <a href="tel:+14103535656" class="text-brand-primary font-semibold hover:underline">410-353-5656</a></p>
</div>

<p class="text-[15px] leading-relaxed italic">Thank you for trusting Search and Locate Detective Agency with your personal information. We are committed to protecting your privacy and ensuring your experience with our services is secure and transparent.</p>
""",
    },
    "terms-and-conditions": {
        "title": "Terms and Conditions | Search & Locate Detective Agency",
        "meta": "Terms and conditions for Search and Locate Detective Agency website and services. Read before submitting personal information or requesting services.",
        "h1": "Terms and Conditions",
        "body_html": """
<p class="text-[16px] leading-relaxed mb-4">Welcome to Search and Locate Detective Agency! We're thrilled that you're considering utilizing our private investigation services. Before you get started, we want to ensure that you understand our terms and conditions regarding the use of our website and the information you provide to us.</p>

<p class="text-[16px] leading-relaxed mb-6">By accessing our website and providing any personal information, you agree to the terms outlined below.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">1. Information Collection and Use</h2>
<p class="text-[15px] leading-relaxed mb-6">When you visit our website, we may collect certain personal information from you, such as your name, email address, phone number, and any other information you voluntarily provide to us. This information will be used solely for the purpose of contacting you regarding your case, scheduling appointments, providing updates about our services, and related communications.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">2. Communication Methods</h2>
<p class="text-[15px] leading-relaxed mb-3">We may contact you via phone calls, text messages, or emails using the contact information you provide. By submitting your information, you consent to receiving such communications from us.</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-4">
<li><strong>Phone Calls:</strong> we may contact you via phone calls to discuss membership options, schedule appointments, or provide information about our services.</li>
<li><strong>Text Messages:</strong> you may receive text messages from us regarding inquiries, promotions, and important updates. Standard messaging rates may apply.</li>
<li><strong>Emails:</strong> we may send you emails containing information about our business offerings, special offers, events, and other relevant updates.</li>
</ul>
<p class="text-[15px] leading-relaxed mb-6">If you experience issues with the messaging program, reply with the keyword HELP for more assistance, or reach out directly to <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a>.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">3. Opting Out</h2>
<p class="text-[15px] leading-relaxed mb-3">We respect your privacy and preferences regarding communications. You have the right to opt out of receiving future communications at any time:</p>
<ul class="list-disc pl-6 text-[15px] space-y-2 mb-4">
<li><strong>For emails:</strong> click the "unsubscribe" link at the bottom of any email you receive from us.</li>
<li><strong>For text messages:</strong> reply with the word "STOP" to any text message you receive from us.</li>
</ul>
<p class="text-[15px] leading-relaxed mb-6">To rejoin, sign up as you did initially using the contact form on our website, and we will resume sending SMS messages to you.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">4. Security of Information</h2>
<p class="text-[15px] leading-relaxed mb-6">We are committed to safeguarding the privacy and security of your personal information. We employ industry-standard security measures to protect your data from unauthorized access, disclosure, alteration, or destruction.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">5. Changes to Terms and Conditions</h2>
<p class="text-[15px] leading-relaxed mb-6">We reserve the right to update or modify these terms and conditions at any time without prior notice. Any changes will be effective immediately upon posting on our website. It is your responsibility to review these terms periodically for any updates.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">6. Acceptance of Terms</h2>
<p class="text-[15px] leading-relaxed mb-4">By using our website and providing your personal information, you acknowledge that you have read, understood, and agreed to these terms and conditions.</p>
<p class="text-[15px] leading-relaxed mb-4">Please note, carriers are not liable for delayed or undelivered messages.</p>
<p class="text-[15px] leading-relaxed mb-6">As always, message and data rates may apply for messages sent to you from us and to us from you. You will receive 1&ndash;2 automated messages to help us set up your initial appointment. For questions about your text plan or data plan, contact your wireless provider. For privacy-related inquiries, please refer to our <a href="/privacy-policy/" class="text-brand-primary font-semibold hover:underline">Privacy Policy</a>.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">7. Website Accessibility</h2>
<p class="text-[15px] leading-relaxed mb-4">At Search and Locate Detective Agency, we are committed to ensuring that our website is accessible to all individuals, including those with disabilities. We strive to adhere to accessibility standards and guidelines to provide an inclusive online experience for everyone.</p>
<p class="text-[15px] leading-relaxed mb-4">While we make every effort to maintain a fully accessible website, we acknowledge that there may be instances where certain areas or features may not be fully accessible to individuals with disabilities. If you encounter any accessibility barriers, please inform us promptly.</p>
<p class="text-[15px] leading-relaxed mb-6">Please contact us at <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a> to report any accessibility issues or provide feedback on how we can improve. Your input is invaluable to us as we work to ensure all users have equal access to the information and services we provide.</p>

<p class="text-[15px] leading-relaxed mb-2">If you have any questions or concerns about our terms and conditions, please contact us at <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a>.</p>
<p class="text-[15px] leading-relaxed mb-4 italic">Thank you for choosing Search and Locate Detective Agency! We look forward to helping you achieve your investigation goals.</p>
<p class="text-[15px] font-semibold">&mdash; Search and Locate Management</p>
""",
    },
    "disclaimer": {
        "title": "Disclaimer | Search & Locate Detective Agency",
        "meta": "Disclaimer for Search and Locate Detective Agency private investigation services in Maryland. Read about the scope and limitations of information provided.",
        "h1": "Disclaimer",
        "body_html": """
<p class="text-[16px] leading-relaxed mb-6">The information provided by <strong>Search and Locate Detective Agency</strong> on this website is for general informational purposes only. All information on the site is provided in good faith; however, we make no representation or warranty of any kind, express or implied, regarding the accuracy, adequacy, validity, reliability, availability, or completeness of any information on the site.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Professional Licensing &amp; Scope</h2>
<p class="text-[15px] leading-relaxed mb-6">Search and Locate Detective Agency is a licensed private investigation firm operating in the State of Maryland. Our services are provided in accordance with applicable Maryland state laws and licensing requirements. Information about our services described on this website reflects services typically performed; specific case work is subject to client agreement, case feasibility, and applicable law.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Not Legal Advice</h2>
<p class="text-[15px] leading-relaxed mb-6">Nothing on this website constitutes <strong>legal advice</strong>. Our investigators are not attorneys, and information provided here, in consultations, or in reports does not establish an attorney-client relationship. If you require legal advice or representation, please consult with a qualified attorney. We are pleased to coordinate with your existing legal counsel on case-related matters.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Investigation Outcomes</h2>
<p class="text-[15px] leading-relaxed mb-6">While we apply professional standards, advanced techniques, and our years of experience to every case, <strong>no investigation can be guaranteed to produce specific results</strong>. Surveillance subjects may not behave as anticipated, public records may be incomplete, and certain information may be legally restricted. We will always communicate honestly about what evidence we are and are not able to gather for your case.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Use of Information</h2>
<p class="text-[15px] leading-relaxed mb-6">Any reports, photographs, video, or other materials produced as part of an investigation are provided to the client for the agreed-upon purpose. Clients are responsible for ensuring their use of investigative materials complies with applicable laws, including privacy, evidentiary, and admissibility requirements. We do not condone the use of any information we provide for harassment, stalking, or unlawful purposes.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">External Links</h2>
<p class="text-[15px] leading-relaxed mb-6">This website may contain links to other websites or content belonging to or originating from third parties. Such external links are not investigated, monitored, or checked for accuracy or completeness by us. We do not warrant or assume any responsibility for the accuracy or reliability of any information offered by third-party sites.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Testimonials &amp; Case Examples</h2>
<p class="text-[15px] leading-relaxed mb-6">Any testimonials or case descriptions on this website reflect individual experiences. Results and outcomes vary case by case based on facts and circumstances. Past performance is not a guarantee of future results.</p>

<h2 class="font-heading font-bold text-[22px] uppercase mt-10 mb-4">Contact Us</h2>
<p class="text-[15px] leading-relaxed mb-2">If you have questions about this disclaimer, please contact us:</p>
<div class="bg-brand-gray border-l-4 border-brand-primary p-5 mb-6 text-[15px]">
<p><strong>Search and Locate Detective Agency</strong></p>
<p>Address: 163 Mitchells Chance Rd, Edgewater, MD 21037</p>
<p>Email: <a href="mailto:pi@searchandlocate.com" class="text-brand-primary font-semibold hover:underline">pi@searchandlocate.com</a></p>
<p>Phone: <a href="tel:+14103535656" class="text-brand-primary font-semibold hover:underline">410-353-5656</a></p>
</div>

<p class="text-[14px] italic text-gray-600">This disclaimer was last updated on 2026-05-27.</p>
""",
    },
}


def render(slug, page):
    url = f"https://searchandlocate.com/{slug}/"
    breadcrumb_label = page["h1"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page["title"]}</title>
<meta name="description" content="{page["meta"]}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/webp" href="/assets/favicons/favicon-300.webp">
<link rel="apple-touch-icon" href="/assets/favicons/favicon-300.webp">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["meta"]}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Search &amp; Locate Detective Agency">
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
.legal-body a {{ color: #D6B45E; }}
.legal-body a:hover {{ text-decoration: underline; }}
</style>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"WebPage","name":{json_str(page["title"])},"url":"{url}","isPartOf":{{"@type":"WebSite","url":"https://searchandlocate.com/","name":"Search & Locate Detective Agency"}},"publisher":{{"@id":"https://searchandlocate.com/#organization"}}}}
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://searchandlocate.com/"}},{{"@type":"ListItem","position":2,"name":{json_str(breadcrumb_label)},"item":"{url}"}}]}}
</script>
</head>
<body class="bg-brand-white">

<div class="bg-brand-black text-white py-2 px-4 text-sm font-body"><div class="max-w-7xl mx-auto flex justify-end items-center space-x-6"><div class="flex items-center space-x-2"><i class="fa-solid fa-phone text-brand-primary"></i><a href="tel:+14103535656" class="hover:text-brand-primary">410-353-5656</a></div><div class="flex items-center space-x-2"><i class="fa-solid fa-envelope text-brand-primary"></i><a href="mailto:pi@searchandlocate.com" class="hover:text-brand-primary">pi@searchandlocate.com</a></div><div><a href="https://www.facebook.com/searchandlocate" aria-label="Facebook" rel="noopener" target="_blank"><i class="fa-brands fa-facebook-f hover:text-brand-primary cursor-pointer"></i></a></div></div></div>

<header class="bg-brand-white sticky top-0 z-40 shadow-sm relative h-20"><div class="max-w-7xl mx-auto h-full flex justify-end items-center px-4"><nav class="flex items-center space-x-8 font-heading font-semibold text-lg text-brand-black" aria-label="Main navigation"><a href="/" class="hover:text-brand-primary uppercase">Home</a><a href="/about-us/" class="hover:text-brand-primary uppercase">About Us</a><a href="/services/" class="hover:text-brand-primary uppercase">Services</a><a href="/contact/" class="btn-gold-cut px-8 py-2 text-sm">Contact</a></nav></div><div class="absolute top-0 left-0 w-full h-full pointer-events-none"><div class="max-w-7xl mx-auto relative h-full"><div class="absolute -top-10 left-10 pointer-events-auto"><a href="/"><img src="/assets/logo/sandl-logo.png" alt="Search and Locate Detective Agency badge logo" class="w-36 drop-shadow-lg"></a></div></div></div></header>

<section class="bg-brand-gray py-16 px-4 border-b border-gray-200">
<div class="max-w-7xl mx-auto pl-[250px] md:pl-[300px]">
<h1 class="font-heading font-bold text-brand-black text-[40px] leading-tight uppercase">{page["h1"]}</h1>
<div class="w-16 h-1 bg-brand-primary mt-4"></div>
</div>
</section>

<nav class="bg-brand-white py-3 px-4 text-sm font-body border-b border-gray-100" aria-label="Breadcrumb"><div class="max-w-7xl mx-auto"><ol class="flex items-center space-x-2 text-gray-600"><li><a href="/" class="hover:text-brand-primary">Home</a></li><li><i class="fa-solid fa-chevron-right text-[10px]"></i></li><li aria-current="page" class="text-brand-black font-medium">{breadcrumb_label}</li></ol></div></nav>

<main class="py-16 px-4 bg-brand-white">
<article class="max-w-4xl mx-auto legal-body">
{page["body_html"]}
</article>
</main>

<footer class="bg-[#fcfcfc] border-t border-gray-200 pt-16 relative" style="background-image:radial-gradient(#e5e5e5 1px,transparent 1px);background-size:20px 20px"><div class="max-w-7xl mx-auto px-4 grid grid-cols-1 md:grid-cols-4 gap-8 pb-12 relative z-10"><div class="flex justify-center md:justify-start"><img src="/assets/logo/sandl-logo.png" alt="Search and Locate Detective Agency badge logo" class="w-32 drop-shadow-md"></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Useful Links</h4><ul class="font-body text-brand-black space-y-3 text-[14px]"><li><a href="/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Home</a></li><li><a href="/about-us/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> About Us</a></li><li><a href="/services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Services</a></li><li><a href="/contact/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Contact</a></li></ul></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Services</h4><ul class="font-body text-brand-black space-y-3 text-[14px]"><li><a href="/services/surveillance/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Surveillance</a></li><li><a href="/services/investigations/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Investigations</a></li><li><a href="/services/process-legal-services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Process &amp; Legal</a></li><li><a href="/services/automobile-accident-investigation-services/" class="hover:text-brand-primary flex items-center"><i class="fa-regular fa-circle-dot text-[8px] mr-2 text-brand-primary"></i> Accident Investigations</a></li></ul></div><div><h4 class="font-heading font-semibold text-[18px] mb-6 uppercase">Contact Us</h4><ul class="font-body text-brand-black space-y-4 text-[14px]"><li class="flex items-start"><i class="fa-solid fa-phone text-brand-primary mt-1 mr-3"></i><a href="tel:+14103535656" class="hover:text-brand-primary">410-353-5656</a></li><li class="flex items-start"><i class="fa-solid fa-envelope text-brand-primary mt-1 mr-3"></i><a href="mailto:pi@searchandlocate.com" class="hover:text-brand-primary">pi@searchandlocate.com</a></li><li class="flex items-start"><i class="fa-solid fa-location-dot text-brand-primary mt-1 mr-3"></i><span>163 Mitchells Chance Rd<br>Edgewater, MD 21037</span></li></ul></div></div><div class="bg-brand-primary border-t-4 border-brand-black/10 py-4 px-4 text-brand-black font-body text-[13px] relative z-10"><div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center"><p>Copyright &copy; 2026 - <strong>Search &amp; Locate Detective Agency</strong> - All Rights Reserved.</p><div class="space-x-4 mt-2 md:mt-0"><a href="/privacy-policy/" class="hover:underline">Privacy Policy</a><span>|</span><a href="/accessibility/" class="hover:underline">Accessibility</a><span>|</span><a href="/terms-and-conditions/" class="hover:underline">Terms</a><span>|</span><a href="/disclaimer/" class="hover:underline">Disclaimer</a></div></div></div></footer>
</body>
</html>
"""


def json_str(s):
    import json
    return json.dumps(s)


def main():
    for slug, page in PAGES.items():
        out_dir = ROOT / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        out_file.write_text(render(slug, page))
        print(f"  wrote {out_file.relative_to(ROOT)}")
    print(f"\nGenerated {len(PAGES)} legal pages.")


if __name__ == "__main__":
    main()
