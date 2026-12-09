#!/usr/bin/env python3
"""Builds nights-of-lights.html. FAQ text lives in ONE place so the visible FAQ
and the FAQPage schema always match word-for-word."""
import json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))

BASE = "https://watchstaugustine.com"
URL = BASE + "/nights-of-lights"
OG = BASE + "/images/nights-of-lights-og.jpg"
MODIFIED = "2026-11-28"

FAQ = [
 ("What is Nights of Lights in St. Augustine?",
  "Nights of Lights is St. Augustine, Florida's annual holiday lights festival. About three million small white lights decorate Historic Downtown, mostly around the Plaza de la Constitución and along the bayfront. The festival began in 1993, and the 2026–2027 season is billed as the 33rd."),
 ("When is Nights of Lights 2026–2027?",
  "Nights of Lights 2026–2027 runs nightly from Saturday, November 21, 2026, through Monday, January 18, 2027. It opened with Light-Up! Night on November 21, when the lights were switched on at about 6:30 p.m."),
 ("What time do the Nights of Lights turn on each night?",
  "The lights come on at dusk, around 5:30 p.m., every night of the season. According to Visit St. Augustine, they stay on until at least 2:00 a.m."),
 ("Is Nights of Lights free?",
  "Yes. Walking downtown to see the lights is free. Trolley, boat, carriage, and helicopter tours charge a fee, and downtown parking costs money unless you use a free park-and-ride shuttle lot."),
 ("Where is the best place to see the Nights of Lights?",
  "The Plaza de la Constitución has the biggest concentration of lights, plus the gazebo and the main Christmas tree. Other top spots are the Bridge of Lions sidewalks, King Street past the Lightner Museum and Flagler College, and the bayfront along Avenida Menendez."),
 ("Where should I park for Nights of Lights?",
  "On free shuttle days, park at a free lot (St. Johns County Health Department at 200 San Sebastian View, Broudy's Lot at 198 West King Street, or the San Marco Lot at 301 San Marco Avenue) and ride the free shuttle to the Visitor Information Center. The downtown parking garage costs $20 per day, or $40 after 1:00 p.m. on shuttle days. Nearby neighborhoods are resident-only parking, with a $100 fine. Nights of Lights is a walking event and is not meant to be driven through."),
 ("Which days does the free Nights of Lights shuttle run in 2026–2027?",
  "The free park-and-ride shuttle runs 1:00 to 11:00 p.m. on November 27 and 28; December 4, 11, 12, 13, 18 through 24, and 26 through 31; and January 1 and 2. It also ran 4:00 to 11:00 p.m. on Light-Up! Night (November 21) and runs 8:00 a.m. to 11:00 p.m. on December 5, the day of the Christmas Parade."),
 ("Is there a free bus from St. Augustine Beach to Nights of Lights?",
  "Yes. The free STAR Beach Shuttle runs during Nights of Lights. Park free at the St. Johns County Pier (350 A1A Beach Boulevard), the A Street lot (20 A Street), or St. Augustine Beach City Hall (2200 A1A S). After 3:00 p.m. the bus loops Anastasia Island only, 5:00 to 9:00 p.m. Sunday through Thursday and 5:00 to 11:00 p.m. Friday and Saturday. Get off at Stop #3 and walk across the Bridge of Lions into downtown. It does not run on New Year's Eve."),
 ("When is the least crowded time to see Nights of Lights?",
  "Weeknights (Monday through Thursday) are the least crowded. The busiest dates are Light-Up! Night (November 21), the Christmas Parade (December 5), the Regatta of Lights (December 12), and the weekends and holiday week in late December."),
 ("Can I watch Nights of Lights live online?",
  "Yes. Watch St. Augustine shows free public live cameras of the Bridge of Lions, Matanzas Bay, the downtown skyline, and the Castillo de San Marcos. After dusk you can see the Nights of Lights on them from anywhere, with no sign-up."),
]

def faq_html():
    out = []
    for i, (q, a) in enumerate(FAQ):
        out.append(f'''      <div class="faq-item">
        <h3><button class="faq-question" aria-expanded="false" aria-controls="faq-a{i}" id="faq-q{i}">{html.escape(q)}<span class="faq-toggle" aria-hidden="true">+</span></button></h3>
        <div class="faq-answer" id="faq-a{i}" role="region" aria-labelledby="faq-q{i}" hidden>
          <p>{html.escape(a)}</p>
        </div>
      </div>''')
    return "\n".join(out)

LOC_DOWNTOWN = {
  "@type": "Place", "name": "Historic Downtown St. Augustine",
  "address": {"@type": "PostalAddress", "streetAddress": "22 King Street",
              "addressLocality": "St. Augustine", "addressRegion": "FL",
              "postalCode": "32084", "addressCountry": "US"},
  "geo": {"@type": "GeoCoordinates", "latitude": 29.8921, "longitude": -81.3115}
}
CITY = {"@type": "GovernmentOrganization", "@id": URL + "#city", "name": "City of St. Augustine", "url": "https://citystaug.com/nightsoflights"}

def sub(name, start, end, desc, place):
    return {"@type": "Event", "name": name, "startDate": start, "endDate": end,
            "description": desc, "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "location": place, "isAccessibleForFree": True, "image": [OG]}

graph = [
 {"@type": "Organization", "@id": BASE + "/#organization", "name": "Watch St. Augustine",
  "alternateName": "WatchStAugustine", "url": BASE + "/",
  "logo": {"@type": "ImageObject", "url": "https://assets.cdn.filesafe.space/8yzojm3WV1TpigXrdMV6/media/6a3457d21c5d711b357049f3.png", "width": 1200, "height": 630},
  "description": "Watch St. Augustine is an independent guide that gathers free, public live cameras of St. Augustine, Florida into one page.",
  "contactPoint": {"@type": "ContactPoint", "email": "hello@watchstaugustine.com", "contactType": "customer service", "availableLanguage": "English"}},
 {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Watch St. Augustine",
  "publisher": {"@id": BASE + "/#organization"}, "inLanguage": "en-US"},
 {"@type": "WebPage", "@id": URL + "#webpage", "url": URL,
  "name": "Nights of Lights 2026–2027 St. Augustine: Dates, Parking, Live Cams",
  "description": "Complete guide to St. Augustine's Nights of Lights 2026–2027: dates, light times, free shuttle days, parking, best viewing spots, and free live cameras.",
  "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": URL + "#event"},
  "mainEntity": {"@id": URL + "#event"}, "primaryImageOfPage": OG,
  "datePublished": MODIFIED, "dateModified": MODIFIED, "inLanguage": "en-US",
  "breadcrumb": {"@id": URL + "#breadcrumb"},
  "speakable": {"@type": "SpeakableSpecification",
                "cssSelector": [".aeo-definition", ".hero h1", ".hero-sub", ".aeo-summary"]}},
 {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
   {"@type": "ListItem", "position": 2, "name": "Nights of Lights", "item": URL}]},
 {"@type": "Event", "@id": URL + "#event", "name": "St. Augustine Nights of Lights 2026–2027",
  "description": "St. Augustine's annual holiday lights festival. About three million white lights decorate Historic Downtown nightly from dusk, concentrated around the Plaza de la Constitución and the bayfront. Free to view on foot.",
  "startDate": "2026-11-21T17:30:00-05:00", "endDate": "2027-01-18T23:59:00-05:00",
  "eventSchedule": {"@type": "Schedule", "startDate": "2026-11-21", "endDate": "2027-01-18",
                    "repeatFrequency": "P1D", "startTime": "17:30:00", "endTime": "02:00:00",
                    "scheduleTimezone": "America/New_York"},
  "eventStatus": "https://schema.org/EventScheduled",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "isAccessibleForFree": True, "image": [OG], "location": LOC_DOWNTOWN,
  "organizer": CITY,
  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
             "availability": "https://schema.org/InStock", "url": "https://citystaug.com/nightsoflights",
             "validFrom": "2026-07-09"},
  "subEvent": [
   sub("Light-Up! Night 2026", "2026-11-21T16:00:00-05:00", "2026-11-21T19:30:00-05:00",
       "Opening night of Nights of Lights with live music and the lighting ceremony at about 6:30 p.m.",
       {"@type": "Place", "name": "Plaza de la Constitución", "address": LOC_DOWNTOWN["address"]}),
   sub("Surf Illumination 2026", "2026-11-22T15:30:00-05:00", "2026-11-22T19:00:00-05:00",
       "St. Augustine Beach's beachside holiday lighting at St. Johns County Pier Park.",
       {"@type": "Place", "name": "St. Johns County Pier Park", "address": {"@type": "PostalAddress", "streetAddress": "350 A1A Beach Boulevard", "addressLocality": "St. Augustine Beach", "addressRegion": "FL", "postalCode": "32080", "addressCountry": "US"}}),
   sub("St. Augustine Christmas Parade 2026", "2026-12-05T09:00:00-05:00", "2026-12-05T10:30:00-05:00",
       "Annual holiday parade through Historic Downtown St. Augustine.", LOC_DOWNTOWN),
   sub("Regatta of Lights 2026", "2026-12-12T18:00:00-05:00", "2026-12-12T20:00:00-05:00",
       "Parade of lighted boats on Matanzas Bay.",
       {"@type": "Place", "name": "Matanzas Bay, St. Augustine", "address": {"@type": "PostalAddress", "addressLocality": "St. Augustine", "addressRegion": "FL", "addressCountry": "US"}}),
   sub("St. Augustine Beach New Year's Eve Fireworks 2026", "2026-12-31T20:30:00-05:00", "2026-12-31T21:00:00-05:00",
       "New Year's Eve fireworks show at the St. Augustine Beach pier.",
       {"@type": "Place", "name": "St. Johns County Ocean & Fishing Pier", "address": {"@type": "PostalAddress", "streetAddress": "350 A1A Beach Boulevard", "addressLocality": "St. Augustine Beach", "addressRegion": "FL", "postalCode": "32080", "addressCountry": "US"}}),
  ]},
 {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [
   {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]
schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
out = tpl.replace("{{SCHEMA}}", schema).replace("{{FAQ}}", faq_html())
open(os.path.join(HERE, "nights-of-lights-full.html"), "w", encoding="utf-8").write(out)
print("built", len(out), "bytes")
