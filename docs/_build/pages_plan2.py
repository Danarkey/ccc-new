from ccc import *

PLANNER_DOC = dict(title='Event planner resources', meta='Spec sheets, floorplans, capacity charts and bid support, in one place.', action='Planner resources', href='@plan/planner-resources')
GIVE_BACK = lambda: cta_band('Give back during your event', 'Add community impact to your event with reef, turtle and rainforest programs.', 'ph:Reconciliation artwork', 'Make an impact',
                             [('Community engagement', '@about/community'), ('Contact the team', '@contact', 'link-light')])
SUPPORT = [dict(variant='soft', num=1, title='Food &amp; Beverage', text='Menus built around local produce.', link=('Explore menus', '@plan/menus')),
           dict(variant='soft', num=2, title='Audio Visual', text='Staging, lighting and streaming.', link=('Explore AV', '@plan/audio-visual')),
           dict(variant='soft', num=3, title='Event Funding Support', text='See how the Centre can help bring your event to Cairns.', link=('Explore funding', '@plan/event-funding'))]
OTHER_WAYS = {
    'conventions': ('Conventions', 'ph:', '@plan/conventions'), 'exhibitions': ('Exhibitions', 'ph:', '@plan/exhibitions'),
    'meetings': ('Meetings &amp; seminars', 'trinity-lounge', '@plan/meetings'), 'gala': ('Gala dinners', 'show-dancers', '@plan/gala-dinners'),
    'concerts': ('Concerts', 'poster-ten-tenors', '@plan/concerts')}

def other_ways(skip):
    return tiles([v for k, v in OTHER_WAYS.items() if k != skip], 'Other ways to host', cols=4)

def produce_map():
    cats = {'Fruit &amp; veg': '#3C9A5F', 'Seafood': '#1B6FB3', 'Coffee &amp; tea': '#8A5A2B', 'Beef &amp; dairy': '#E08A2E', 'Native foods': '#A6366E'}
    producers = [('[Producer name]', 'Atherton Tablelands', 'Coffee &amp; tea', 20, 47, '[48 km]'), ('[Producer name]', 'Mareeba', 'Beef &amp; dairy', 27, 39, '[00 km]'),
                 ('[Producer name]', 'Atherton Tablelands', 'Fruit &amp; veg', 37, 63, '[00 km]'), ('[Producer name]', 'Daintree', 'Native foods', 48, 12, '[00 km]'),
                 ('[Producer name]', 'Tablelands', 'Seafood', 54, 22, '[00 km]'), ('[Producer name]', 'Gordonvale', 'Fruit &amp; veg', 60, 65, '[00 km]'),
                 ('[Producer name]', 'Innisfail', 'Fruit &amp; veg', 66, 70, '[00 km]'), ('[Producer name]', 'Coral Sea', 'Seafood', 70, 85, '[00 km]'),
                 ('[Producer name]', 'Port Douglas', 'Seafood', 80, 60, '[00 km]'), ('[Producer name]', 'Kuranda', 'Native foods', 50, 47, '[00 km]')]
    return page('plan/local-produce-map', 'Local produce map', 'plan/local-produce-map.html', 'plan', 'CCC_produce_map_concept_v2', group='Plan',
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Menus', 'plan/menus'), ('Local produce map', 'plan/local-produce-map')], body=[
        hero('From the Tablelands<br><em>to the Coral Sea.</em>', 'Explore the farms, fisheries and makers behind our menus, and see what is in season now.', 'rainforest-river-aerial', 'Food &amp; beverage',
             [('Explore the map', '#the-map'), ('Download the menu', '#')]),
        jump_pills([('The map', '#the-map'), ('In season', '#in-season'), ('On the menu', '#on-the-menu'), ('First Nations ingredients', '#first-nations-ingredients')]),
        stats([('22', 'places on the map'), ('[00 km]', 'average distance to the Centre'), ('[00%]', 'of menu ingredients from Tropical North Queensland'), ('[00]', 'Supply Nation certified suppliers')], 'panel'),
        produce_atlas('Explore the region&rsquo;s produce', 'From the Tablelands to the Coral Sea, select a place on the map to see what grows, is caught or is made there.', id='the-map'),
        season_chart([('Fruit &amp; veg', '#3C9A5F', [(0, 11, False), (0, 1, True), (8, 11, True)]), ('Seafood', '#1B6FB3', [(0, 11, False), (3, 8, True)]),
                      ('Coffee &amp; tea', '#8A5A2B', [(3, 9, False), (4, 7, True)]), ('Beef &amp; dairy', '#E08A2E', [(0, 11, False)]), ('Native foods', '#A6366E', [(0, 11, False), (8, 11, True)])],
                     intro='See what is at its best through the year, and plan your menu around it.', now=10, id='in-season',
                     note_='Lighter bar = available, darker bar = peak. Illustrative only: seasons to be confirmed with the culinary team.'),
        cards([dict(img='ph:Dish photo', badge=c, title='[Dish name]', text='Made with [ingredient] from [Producer], [Region].', link=('See on the menu', '@plan/menus')) for c in ('Starter', 'Main', 'Dessert')],
              3, 'See it on the menu', 'Follow an ingredient from the farm to your event.', id='on-the-menu', variant='tall'),
        split('Native ingredients and suppliers', 'Burii, created with Professor Henrietta Marrie, draws on native Australian ingredients and seasonal knowledge, with suppliers certified through Supply Nation.',
              'ph:Reconciliation artwork', 'First Nations ingredients', bullets=['Native ingredients flagged on the map [to confirm]', 'First Nations suppliers highlighted [to confirm]'],
              btns=[('Explore Burii', '@about/burii', 'link')], reverse=True, tone='flat', id='first-nations-ingredients'),
        cta_band('Explore our menu', 'See the full menu, built around local, seasonal produce.', 'ph:Photo', 'Our menus', [('Download the menu (PDF)', '#'), ('Plan an event', '@plan', 'link-light')]),
        newsletter(),
        note('Concept only: the map uses the places and produce from the live produce map; distances, other counts, seasons and dishes are placeholders.'),
        enquiry(),
    ])

def funding():
    return page('plan/event-funding', 'Event funding support', 'plan/event-funding.html', 'plan', 'CCC_funding_concept_v2', group='Plan', body=[
        hero('Funding to help bring<br><em>your event to Cairns.</em>', "Bid support from Business Events Cairns &amp; Great Barrier Reef, plus State and Federal programs. We'll help you find the fit.",
             'esplanade-sculptures-sunset', 'Event funding support', [('Check your eligibility', '#check'), ('Talk to our team', '@contact')],
             stats_=[('Up to $50K', 'bid support per event'), ('Year-round', 'eligibility, incl. peak season'), ('3 levels', 'local, State and Federal'), ('1 team', 'to guide you')]),
        intro_split("Funding can be the difference when you're bidding for a conference.",
                    ['The Business Events Cairns &amp; Great Barrier Reef Bid Support Program now offers up to $50,000 per event, with eligibility extended to year-round bookings, including peak season. [Confirm current terms.]',
                     'State and Federal programs from Tourism and Events Queensland and Tourism Australia may also support eligible events. Our team can help you check what applies.'], 'h2 plain', label='Why it matters'),
        cards([dict(variant='plain', label='Local', title='Business Events Cairns &amp; Great Barrier Reef Bid Support Program', text='Up to $50,000 per event, available year-round including peak season. [Confirm current terms.]', link=('Learn more', '#')),
               dict(variant='plain', label='State', title='Tourism and Events Queensland', text='Queensland Government partner funding for eligible business events. [Details to confirm.]', link=('Learn more', '#')),
               dict(variant='plain', label='Federal', title='Tourism Australia and Business Events Australia', text='Federal programs, including bid support for eligible events. [Details to confirm.]', link=('Learn more', '#')),
               dict(variant='plain', label='Local', title='Cairns Regional Council', text='Has supported bids in partnership with Business Events Cairns &amp; Great Barrier Reef. [Details to confirm.]', link=('Ask our team', '@contact'))],
              2, 'Funding programs', 'Support is available at local, State and Federal level. Eligibility varies by program.'),
        checker('Check what you may be eligible for', "Tell us about your event and we'll point you to programs that may apply. [Concept: indicative only.]",
                [('Event type', ['Conference', 'Exhibition', 'Meeting', 'Gala dinner']), ('Delegates', ['1,200', 'Under 300', '300 to 800', '800 to 1,500', '1,500+']), ('Year', ['2028', '2026', '2027', '2029'])]).replace('<section class="c-checker"', '<section id="check" class="c-checker"'),
        cards([dict(img='plenary-conference-screens', badge='Queensland Government + Bid Fund', title='ANZCA Annual Scientific Meeting 2025', text='Supported by Queensland Government Partner Funding and the Business Events Cairns &amp; Great Barrier Reef Bid Fund.', link=('Read the case study', '@news-media/case-study')),
               dict(img='ph:', badge='Council-funded', title='24th APOA Congress 2025', text='About 1,500 delegates, secured with funding from Cairns Regional Council.', link=('Read the case study', '@news-media/case-study')),
               dict(img='ph:', badge='Business Events Australia', title='Viruses of Microbes 2024', text='The first time the conference has been held outside Europe.', link=('Read the case study', '@news-media/case-study'))],
              3, "Events we've helped bring to Cairns", 'See how funding and bid support made a difference.'),
        docs([PLANNER_DOC], tint=True),
        faq([('Who is eligible for funding?', "[Answer to confirm: event type, size, dates, and the program's own criteria.]"), ('How much funding is available?', '[Answer to confirm.]'),
             ('When should we apply?', '[Answer to confirm.]'), ('Can we combine programs?', '[Answer to confirm.]')], 'Funding FAQs'),
        GIVE_BACK(),
        tip_band('Talk to us early', 'Funding applications often start before the booking. (07) 4042 4200', [('Talk to our team', '@contact')]),
        note("Concept only: program details are from the Centre's website and news; amounts, eligibility and wording are to be confirmed."),
        enquiry(),
    ])

INDUSTRIES = [
    ('Tourism', 'tourism', 'cairns-marina-aerial', 'Two World Heritage areas, the Wet Tropics Rainforest and the Great Barrier Reef, bring 2.4 million visitors a year and support 24,000 jobs.'),
    ('Health and life sciences', 'health', 'ph:Photo: life sciences', 'Tropical forest science, biopharmaceuticals, tropical health and natural resource management, led by James Cook University and the Australian Tropical Herbarium.'),
    ('Tropical health', 'health', 'ph:Photo: tropical health', 'Home to the Australian Institute of Tropical Health and Medicine, researching infectious diseases, biosecurity and health in remote communities.'),
    ('Education and training', 'education', 'ph:Photo: education', 'From primary to tertiary and industry training, with James Cook University, CQUniversity, the Great Barrier Reef International Marine College and TAFE North.'),
    ('Marine services', 'marine', 'ph:Photo: shipyard', 'A marine precinct with three shipyards, HMAS Cairns and Defence contractors, plus the reef fleet, superyachts and cruise ships.'),
    ('Aviation', 'marine', 'industry-aviation', "An emerging sector, with Hawker Pacific's avionics workshop, Cobham Aviation Services and the CQUniversity Aviation Campus at Cairns Airport."),
    ('Agribusiness', 'agri', 'ph:Photo: tea plantation', 'Worth $1 billion a year to the region, from sugar, cattle and tropical fruit to a growing coffee, chocolate and wine scene.'),
    ('Renewable energy', 'renewables', 'ph:Photo: solar panels', 'Solar, wind and biomass resources, with more than 100 businesses working from household to utility-scale projects.'),
]

def key_industries():
    return page('plan/key-industries', 'Key industries', 'plan/key-industries.html', 'plan', 'CCC_key_industries_concept_v1', group='Plan', body=[
        hero('The industries<br><em>powering Cairns.</em>', 'Tourism, marine, health, education, agriculture and more: a regional hub built for conferences and collaboration.', 'cairns-esplanade-aerial', 'Key industries',
             [('Explore the industries', '#explore-the-industries')]),
        section('jump-pills', '<div class="c-pills" data-filter="industry-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('All industries', 'all'), ('Tourism', 'tourism'), ('Health &amp; science', 'health'), ('Education', 'education'), ('Marine &amp; aviation', 'marine'), ('Agribusiness', 'agri'), ('Renewables', 'renewables')]) + '</div>', label='Filter industries'),
        intro_split('A regional centre with global strengths', 'Cairns brings together strengths in tourism, marine, health, education, agriculture and advanced manufacturing, which makes it a natural base for conferences, trade events and business collaboration. [Intro copy to confirm.]', 'h2 plain'),
        stats([('2.4M', 'visitors a year'), ('24,000', 'tourism jobs'), ('$3.1B', 'to the economy from tourism'), ('$1B', 'agribusiness a year'), ('100+', 'renewable energy businesses'), ('3', 'shipyards in the marine precinct')], 'panel'),
        cards([dict(img=im, badge=n.upper() if False else n, title=n, text=tx, link=('More information', '@plan/key-industries/life-marine-science' if i == 1 else '#'), cats=c) for i, (n, c, im, tx) in enumerate(INDUSTRIES)],
              2, 'Explore the industries', 'What drives the Cairns economy, and the experts you can bring together.', id='explore-the-industries', grid_id='industry-grid'),
        cta_band('Bring your industry to Cairns', 'Connect with local experts, research institutions and businesses, and give your delegates a destination they will remember.', False, 'Host your industry event',
                 [('Plan your event', '@contact/sales-enquiry'), ('Conventions', '@plan/conventions', 'link-light'), ('Rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        cards([dict(img='ph:', badge='Health &amp; science', title='International Bat Research Conference', text='[Case study blurb to add]', link=('Read the case study', '@news-media/case-study')),
               dict(img='ph:', badge='Tropical health', title='Communicable Diseases &amp; Immunisation Conference 2027', text='[Upcoming event blurb to add]', link=('Event details', '@whats-on/event-conference')),
               dict(img='ph:', badge='Aviation', title='RotorTech 2028', text='[Upcoming event blurb to add]', link=('Event details', '@whats-on/event-conference'))],
              3, 'Industry events held in Cairns', 'A few of the conferences that have chosen Cairns. [Confirm which events are cleared to feature.]', after='<div style="margin-top:18px">' + link('See all case studies', '@news-media/case-studies') + '</div>'),
        tip_band('Planning an industry event?', 'Talk to our team about bringing your industry to Cairns.', [('Start your enquiry', '@contact/sales-enquiry')]),
        note('Concept only: industry content is from the current site; items in brackets, photos and featured events are to be confirmed.'),
        enquiry(),
    ])

def key_industry():
    return page('plan/key-industries/life-marine-science', 'Life and marine science', 'plan/key-industries/life-marine-science.html', 'plan', 'CCC_key_industry_template_concept_v2',
                group='Key industry template', template='Key industries (CPT single)', elementor='Theme Builder > Single (Key industries CPT)',
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Key industries', 'plan/key-industries'), ('Life and marine science', 'plan/key-industries/life-marine-science')], body=[
        hero('Life and<br><em>marine science.</em>', 'Home to the Great Barrier Reef, and to researchers solving health challenges in the tropics and beyond.', 'cairns-marina-aerial', 'Key industries',
             [('Download the fact sheet', '#'), ('Plan an event', '@plan')]),
        section('jump-pills', '<nav class="c-pills" aria-label="Industries">' + ''.join(f'<a class="c-pill{" is-active" if l == "Life and marine science" else ""}" href="{"@plan/key-industries" if l == "All industries" else "#"}">{l}</a>' for l in
                ['All industries', 'Aviation', 'Agribusiness', 'Education', 'Life and marine science', 'Tourism', 'Tropical health', 'Renewable energy']) + '</nav>'),
        stats([('348,700 km²', 'the Great Barrier Reef, the largest living structure on Earth'), ('9,000+', 'marine species on the reef'), ('1,625', 'species of fish'), ('6 of 7', 'marine turtle species')], 'panel'),
        prose(['Cairns is a leading location for marine science research, with researchers producing discoveries that address health challenges in the tropics and beyond.',
               'The Great Barrier Reef was inscribed as a UNESCO World Heritage Site in 1981, and sits on ancient coral estimated at more than 20 million years old in places.',
               'It is home to around 3,000 mollusc species and 30 species of whales and dolphins, which makes Cairns a natural base for life and marine science meetings.'],
              'A global centre for marine science', aside=[('World Heritage', 'Inscribed 1981'), ('Coral age', '20 million years in places'), ('Research', 'Marine science and tropical health'), ('Host city', 'Cairns, Tropical North Queensland')]),
        quote('We have some of the best researchers and groups in the world based here in Cairns, and they are doing some amazing work.', 'Jamie Seymour, Associate Professor, AITHM, James Cook University', tint=True),
        logos(['James Cook University', '[Research institute]', '[Research institute]', '[Hospital and health service]', '[Marine park authority]'], 'Research strengths on our doorstep', '[Institutions and facilities to confirm]'),
        cards([dict(img='ph:', badge='Case study', title='Bat Research Conference', text='How the Centre supported a global research conference.', link=('Read the case study', '@news-media/case-study')),
               dict(img='ph:', badge='Media release', title='World Ecoacoustics Congress', text='Cairns wins the congress with James Cook University.', link=('Read more', '@news-media/media-releases')),
               dict(img='ph:', badge='Featured blog', title='BioEM 2026 research', text='Research on show at a Cairns conference.', link=('Read more', '@news-media/featured-blogs'))],
              3, 'Events that came to Cairns'),
        cards([dict(variant='plain', label='Key industry', title=a, text=b, link=('View industry', '#')) for a, b in
               [('Tropical health', 'Research and care shaped by the tropics.'), ('Tourism', 'A world-class visitor economy.'), ('Renewable energy', 'A growing regional hub.')]], 3, 'Explore other industries'),
        cta_band('Bring your life science event to Cairns', 'Talk to our team about the Centre, the destination and funding support.', 'ph:Photo', 'Host with us',
                 [('Start an enquiry', '@contact/sales-enquiry'), ('Download the fact sheet', '#', 'link-light')]),
        newsletter(),
        note('Concept only: template shown with Life and marine science (copy from the current site); the same layout serves all seven industries. Items in brackets to be confirmed.'),
        enquiry(),
    ])

def res(title, text, im, typ='PDF', action='Download'):
    return dict(variant='resource', img=im, badge=typ, title=title, text=text, link=(action, '#', 'down' if action == 'Download' else 'arrow'))

def planner_resources():
    return page('plan/planner-resources', 'Event planner resources', 'plan/planner-resources.html', 'plan', 'CCC_planner_resources_concept_v4', group='Plan', elementor='Page + Loop Grid (Resources CPT)', body=[
        hero('Everything you need<br><em>to plan with us.</em>', 'Fact sheets, floor plans, specifications and forms in one place.', 'plenary-conference-screens', 'Event planner resources',
             [('Download the planner pack', '#'), ('Event enquiry', '@contact/sales-enquiry')]),
        jump_pills([('Venue &amp; spaces', '#venue-spaces'), ('Technical &amp; production', '#technical-production'), ('Safety &amp; onsite', '#safety-onsite'), ('Marketing &amp; destination', '#marketing-destination'), ('Sustainability &amp; impact', '#sustainability-impact')]),
        cards([res('Floor plans &amp; capacities', 'Room-by-room floor plans with capacities by layout.', 'centre-3d-model'), res('Venue fact sheet', 'Key facts and figures for your committee at a glance.', 'centre-exterior-dusk'),
               res('Menus &amp; dietary options', 'Conference, function and canapé menus with dietary options.', 'food-canapes'), res('Accessibility guide', 'Access details and facilities for your delegates.', 'delegates-esplanade')],
              4, 'Venue &amp; spaces', 'Capacities, floor plans and the essentials for every room.', id='venue-spaces'),
        cards([res('Operations manual', 'How the Centre runs, from event set-up through to pack-out.', 'auditorium-stage'), res('AV guides', 'In-house AV, staging, lighting and connectivity.', 'av-control-desk'),
               res('Digital signage guide', 'Screen specs and lead times for your signage content.', 'plenary-conference-screens'), res('Loading dock &amp; deliveries', 'Dock access, vehicle limits and how to book a delivery.', 'industry-aviation')],
              4, 'Technical &amp; production', 'Specifications and guides for your production team.', id='technical-production'),
        cards([res('Venue induction', 'What crew and contractors need to know on arrival.', 'news-franchise-expo', 'Online', 'Start induction'), res('Emergency procedures', 'Evacuation routes, assembly points and who to call.', 'room-pre-function'),
               dict(res('Exhibitor resources', 'Exhibitor manual, stand specifications, power and freight.', 'exhibition-concourse'), link=('Download', '@plan/exhibitor-resources', 'down')),
               res('Event planning checklist', 'A timeline to keep your event on track, from enquiry to pack-out.', 'meeting-room-audience')],
              4, 'Safety &amp; onsite', 'What your team, contractors and exhibitors need before they arrive.', id='safety-onsite'),
        cards([res('Marketing support guide', 'How we help promote your event, from email to social.', 'conference-speaker'), res('Media library', 'Approved photos, video and logos for your promotion.', 'cairns-marina-aerial', 'Online', 'Browse library'),
               res('Key industry fact sheets', 'Facts and figures on Cairns and the business events industry.', 'conference-panel'), res('Destination &amp; supplier guide', 'Preferred suppliers, stays and getting to Cairns.', 'cairns-compact-city')],
              4, 'Marketing &amp; destination', 'Promote your event and help delegates make the most of Cairns.', id='marketing-destination'),
        cards([res('Greener Events Guide', 'Practical ways to cut waste and plan a more sustainable event.', 'rainforest-river-aerial'), res('Culture on Country Guide', 'Including First Nations culture respectfully in your program.', 'foyer-crocodile-art'),
               res('Events for Good Guide', 'Reef, turtle and rainforest programs that give back.', 'reef-turtle'),
               dict(help=True, title="Can't find what you need?", text='Our events team can send the right document or talk you through it.', link=('Contact the team', '@contact'))],
              4, 'Sustainability &amp; impact', "Plan an event that's good for the planet and the community.", id='sustainability-impact'),
        GIVE_BACK(),
        note('Concept only: documents listed are examples to confirm against what is available; items in brackets are to be confirmed.'),
        enquiry(),
    ])

def exhibitor_resources():
    return page('plan/exhibitor-resources', 'Exhibitor resources', 'plan/exhibitor-resources.html', 'plan', 'CCC_exhibitor_resources_concept_v1', group='Plan',
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Exhibitions', 'plan/exhibitions'), ('Exhibitor resources', 'plan/exhibitor-resources')], body=[
        hero('Ready to exhibit<br><em>in Cairns?</em>', 'Everything exhibitors need, from bump-in to bump-out.', 'plenary-conference-screens', 'Exhibitor resources', [('Download the exhibitor guide', '#'), ('Contact the team', '@contact')]),
        jump_pills([('Spaces', '#spaces'), ('Show timeline', '#show-timeline'), ('Documents', '#documents'), ('Services', '#services')]),
        stats([('1,470 sqm', 'flat floor in the Arena'), ('1,720 sqm', 'flat floor in the Auditorium'), ('30 booths', 'in the Mezzanine'), ('Drive-in', 'loading dock access')], 'panel', id='spaces'),
        step_cards([('Before', 'Booking, floor plan and stand approvals. [Details to confirm.]'), ('Bump-in', 'Loading dock access and arrival times.'), ('Show days', 'Power, Wi-Fi and on-site support.'), ('Bump-out', 'Pack down and departure.')],
                   'Exhibiting step by step', 'What to expect before, during and after your show.', id='show-timeline'),
        docs([dict(title='Exhibitor guide', meta='Everything in one place [PDF]'), dict(title='Floor plans', meta='Arena, Auditorium and Mezzanine [PDF]'),
              dict(title='Technical specifications', meta='Power, rigging and loading [PDF]'), dict(title='Bump-in and bump-out guide', meta='Access and timings [PDF]'),
              dict(title='Stand services order form', meta='Power, Wi-Fi, furniture [PDF]'), dict(title='Safety and compliance', meta='Rules for exhibitors [PDF]')],
             'Documents and forms', 'Download what you need for your stand.', cols=2, id='documents'),
        cta_band('Local stand builders and suppliers', 'Booths, furniture, theming, AV and event delivery from local suppliers across Cairns and the Great Barrier Reef.', 'ph:Photo', 'Exhibition services',
                 [('Find a supplier', '#'), ('Support services', '#', 'link-light')], id='services'),
        faq([('Can I drive vehicles or large items in?', 'Yes. Both the Arena and Auditorium have direct access from the loading dock, including for helicopters, vehicles, boats and prime movers. [Confirm sizes.]'),
             ('Is power and Wi-Fi available?', '[Answer to confirm.]'), ('Where can I park during bump-in?', '[Answer to confirm.]'), ('Who do I contact for my stand?', '[Answer to confirm.]')], 'Questions exhibitors ask'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
        enquiry(),
    ])

def event_type(id, mockup, nav, title, intro, label, hero_img, stats_, lede, paras, spaces_title, spaces_intro, space_cards, hosted_title, hosted, tip, faq_title, faqs, more_text, other_skip, docs_=None):
    return page(id, nav, f'{id}.html', 'plan', mockup, group='Event types', nav=nav, elementor='Page (event type template)', body=[
        hero(title, intro, hero_img, label, [('Request a proposal', '@contact/sales-enquiry'), ('Explore spaces', '@plan/rooms-and-spaces')], stats_=stats_),
        intro_split(lede, paras + [buttons([('Explore rooms and spaces', '@plan/rooms-and-spaces', 'dark')])], 'h2 plain', label='About the venue', h='p'),
        cards(space_cards, 4, spaces_title, spaces_intro, after='<div style="margin-top:22px">' + btn('Explore rooms and spaces', '@plan/rooms-and-spaces', 'dark') + '</div>'),
        cards(hosted, 3, hosted_title, 'See how other organisers made Cairns work.'),
        tip_band(tip[0], tip[1], [('Talk to our team', '@contact')]),
        cards(SUPPORT, 3, f'Support for your {nav.lower().rstrip("s")}'),
        docs_ or docs([PLANNER_DOC], tint=True),
        split('More than a venue', more_text, 'esplanade-sunset-reflection', btns=[('Why Cairns', '@plan/why-cairns', 'link')], tone='flat'),
        faq(faqs, faq_title),
        other_ways(other_skip),
        note('Concept only: capacities, case study details, copy and photos are placeholders to be confirmed.'),
        enquiry(),
    ])

def conventions():
    return event_type('plan/conventions', 'CCC_conventions_concept_v3', 'Conventions', 'Host your convention<br><em>in Cairns.</em>', 'A purpose-built plenary, flexible exhibition space and the tropics right outside the doors.',
        'Conventions', 'plenary-conference-screens', [('[2,500]', 'plenary delegates'), ('[0,000] sqm', 'exhibition space'), ('[00]', 'breakout rooms'), ('10 min', 'from the airport')],
        'Purpose-built for conferences and conventions, the Cairns Convention Centre is an ideal convention venue in one of the most desirable destinations in the world.',
        ["Looking to host a convention that's as memorable as it is seamless? The Cairns Convention Centre combines world-class facilities with an iconic tropical location, making it an ideal destination for national and international conventions of all sizes.",
         'Surrounded by two World Heritage-listed natural wonders and just minutes from the CBD, the Centre provides the perfect balance of business and leisure appeal for delegates, exhibitors, sponsors and speakers alike.',
         "Whether you're planning a multi-day industry convention, association conference, government summit or annual meeting, our experienced team will help you deliver a polished and impactful event from start to finish."],
        'Spaces for every part of your program', 'From the plenary to breakouts and receptions, flexible spaces under one roof.',
        [dict(img='plenary-conference-screens', title='Plenary Theatre', text='Keynotes and opening sessions', meta='Up to [2,500]', link=('View space', '#')),
         dict(img='ph:', title='Exhibition Hall', text='Trade floor and sponsors', meta='[0,000] sqm', link=('View space', '#')),
         dict(img='ph:', title='Meeting rooms', text='Breakouts and committees', meta='[00] rooms', link=('View space', '#')),
         dict(img='trinity-lounge', title='Trinity Room', text='Gala dinners and receptions', meta='Up to 500 guests', link=('View space', '@plan/rooms/trinity-rooms'))],
        "Conventions we've hosted",
        [dict(img='plenary-conference-screens', badge='Local government', title='ALGA Roads Congress 2026', text='[delegates &middot; days &middot; key result]', link=('Read the case study', '@news-media/case-study')),
         dict(img='ph:', badge='Research', title='20th International Bat Research Conference', text='[delegates &middot; days &middot; key result]', link=('Read the case study', '@news-media/case-study')),
         dict(img='ph:', badge='Coming June 2027', title='Communicable Diseases &amp; Immunisation Conference 2027', text='[delegates &middot; days &middot; key result]', link=('Read the case study', '@news-media/case-study'))],
        ('Bidding for a convention?', "We'll help you build the bid, from venue details to local support."), 'Convention FAQs',
        [('How many delegates can the Centre host?', '[Answer to confirm: plenary capacity, exhibition area, concurrent use.]'), ('Can we run the plenary and exhibition at the same time?', '[Answer to confirm.]'),
         ('What support do you offer international organisers?', '[Answer to confirm.]'), ('How far ahead should we book?', '[Answer to confirm.]')],
        'Delegates step out of the Centre into the Esplanade Lagoon, the reef and the rainforest. A convention in Cairns is one they remember.', 'conventions')

def exhibitions():
    return event_type('plan/exhibitions', 'CCC_exhibitions_concept_v2', 'Exhibitions', 'Host your exhibition<br><em>in Cairns.</em>', 'Flexible exhibition space, and a destination that draws visitors from across the region.',
        'Exhibitions', 'exhibition-hall', [('[0,000] sqm', 'exhibition space'), ('[000]', 'stands'), ('[0.0] m', 'clear height'), ('10 min', 'from the airport')],
        '[Lede: one-sentence positioning for exhibitions at the Cairns Convention Centre, in the same voice as the Conventions page.]',
        ['[Paragraph 2: what makes the Centre a strong exhibition venue, e.g. flexible floor space, loading and access, visitor appeal.]',
         '[Paragraph 3: the destination, e.g. two World Heritage-listed natural wonders, minutes from the CBD, good for exhibitors and visitors.]',
         '[Paragraph 4: the types of exhibition hosted, e.g. trade shows, consumer expos, industry showcases, and how the team supports them.]'],
        'Spaces for every kind of exhibition', 'Flexible floor space, plus the rooms and spaces that sit around it.',
        [dict(img='ph:', title='Exhibition Hall', text='Trade floor and stands', meta='[0,000] sqm', link=('View space', '#')),
         dict(img='ph:', title='Plenary Theatre', text='Opening sessions and keynotes', meta='Up to [2,500]', link=('View space', '#')),
         dict(img='meeting-room-audience', title='Meeting rooms', text='Seminars and meetings', meta='[00] rooms', link=('View space', '#')),
         dict(img='trinity-terrace', title='Terraces &amp; foyers', text='Networking and registration', meta='Outdoor &middot; [000] cocktail', link=('View space', '#'))],
        "Exhibitions we've hosted",
        [dict(img='ph:', badge='[Sector]', title='[Exhibition name]', text='[exhibitors &middot; visitors &middot; key result]', link=('Read the case study', '@news-media/case-study')) for _ in range(3)],
        ('Planning an exhibition?', 'Talk to us about floor plans, load-in and what your exhibitors will need.'), 'Exhibition FAQs',
        [('How big is the exhibition space?', '[Answer to confirm: floor area, stand numbers, ceiling height.]'), ('What are the loading and bump-in arrangements?', '[Answer to confirm.]'),
         ('Can the exhibition run alongside a conference?', '[Answer to confirm.]'), ('What power, rigging and AV is available?', '[Answer to confirm.]')],
        'Visitors and exhibitors step out of the Centre into the Esplanade Lagoon, the reef and the rainforest. A reason to stay longer and come back.', 'exhibitions',
        docs_=cards([dict(variant='soft', label='For organisers', title='Event planner resources', text='Spec sheets, floorplans, capacity charts and bid support.', link=('Planner resources', '@plan/planner-resources')),
                     dict(variant='soft', label='For exhibitors', title='Exhibitor resources', text='Access, load-in, power, AV and services. [To confirm]', link=('Exhibitor resources', '@plan/exhibitor-resources'))], 2))

def layout_card(name, layout, text, link_):
    from ccc import seating_svg
    svg = seating_svg(layout) if layout else ''
    media = f'<div class="c-card__media c-card__media--plan"><span class="c-badge">{name}</span>{svg}</div>' if svg else f'<div class="c-card__media">{img("trinity-lounge")}</div>'
    return f'<article class="c-card">{media}<div class="c-card__body"><h3 class="c-card__title">{name}</h3><p class="c-card__text">{text}</p><div class="c-card__footer">{link(*link_)}</div></div></article>'

def meetings():
    grid = ''.join([layout_card('Theatre', 'Theatre', 'Rows of seats facing the front, ideal for presentations and briefings.', ('See capacities', '@plan/rooms-and-spaces')),
                    layout_card('Cabaret', 'Cabaret', 'Round tables for workshops, discussion and networking.', ('See capacities', '@plan/rooms-and-spaces')),
                    layout_card('Classroom', 'Classroom', 'Tables and chairs facing the front, perfect for training.', ('See capacities', '@plan/rooms-and-spaces')),
                    layout_card('U-shape', 'Boardroom', 'Open centre for interaction between presenter and group.', ('See capacities', '@plan/rooms-and-spaces')),
                    layout_card('Custom layouts', 'Cocktail', 'Tell us what you need and we will set it up.', ('Talk to our team', '@contact')),
                    layout_card('Breakouts and prep', None, 'Breakout spaces, speaker prep rooms and pre-function areas.', ('Explore spaces', '@plan/rooms-and-spaces'))])
    return page('plan/meetings', 'Meetings and seminars', 'plan/meetings.html', 'plan', 'CCC_meetings_concept_v2', group='Event types', nav='Meetings &amp; seminars', body=[
        hero('Professional spaces<br><em>for productive sessions.</em>', 'Adaptable rooms for meetings, seminars, workshops and training.', 'meeting-room-audience', 'Meetings &amp; seminars',
             [('Request a proposal', '@contact/sales-enquiry'), ('Explore spaces', '@plan/rooms-and-spaces')],
             stats_=[('Any size', 'from boardrooms to large seminars'), ('4+', 'standard layouts, plus custom'), ('In-room', 'AV, Wi-Fi and live streaming'), ('On-site', 'technicians throughout')]),
        jump_pills([('Rooms', '#layouts'), ('Built-in support', '#support'), ('Catering', '#catering')]),
        section('cards', head('Layouts to suit your session', 'Rooms can be configured to your group and joined to create larger spaces.', id='layouts') + f'<div class="l-grid l-grid--3">{grid}</div>', variant='layouts'),
        split('Everything in the room', 'Audio visual equipment is in each space, with technicians on site for the whole event.', 'av-control-desk', 'Built-in support',
              bullets=['High-speed Wi-Fi and live streaming', 'In-room presentation technology', 'Natural light and Trinity Inlet views in some rooms'], btns=[('Audio visual, technology and IT', '@plan/audio-visual', 'link')], id='support'),
        split('Fuel for the day', 'Morning and afternoon teas, lunches and full-day packages, with menus tailored to your group.', 'food-tartlets', 'Catering',
              bullets=['Fresh, local, seasonal produce', 'Packages from half-day to multi-day'], btns=[('See the menus', '@plan/menus', 'link')], reverse=True, id='catering'),
        split('Find the right room', 'Compare capacities, floor plans and 360 degree tours for every space.', 'trinity-lounge', 'Rooms &amp; spaces',
              btns=[('Explore rooms and spaces', '@plan/rooms-and-spaces'), ('Event enquiry', '@contact/sales-enquiry', 'link')]),
        other_ways('meetings'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
        enquiry(),
    ])

def gala():
    return page('plan/gala-dinners', 'Functions and gala dinners', 'plan/gala-dinners.html', 'plan', 'CCC_gala_concept_v2', group='Event types', nav='Functions &amp; gala dinners', body=[
        hero('Exceptional spaces<br><em>for unforgettable events.</em>', 'Black-tie galas, awards nights, fundraisers and celebrations, with a team behind you.', 'gala-banquet-lights', 'Functions &amp; gala dinners',
             [('Event enquiry', '@contact/sales-enquiry'), ('Explore spaces', '#spaces')]),
        jump_pills([('Spaces', '#spaces'), ('Food and drink', '#food-and-drink'), ('Staging and theming', '#staging-and-theming'), ('Christmas', '#christmas')]),
        stats([('470', 'guests in the Trinity Room'), ('990', 'banquet in the Auditorium'), ('1,180', 'cocktail on City Terrace'), ('1,400', 'cocktail in the Auditorium')], 'panel'),
        cards([dict(img='gala-dinner', title='Trinity Room', text='Our signature gala room, with views over Trinity Inlet. Up to 470 guests.', link=('View space', '@plan/rooms/trinity-rooms')),
               dict(img='ph:Photo: City Terrace', title='City Terrace', text='290 guests banquet style, or up to 1,180 cocktail style.', link=('View space', '#')),
               dict(img='ph:Photo: Trinity Terrace', title='Trinity Terrace', text='An outdoor terrace with inlet views for cocktails, lunches and unique events.', link=('View space', '#')),
               dict(img='ph:Photo: Auditorium gala', title='Auditorium', text='Large-scale dinners for 990 banquet style or 1,400 cocktail style.', link=('View space', '#'))],
              4, 'Spaces for every occasion', 'From intimate dinners to galas of more than 1,000 guests.', id='spaces', variant='tall'),
        split('Menus by our Executive Chef', 'Our culinary team creates tailored menus from fresh local produce, from cocktails and canapes to three-course dinners.', 'food-plated-mains', 'Food and drink',
              bullets=['Cocktails and canapes', 'Plated and banquet dinners', 'Menus that can reflect local produce'], btns=[('See the menus', '@plan/menus', 'link')], id='food-and-drink'),
        split('Bring your theme to life', 'In-house staging, lighting and audio visual, plus recommendations for theming, centrepieces and decorations.', 'gala-table-portrait', 'Staging and theming',
              bullets=['In-house sound and lighting team', 'Theming ideas from our event team'], btns=[('Audio visual, technology and IT', '@plan/audio-visual', 'link')], reverse=True, id='staging-and-theming'),
        cta_band('Christmas function packages', 'Celebrate the season with packages for teams and groups. [Package details to confirm.]', 'gala-banquet-lights', 'Christmas',
                 [('Event enquiry', '@plan/christmas-functions')], id='christmas'),
        other_ways('gala'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
        enquiry(),
    ])

def christmas():
    f = (row(field('Name', req=True), field('Company name', req=True)) + row(field('Position'), field('Phone', 'tel', req=True)) + field('Email', 'email', req=True)
         + row(field('Number of attendees', 'number', ph='Minimum 40 guests', req=True), field('Preferred date', 'date', req=True))
         + field('Package choice', 'select', ['Merry &amp; Mingling, Christmas in the Tropics or both', 'Merry & Mingling', 'Christmas in the Tropics', 'Both'], req=True)
         + field('Other information', 'textarea', ph='Tell us anything else we should know') + field('Send me updates about exclusive offers and live events', 'check'))
    aside = ('<h2 style="font-size:var(--ccc-fs-h2)">Plan your Christmas function</h2><p>Tell us about your group and we will come back with options and availability.</p>'
             + checklist(['Minimum 40 guests', 'Two package styles', 'Tailored menus with local produce', 'We reply within [X] business days']))
    return page('plan/christmas-functions', 'Christmas function packages', 'plan/christmas-functions.html', 'plan', 'CCC_christmas_packages_concept_v2', group='Event types', nav='Christmas functions',
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Functions and gala dinners', 'plan/gala-dinners'), ('Christmas function packages', 'plan/christmas-functions')], body=[
        hero('Celebrate the season<br><em>in Cairns.</em>', 'Christmas parties and end-of-year celebrations with local flavours and a team behind you.', 'gala-banquet-lights', 'Christmas functions',
             [('Enquire now', '#enquire'), ('See the packages', '#packages')]),
        jump_pills([('Packages', '#packages'), ('Why the Centre', '#why-host-with-us'), ('Enquire', '#enquire'), ('Questions', '#questions')]),
        stats([('40+', 'guests minimum'), ('2', 'package styles'), ('Trinity Room', 'our largest function space'), ('Local', 'seasonal produce on every menu')], 'panel'),
        cards([dict(img='ph:Photo: canapés and drinks', badge='Casual', title='Merry &amp; Mingling', text='A relaxed, cocktail-style celebration with roaming canapés and a lively atmosphere.',
                    bullets=['Roaming canapés', 'Suits networking and larger groups', 'Informal, social end-of-year event'], price='From [$00] per person <small style="font-weight:500">[Minimum 40 guests]</small>'),
               dict(img='gala-dinner', badge='Seated', title='Christmas in the Tropics', text='A seated dining experience with a two or three course menu that blends festive favourites with Tropical North Queensland flavours.',
                    bullets=['Two or three courses', 'Festive favourites, local flavours', 'A more refined, sit-down celebration'], price='From [$00] per person <small style="font-weight:500">[Minimum 40 guests]</small>')],
              2, 'Choose your package', 'Two ways to celebrate. You can also ask about both.', id='packages', variant='tall'),
        cards([dict(variant='plain', label=a, title=b, text=c) for a, b, c in [('Location', 'Central Cairns', 'Right in the heart of the city.'), ('Groups', 'Groups of 40 and more', 'Space for large corporate groups.'),
               ('Spaces', 'Flexible event spaces', 'Rooms to suit your group.'), ('Menus', 'Local, seasonal menus', 'Tailored menus using local produce.'), ('Team', 'Experienced planners', 'A dedicated events team.'),
               ('Good to know', 'Room allocation', 'The venue selects the room, up to the Trinity Room. No dance floor is included.')]], 3, 'Why host with us', id='why-host-with-us', tinted=True),
        step_cards([('Enquire', 'Tell us your group size, date and package.'), ('Confirm', 'We confirm availability and your room. [To confirm]'), ('Plan the menu', 'Choose your menu and any extras. [To confirm]'), ('Celebrate', 'Your team enjoys the night.')], 'How it works'),
        form(f, aside, steps_=None, submit='Send enquiry', id='enquire', aside_first=True).replace('data-component="form"', 'data-component="form" id="enquire"'),
        faq([('What is the minimum number of guests?', 'Christmas functions are for groups of 40 or more guests.'), ('Which room will we be in?', '[Answer to confirm.]'), ('Is there a dance floor?', 'No dance floor is included. [Confirm options.]'), ('Can I see the menus?', '[Link to menus to confirm.]')], 'Questions', id='questions'),
        cta_band('Planning a gala dinner or awards night?', 'Explore our spaces and menus for events beyond the Christmas season.', 'gala-dinner', 'Larger events', [('Functions and gala dinners', '@plan/gala-dinners'), ('Rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        note('Concept only: package details follow the live page; prices, process and response times are placeholders to confirm. Seasonal page: can be hidden outside the Christmas period.'),
    ])

def concerts():
    return page('plan/concerts', 'Concerts and entertainment', 'plan/concerts.html', 'plan', 'CCC_concerts_concept_v1', group='Event types', nav='Concerts &amp; entertainment', body=[
        hero('Built for<br><em>live energy.</em>', 'National tours, major sport and one-night-only performances, in the heart of Cairns.', 'concert-stage', 'Concerts &amp; entertainment',
             [('Event enquiry', '@contact/sales-enquiry'), ("See what's on", '@whats-on')]),
        jump_pills([('What we host', '#what-we-host'), ('For promoters', '#for-promoters'), ('Upcoming', '#upcoming')]),
        stats([('5,000', 'seats in the Arena'), ('17 m', 'Arena ceiling height'), ('2,330', 'tiered seats in the Auditorium [confirm]'), ('Undercover', 'parking beneath the venue')], 'panel'),
        section_head('Two venues for live events', 'Choose the room to match your audience and your show.'),
        split('Big, flexible and atmospheric', 'With a 17 metre ceiling and room for up to 5,000, the Arena suits concerts, sport, comedy and large touring productions.', 'gala-banquet-lights', 'The Arena',
              bullets=['Up to 5,000 in various configurations', 'Home of the Cairns Taipans', 'Loading dock with drive-in access'], btns=[('View the Arena', '#', 'link')], h='h3'),
        split('Tiered seating and great sightlines', 'A tiered theatre-style room that works beautifully for concerts, performances and cultural events.', 'ph:Photo: Auditorium concert', 'The Auditorium',
              bullets=['Tiered seating [capacity to confirm]', 'Flat-floor option for banquets and expos'], btns=[('View the Auditorium', '#', 'link')], reverse=True, h='h3'),
        cards([dict(img='ph:Photo: concert', badge='Music', title='Concerts and tours', text='National and international acts. [Examples to add.]'),
               dict(img='ph:Photo: sport', badge='Sport', title='Sport and events', text='NBL games and major sporting events. [Examples to add.]'),
               dict(img='ph:Photo: family show', badge='Family', title='Family and kids shows', text='Shows families love. [Examples to add.]')], 3, 'What we host', 'From major tours to community shows.', id='what-we-host'),
        cta_band('Bring your show to Cairns', 'Talk to our team about dates, technical specifications and ticketing support.', 'show-dancers', 'For promoters',
                 [('Event enquiry', '@contact/sales-enquiry'), ('Technical specs [PDF]', '#', 'link-light')], id='for-promoters'),
        band("See what's on", 'Upcoming concerts and shows at the Centre.', [("View what's on", '@whats-on')]).replace('data-component="band"', 'data-component="band" id="upcoming"'),
        other_ways('concerts'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
        enquiry(),
    ])

def pages():
    return [produce_map(), funding(), key_industries(), key_industry(), planner_resources(), exhibitor_resources(), conventions(), exhibitions(), meetings(), gala(), christmas(), concerts()]
