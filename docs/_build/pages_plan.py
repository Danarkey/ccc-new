from ccc import *
from ccc import _stats_inner

def stats_inner_html(items):
    return '<div style="margin-bottom:18px">' + _stats_inner(items, 'stacked') + '</div>'


NEWS = newsletter

ROOMS = [  # shared sample data for the room browser and space finder. Capacities to confirm.
  dict(name='Auditorium', img='auditorium-stage', href='#', cap='Up to [000]', text='Tiered auditorium for keynotes, plenaries and performances. It can be divided into four spaces for smaller sessions.',
       specs=[('Area', '[000] sqm'), ('Ceiling', '[0.0] m'), ('Natural light', 'No'), ('Accessible', 'Yes')], caps=[('Banquet', '990'), ('Theatre', '[000]'), ('Cocktail', '[000]')],
       banquet=990, theatre=2000, cocktail=1500, classroom=0, boardroom=0),
  dict(name='Arena', img='gala-banquet-lights', href='#', cap='Up to [000]', text='The largest flat-floor space, for exhibitions, concerts, gala dinners and plenaries.',
       specs=[('Area', '[000] sqm'), ('Ceiling', '[0.0] m'), ('Natural light', 'No'), ('Accessible', 'Yes')], caps=[('Banquet', '910'), ('Theatre', '[000]'), ('Exhibition booths', '[000]')],
       banquet=910, theatre=2500, cocktail=2000, classroom=600, boardroom=0),
  dict(name='Plenary', img='plenary-1-theatre', href='@plan/rooms/plenary-rooms', cap='Up to 443', text='A flat-floor hall for conferences and large seminars, seating up to 440 theatre style. Divide it into two self-contained rooms.',
       specs=[('Area', '450 sqm'), ('Ceiling', '[0.0] m'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Banquet', '300'), ('Cocktail', '335'), ('Theatre', '443')],
       banquet=300, theatre=443, cocktail=335, classroom=225, boardroom=0),
  dict(name='Mezzanine Exhibition', img='foyer-event-setup', href='#', cap='[Capacity to add]', text='Exhibitor and breakout space beside the main conference flow.',
       specs=[('Area', '[000] sqm'), ('Ceiling', '[0.0] m'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Booths', '[000]'), ('Cocktail', '[000]')],
       banquet=0, theatre=0, cocktail=400, classroom=0, boardroom=0),
  dict(name='Meeting Rooms', img='meeting-room-audience', href='#', cap='Up to [000]', text='Multi-functional rooms in a range of sizes for meetings, breakouts and sessions.',
       specs=[('Rooms', '[00]'), ('Ceiling', '[0.0] m'), ('Natural light', '[Some]'), ('Accessible', 'Yes')], caps=[('Theatre', '[000]'), ('Classroom', '[000]'), ('Boardroom', '[00]')],
       banquet=60, theatre=100, cocktail=80, classroom=50, boardroom=20),
  dict(name='Trinity Room', img='room-trinity-empty', href='@plan/rooms/trinity-rooms', cap='Up to 500', fit='Fits your 320 guests',
       text='With beautiful views, the Trinity Room is ideal for gala dinners and large cocktail functions. The room can host up to 500 people. There is also a large pre-function space outside the doors.',
       specs=[('Area', '855 sqm'), ('Ceiling', '[0.0] m'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Banquet', '470'), ('Cocktail', '500'), ('Theatre', '500')],
       banquet=470, theatre=500, cocktail=500, classroom=378, boardroom=0),
  dict(name='Trinity Terrace', img='trinity-terrace', href='#', cap='Up to 1,180', text='Open-air space: 290 banquet or 1,180 cocktail. [Confirm]',
       specs=[('Area', '[000] sqm'), ('Covered', '[Part]'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Banquet', '290'), ('Cocktail', '1,180')],
       banquet=290, theatre=0, cocktail=1180, classroom=0, boardroom=0),
  dict(name='City Terrace', img='burii-terrace', href='#', cap='Up to [000]', text='[Terrace copy to come.]',
       specs=[('Area', '[000] sqm'), ('Covered', '[Part]'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Cocktail', '[000]')],
       banquet=0, theatre=0, cocktail=300, classroom=0, boardroom=0),
  dict(name='Porte Cochere', img='event-fireworks', href='#', cap='Up to [000]', text='[Covered arrival space for outdoor functions. Copy to come.]',
       specs=[('Area', '[000] sqm'), ('Covered', 'Yes'), ('Natural light', 'Yes'), ('Accessible', 'Yes')], caps=[('Cocktail', '[000]')],
       banquet=0, theatre=0, cocktail=600, classroom=0, boardroom=0),
]
FINDER_ROOMS = [r for r in ROOMS if r['name'] in ('Trinity Room', 'Auditorium', 'Arena', 'Plenary', 'Trinity Terrace', 'Meeting Rooms')]

TAILOR = [
    dict(img='food-canapes', title='Menus', text='Built around local, seasonal produce.', link=('Explore menus', '@plan/menus')),
    dict(img='plenary-conference-screens', title='Audio Visual', text='Staging, lighting and streaming.', link=('Explore AV', '@plan/audio-visual')),
    dict(img='esplanade-lagoon', title='Event Funding Support', text='See how the Centre can help bring your event to Cairns.', link=('Explore funding', '@plan/event-funding')),
]

def plan_page():
    return page('plan', 'Plan your event', 'plan/index.html', 'plan', 'CCC_plan_concept_v7', nav='Plan', group='Plan', elementor='Page (section parent)', body=[
        hero_layered('Exceptional events', 'begin in Cairns.',
                     'Smooth, flexible event planning with an experienced team behind you, from small meetings to large-scale conference, exhibitions and concerts.',
                     'plenary-conference-screens', ['gala-dinner', 'food-canapes', 'exhibition-visitors'], None,
                     [('Start your enquiry', '@contact/sales-enquiry'), ('Explore spaces', '@plan/rooms-and-spaces', 'outline-light')],
                     [('Events', '#event-types'), ('Venue', '#explore-the-venue'), ('Tailor your event', '#tailor-your-event'),
                      ('Industries', '#key-industries'), ('Resources', '#planning-resources'), ('FAQs', '#plan-faqs')]),
        events_under_one_roof([
            dict(img='conference-speaker', label='Conferences and conventions', title='Conferences and conventions', text='Purpose-built for conferences and conventions in Tropical North Queensland.', href='@plan/conventions', cta='More info'),
            dict(img='exhibition-hall', label='Exhibitions', title='Exhibitions', text='A flexible, full-service venue for exhibitions and trade shows, including the Arena.', href='@plan/exhibitions', cta='More info'),
            dict(img='conference-panel', label='Meetings and seminars', title='Meetings and seminars', text='Multi-functional rooms in a range of sizes for meetings and sessions.', href='@plan/meetings', cta='More info'),
            dict(img='gala-table-portrait', label='Functions and gala dinners', title='Functions and gala dinners', text='Black-tie galas, corporate functions, awards nights and fundraisers.', href='@plan/gala-dinners', cta='More info'),
            dict(img='concert-stage', label='Concerts and entertainment', title='Concerts and entertainment', text='Concerts and sporting events, from intimate shows to large crowds.', href='@plan/concerts', cta='More info'),
        ], label='01 &middot; Events', id='event-types', after=ready_card()),
        cards([
            dict(img='centre-3d-model', badge='3D model', title='Rooms and spaces', text='Capacity charts, floor plans and an interactive 3D model of the building.', link=('Explore rooms and spaces', '@plan/rooms-and-spaces')),
            dict(img='room-pre-function', badge='360°', title='VR tours', text='Walk through our flexible spaces online, from the dollhouse view to room level.', link=('Take the virtual tour', '@plan/virtual-tour')),
        ], 2, 'Explore the venue', 'See how our spaces work for your event before you visit.', label='02 &middot; Venue', id='explore-the-venue'),
        tall_cards([
            dict(img='food-canapes', kicker='Menus', title='Fresh, local, seasonal.', text='Our menu is more than just food, it is about giving guests a taste of Tropical North Queensland.', link=('See the menus', '@plan/menus')),
            dict(img='auditorium-stage', kicker='Audio visual', title='Technology and IT.', text='In-house audio, visual production and technology for events of every size.', link=('Explore audio visual', '@plan/audio-visual')),
            dict(img='reef-turtle', kicker='Make an impact', title='Give back during your event.', text='Add community impact to your event with reef, turtle and rainforest programs.', link=('Community engagement', '@about/community')),
        ], 'Tailor your event', 'Explore the options that bring your event to life.', label='03 &middot; Tailor your event', id='tailor-your-event'),
        parallax_band('Plan beyond the venue.', 'Connect your event with the industries and expertise of Cairns, local strengths to build your program around.',
                      'industry-aviation', btn_=('Explore key industries', '@plan/key-industries'), label='04 &middot; Industries', id='key-industries',
                      aside=feature_card('[How an industry event thrived in Cairns]', None, 'Case study', [('[000]', 'delegates'), ('[00]%', 'from interstate'), ('[$0m]', 'economic impact')],
                                         ('Read the story', '@news-media/case-study'), img_='delegates-buffet')),
        resource_tiles([
            ('Support', 2, [
                dict(icon='users', feature=True, title='Planning support', text='Business Events Cairns &amp; Great Barrier Reef offers a complimentary service for planners considering the region. [Confirm services and link.]', link=('Learn more', '#')),
                dict(icon='funding', feature=True, title='Event funding support', text='State and federal funding programs may be available for your event. See how the Centre can help bring it to Cairns.', link=('Explore funding', '@plan/event-funding')),
            ]),
            ('Guides and information', 4, [
                dict(icon='doc', title='Event planner resources', text='Fact sheets, floor plans, specifications and forms in one place.', link=('Go to planner resources', '@plan/planner-resources')),
                dict(icon='pin', title='Why Cairns', text='Two World Heritage sites, a compact walkable city and 30 years of business events.', link=('Discover', '@plan/why-cairns')),
                dict(icon='access', title='Accessibility', text='Getting in, getting around and the support available for guests at the Centre.', link=('Plan an accessible event', '@visit/accessibility')),
                dict(icon='leaf', title='Sustainability', text='Designed for energy efficiency and a lighter footprint.', link=('Our commitment', '@about/sustainability')),
            ]),
        ], 'Planning resources', 'Support, guides and information to help you plan your event.', label='05 &middot; Resources', id='planning-resources'),
        faq([('How many delegates can the Centre host?', 'The Centre is designed to host conferences of up to 2,500 delegates. [Confirm by layout.]'),
             ('How far is the airport from the Centre?', 'Cairns Airport is about 10 minutes from the city centre. [Add transfer options.]'),
             ('What accommodation is nearby?', '[Answer to confirm.]'), ('Is the venue accessible?', '[Answer to confirm. Link to the Accessibility page.]')],
            'Planner questions', label='06 &middot; FAQs', id='plan-faqs', lines=True),
        note('Concept only: Plan page content is from the current site; items in brackets and photos are to be confirmed.'),
        NEWS(),
        enquiry(),
        chapter_bar([('Events', '#event-types'), ('Venue', '#explore-the-venue'), ('Tailor', '#tailor-your-event'),
                     ('Industries', '#key-industries'), ('Resources', '#planning-resources'), ('FAQs', '#plan-faqs')]),
    ])

WHY_PLACES = [  # (name, category, label x %, label y %, place x %, place y %, photo or 'ph', travel time, blurb)
            ('The Esplanade', 'Explore', 51.2, 23.1, 48.8, 28.3, 'delegates-esplanade', '[0] min walk', 'Palm-lined waterfront boardwalk, parks and public art.'),
            ('Cafes, restaurants and bars', 'Dine &amp; drink', 56.0, 28.9, 52.5, 33.3, 'food-share-plates', '[0] min walk', 'Waterfront dining along the Esplanade.'),
            ('Esplanade Lagoon', 'Explore', 63.8, 33.6, 60.9, 38.9, 'esplanade-lagoon', '[0] min walk', 'Free saltwater swimming lagoon on the foreshore. [to confirm]'),
            ('Marina Waterfront Dining', 'Reef &amp; marina', 80.4, 34.4, 76.9, 39.4, 'cairns-marina-aerial', '[0] min walk', 'Restaurants and bars overlooking the marina.'),
            ('Restaurants and bars', 'Dine &amp; drink', 76.8, 45.3, 74.4, 46.7, 'drinks-cocktails', '[0] min walk', 'Bars and restaurants around the waterfront.'),
            ('Reef trips', 'Reef &amp; marina', 79.1, 57.3, 76.0, 52.0, 'reef-turtle', '[0] min walk', 'Daily departures to the Great Barrier Reef from the Reef Fleet Terminal.'),
            ('Hotel precinct (waterfront)', 'Stay', 70.8, 40.0, 68.8, 42.2, 'ph', '[0] min walk', 'Waterfront hotels near the marina. [Hotels to confirm]'),
            ('Pullman Reef Casino', 'Stay', 56.1, 48.7, 53.8, 45.6, 'ph', '[0] min walk', 'Hotel and casino in the heart of the city.'),
            ('Hotel precinct (city)', 'Stay', 38.5, 65.8, 37.5, 62.0, 'ph', '[0] min walk', 'City hotels a short walk from the Centre. [Hotels to confirm]'),
            ('Cairns Art Gallery', 'Explore', 56.3, 37.3, 51.9, 41.0, 'ph', '[0] min walk', 'Regional gallery on the Esplanade precinct. [to confirm]'),
            ('Night Markets', 'Dine &amp; drink', 46.5, 39.6, 45.0, 40.5, 'ph', '[0] min walk', 'Evening food court and market stalls.'),
            ('Cairns Aquarium', 'Explore', 39.8, 35.1, 39.0, 38.9, 'ph', '[0] min walk', 'Aquarium showcasing the Reef and rainforest waterways.'),
            ("Rusty's Markets", 'Dine &amp; drink', 25.0, 42.4, 25.6, 40.0, 'ph', '[0] min walk', 'Weekend produce markets with tropical fruit and local food.'),
            ('Cairns Central Shopping Centre', 'Explore', 12.1, 39.3, 6.0, 37.0, 'ph', '[0] min walk', 'Shopping centre and Cairns railway station.'),
            ('Cairns Botanic Gardens', 'Explore', 25.0, 10.9, 22.8, 16.4, 'ph', '[00] min drive', 'Tropical gardens at the foot of Mount Whitfield.'),
            ('Cairns International Airport', 'Getting around', 50.0, 8.9, 47.5, 14.2, 'ph', '~10 min drive', 'Domestic and international flights, about 10 minutes from the city centre.'),
]

def why_cairns():
    return page('plan/why-cairns', 'Why Cairns', 'plan/why-cairns.html', 'plan', 'CCC_why_cairns_concept_v26', group='Plan', body=[
        hero_statement('Bring your event somewhere', 'delegates say yes to.', 'A world-class venue between two World Heritage sites, built for up to 2,500 delegates.',
                       'cairns-esplanade-aerial', 'Why Cairns', [('Get a quote', '@contact/sales-enquiry'), ('Download the corporate brochure', '#', 'outline-light')],
                       [('2,500', 'delegate conference capacity'), ('30', 'years of business events'), ('2', 'World Heritage sites'), ('2&times;', "AIPC World's Best Congress Centre")]),
        reasons([
            ('first-nations-culture', 'Delegates want to be here', "Two World Heritage sites on the doorstep give your event a pull that city venues can't match.", '[Attendance uplift: add data]'),
            ('cairns-marina-aerial', 'Easy to reach, easy to get around', 'The airport is about 10 minutes from the city centre, and most amenities are within walking distance of the Centre.', '~10 min from the airport'),
            ('centre-exterior-dusk', 'Built for scale', 'A $176 million expansion, completed in 2023, supports large conventions and multiple concurrent events.', 'Up to 2,500 delegates'),
            ('rainforest-fig-tree', 'Culture and sustainability built in', 'First Nations partnerships, an Innovate Reconciliation Action Plan and sustainability credentials planners can report on.', 'Innovate RAP 2026&ndash;28 &middot; EarthCheck'),
        ], 'Why planners choose Cairns.', 'Four reasons, backed by evidence. [Draft copy, to be refined with approved data.]', label='The case for Cairns'),
        split_reveal(('rainforest-river-aerial', 'Wet Tropics Rainforest'), ('reef-turtle', 'Great Barrier Reef'),
                     'Where the Rainforest<br>meets the Reef.', 'Two UNESCO World Heritage sites sit either side of the city. Give delegates a reason to arrive early and stay longer.',
                     [('150+', 'operators with daily tours'), ('Daily', 'departures to the Reef, rainforest and islands'), ('2', 'World Heritage areas, side by side')],
                     ('Explore the destination', '@visit/discover-cairns'), label='The destination'),
        experience_bento([('delegates-esplanade', 'Waterfront', 'The Esplanade, minutes away'), ('first-nations-culture', 'First Nations', 'First Nations experiences'),
                          ('reef-turtle', 'The Reef', 'Great Barrier Reef'), ('rainforest-river-aerial', 'The Rainforest', 'Wet Tropics Rainforest')],
                         'Experiences your delegates will talk about.', 'From the Reef to the rainforest, all within reach of the Centre.',
                         'Also on the doorstep:', ['Food &amp; drink', 'Team building', 'Offsite venues', 'Giving back'],
                         ('Explore experiences with Business Events Cairns', '#'), label='Experiences'),
        section_head('Where culture meets the table.', "Burii is the Centre's most visible connection to First Nations culture. [Copy to be approved by cultural partners.]"),
        cta_band('A cultural connection you can taste.', "Burii is a degustation menu developed over two years by the Centre's team with Professor Henrietta Marrie AM [confirm approval to name], inspired by childhood memories of gathering around the fire on Country.",
                 'food-oyster', 'Burii &middot; "On the fire"', [('Discover Burii', '@about/burii'), ('Our First Nations partnerships', '@about/reconciliation', 'link-light')],
                 chips=['Local First Nations suppliers', 'Bush foods', 'Local artists']),
        compact_map('compact-city-map', (18.8, 73.0), WHY_PLACES, ['All', 'Stay', 'Dine &amp; drink', 'Explore', 'Reef &amp; marina', 'Getting around'],
        [('~10 min', 'Airport to the city centre'), ('[000]', "hotel rooms within [X] minutes' walk"), ('[0] min', 'walk to the waterfront and dining'), ('[0] min', 'to the Reef Fleet Terminal')],
        'Everything&rsquo;s a short walk away.', 'Click a place on the map to zoom in and see how far it is from the Centre. [Walking times to be confirmed.]', label='A compact city',
        alt='Aerial map of central Cairns showing the Convention Centre, Esplanade, marina, hotels and attractions'),
        flight_map([('8', 'international cities with direct flights'), ('9', 'major domestic cities and regions with direct flights'), ('7 km', 'from the CBD to Cairns Airport'), ('2023&ndash;24', 'Airport of the Year, Australian Aviation Awards')],
                   'Direct to the world', 'Cairns Airport is just 7 km from the city centre, with direct flights to major domestic and international cities.',
                   popup=('Singapore', 'Direct &middot; [0h 00m]', '[Flight times to confirm]'), image='ph:Route map from Cairns'),
        section_head('Rooms and spaces', '35 event, conference, exhibition and meeting spaces for 4 to 5,000 guests, across three levels.'),
        split('A flexible floor plan', 'The Centre\'s flexible layout offers a range of configurations to suit every style of event. The Auditorium can be divided into four spaces for smaller sessions.',
              'room-trinity-empty', reverse=True, tone='flat', h='h3', chips=['Plenary', 'Trinity Room', 'Trinity Terrace', 'City Terrace', 'Mezzanine Exhibition', 'Auditorium', 'Arena', 'Meeting Rooms'],
              pre=stats_inner_html([('35', 'individual event spaces'), ('4&ndash;5,000', 'guests, from small meetings to large plenaries'), ('3', 'levels with spacious, light-filled foyers')]), badge='Trinity Room'),
        finder(FINDER_ROOMS[:3], 'Find your space', 'Tell us your guest numbers.', tinted=False, id='find-space',
               after=buttons([('Explore all spaces', '@plan/rooms-and-spaces', 'dark'), ('Download floorplans [PDF]', '#', 'link'), ('Download capacity chart', '#', 'link')])),
        panels([
            dict(img='conference-speaker', label='Conferences &amp; conventions', title='Conferences &amp; conventions', text='Plenaries for up to 2,500 delegates, with breakouts and exhibition space under one roof. [Copy to confirm.]', href='@plan/conventions', cta='Explore conferences'),
            dict(img='exhibition-hall', label='Exhibitions', title='Exhibitions', text='Flexible exhibition halls with loading access.', href='@plan/exhibitions', cta='Explore exhibitions'),
            dict(img='conference-panel', label='Meetings &amp; seminars', title='Meetings &amp; seminars', text='Rooms for 4 to 400.', href='@plan/meetings', cta='Explore meetings'),
            dict(img='gala-table-portrait', label='Gala dinners', title='Gala dinners', text='Banquets for up to 990.', href='@plan/gala-dinners', cta='Explore galas'),
            dict(img='concert-stage', label='Concerts', title='Concerts', text='Shows from intimate to arena scale.', href='@plan/concerts', cta='Explore concerts'),
        ], 'Events we host', 'Conferences to concerts, under one roof.', after='<span>Also: product launches, incentive events and award nights.</span>' + link('See all event types', '@plan#event-types')),
        list_feature([('Health &amp; medical research', '@plan/key-industries/health'), ('Local government', '@plan/key-industries'), ('Science &amp; research', '@plan/key-industries'),
                      ('Aviation &amp; aerospace', '@plan/key-industries'), ('Marine &amp; environment', '@plan/key-industries'), ('Tourism &amp; hospitality', '@plan/key-industries')],
                     feature_card('[How an industry event thrived in Cairns]', None, 'Case study', [('[000]', 'delegates'), ('[00]%', 'from interstate'), ('[$0m]', 'economic impact')], ('Read the story', '@news-media/case-study')),
                     'Industries that choose Cairns', 'Sectors with deep roots in Tropical North Queensland. [Industries and examples to confirm, with client approval.]'),
        planner_support(
        [('Free planner support', 'Business Events Cairns &amp; Great Barrier Reef', 'A complimentary service for planners considering the region.', ('Meet the team', '#')),
         ('Event funding support', 'Cairns Convention Centre', 'See how the Centre can help bring your event to Cairns.', ('Explore funding', '@plan/event-funding'))],
        ('[Client quote about choosing Cairns: outcome-focused, one or two sentences.]', '[Name, role, organisation]'),
        [('How many delegates can the Centre host?', 'The Centre is designed to host conferences of up to 2,500 delegates. [Confirm by layout.]'),
         ('How far is the airport from the Centre?', 'Cairns Airport is about 10 minutes from the city centre. [Add transfer options.]'),
         ('What accommodation is nearby?', '[Answer to confirm.]'),
         ('Is the venue accessible?', '[Answer to confirm. Link to the Accessibility page.]')],
        'We&rsquo;re with you all the way.', label='Planning support', id='planning-support'),
        cards([dict(variant='side', img='ph:Spec sheets and floor plans', label='For planners', title='Event planner resources', text='Fact sheets, floor plans, specifications and forms in one place. [Confirm contents.]', link=('Go to planner resources', '@plan/planner-resources'))], 1),
        note('Concept only: headline, copy, statistics, quotes and photos are drafts or stand-ins to be confirmed.'),
        NEWS(),
        enquiry(),
    ])

def spaces():
    return page('plan/rooms-and-spaces', 'Rooms and spaces', 'plan/rooms-and-spaces.html', 'plan', 'CCC_spaces_concept_v24', group='Plan', elementor='Page + Archive feel (Rooms CPT)', body=[
        hero('Find the right space for your event.', 'From a 2,500-delegate plenary to intimate boardrooms, all under one roof.', 'burii-terrace', 'Spaces',
             [('Find by guest numbers', '#find-your-space')]),
        map_('centre-3d-model', [(52, 66, 'Trinity Room')],
             popup=dict(x=72, y=50, label='Fits 320 guests', title='Trinity Room', sub='Up to 500 guests', rows=[('Banquet', '[000]'), ('Cocktail', '500'), ('Theatre', '[000]')], link=('View space', '@plan/rooms/trinity-rooms')),
             filters=['Highlighting spaces that fit 320 guests &middot; banquet'], hint='Hover to preview &middot; click a space', contain=True,
             title='Explore the building', intro='Hover a space on the 3D model to see its capacities. Click to jump to its details below.'),
        room_browser(ROOMS, 'Trinity Room'),
        finder(FINDER_ROOMS),
        tour_banner('Step inside before you visit.', 'Explore the plenary, ballroom and Trinity Room in 360° and share it with your committee. [Copy and link to existing VR tour to confirm.]',
                    'room-pre-function', '360° VR tour', ('Launch VR tour', '@plan/virtual-tour'), title_above='Take the virtual tour', intro_above='Walk through the Centre from wherever you are.'),
        band('Visit the Centre', 'Book a site visit and walk your spaces with our team.', [('Book a site visit', '@contact/sales-enquiry')]),
        cards(TAILOR, 3, 'Tailor your event', "Menus, audio visual and funding support, shaped around who's in the room."),
        note('Concept only: room names, capacities, layouts, photos and copy are placeholders to be confirmed. Trinity Room description from venue copy.'),
        enquiry(),
    ])

def room_page(d):
    return page(d['id'], d['name'], d['path'], 'plan', d['mockup'], group='Room template', template='Rooms (CPT single)', elementor='Theme Builder > Single (Rooms CPT)', nav=d['name'],
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Rooms and spaces', 'plan/rooms-and-spaces'), (d['name'], d['id'])], body=[
        hero(d['name'], d['intro'], d['hero'], 'Rooms &amp; spaces', [('Event enquiry', '@contact/sales-enquiry'), ('Take the 360° tour', '#360-tour')]),
        jump_pills(['Capacities', ('360° tour', '#360-tour'), ('Features', '#features'), ('Great for', '#great-for'), ('More spaces', '#more-spaces'), 'Downloads', 'Gallery']),
        capacity(d['rooms'], d['area'], default=d.get('default', 'Banquet')),
        table([''] + list(d['rooms']), [[l] + [d['rooms'][r].get(l, '&ndash;') for r in d['rooms']] for l in LAYOUT_ORDER if any(l in d['rooms'][r] for r in d['rooms'])], 'Full capacity chart'),
        tour_banner(f'Step inside the {d["name"]}', 'Look around, check the layout and share the view.', d['tour_img'], '360° tour', ('Launch the tour', '@plan/virtual-tour'), id='360-tour', compact=True),
        split(d['feat_title'], d['feat_text'], d['feat_img'], 'Features and facilities', bullets=d['bullets'], btns=[('Speak to our sales and events team', '@contact/sales-enquiry', 'link')], reverse=True, tone='flat', id='features'),
        cards([dict(variant='plain', title=a, text=b) for a, b in d['great_for']], 3, 'Great for', id='great-for'),
        cards(d['more'], 3, 'More spaces', link_=('View all spaces', '@plan/rooms-and-spaces'), id='more-spaces'),
        docs([dict(title=f'{d["name"]} floor plan', meta='PDF [to add]'), dict(title='Capacity chart', meta='PDF [to add]')], 'Downloads', cols=2, id='downloads'),
        prevnext(d['prev'], d['next']),
        cta_band('Speak to our sales and events team', 'Tell us about your event and we will recommend the right space and layout.', 'ph:Photo', 'Plan your event',
                 [('Event enquiry', '@contact/sales-enquiry'), ('Explore all rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        NEWS(),
        gallery(d['gallery'], id='gallery'),
        note('Concept only: room template; capacities and copy come from the current site, items in brackets are to be confirmed. The same layout serves every room and space.'),
        enquiry(),
    ])

TRINITY = dict(id='plan/rooms/trinity-rooms', path='plan/rooms/trinity-rooms.html', name='Trinity Rooms', mockup='CCC_room_trinity_concept_v9', hero='room-trinity-empty',
    intro='Gala dinners and large cocktail functions for up to 500 guests, with a large pre-function space.',
    rooms={'Trinity Room': {'Theatre': '500', 'Classroom': '378', 'Banquet': '470', 'Cabaret': '376', 'Cocktail': '500', 'Boardroom': '&ndash;'},
           'Trinity Boardroom': {'Theatre': '&ndash;', 'Classroom': '&ndash;', 'Banquet': '&ndash;', 'Cabaret': '10', 'Cocktail': '20', 'Boardroom': '12'},
           'Trinity Lobby': {'Theatre': '[000]', 'Classroom': '[000]', 'Banquet': '[000]', 'Cabaret': '[000]', 'Cocktail': '[000]', 'Boardroom': '[000]'}},
    area='855 sq m &middot; 9,203 sq ft', tour_img='trinity-lounge', feat_img='gala-dinner', feat_title='Flexible spaces',
    feat_text='Floor-to-ceiling windows frame views of greenery and distant mountains. Rooms can be set up individually or combined, close to the main conference flow.',
    bullets=['Flat-floor layouts', 'Built-in audio visual support', 'Easy access to adjacent event areas', 'Configured individually or combined'],
    great_for=[('Gala dinners', 'Large cocktail functions and seated dinners.'), ('Workshops and training', 'Half-day workshops and training sessions.'), ('Executive meetings', 'Private, well-equipped rooms.'),
               ('Speaker green rooms', 'Space for speakers during larger events.'), ('Something else?', 'Talk to our team about your idea.')],
    more=[dict(img='plenary-1-theatre', badge='Space', title='Plenary Rooms', text='Up to 440 theatre style, with two self-contained rooms.', link=('View space', '@plan/rooms/plenary-rooms')),
          dict(img='exhibition-concourse', badge='Space', title='Trinity Terrace', text='Open-air space: 290 banquet or 1,180 cocktail. [Confirm]', link=('View space', '#')),
          dict(img='foyer-event-setup', badge='Space', title='Mezzanine Exhibition', text='Exhibitor and breakout space. [Capacity to add]', link=('View space', '#'))],
    prev=('Plenary Rooms', '@plan/rooms/plenary-rooms', 'Previous space'), next=('City Terrace', '#', 'Next space'),
    gallery=['trinity-room', 'trinity-lounge', 'trinity-terrace', 'room-pre-function', 'gala-dinner'])

PLENARY = dict(id='plan/rooms/plenary-rooms', path='plan/rooms/plenary-rooms.html', name='Plenary Rooms', mockup='CCC_room_plenary_concept_v7', hero='plenary-2-theatre', default='Theatre',
    intro='A flat-floor hall for conferences and large seminars, seating up to 440 theatre style.',
    rooms={'Plenary 1 &amp; 2': {'Theatre': '443', 'Classroom': '225', 'Banquet': '300', 'Cabaret': '192', 'Cocktail': '335', 'Booths (3 x 2m)': '26'},
           'Plenary 1': {'Theatre': '217', 'Classroom': '105', 'Banquet': '120', 'Cabaret': '96', 'Cocktail': '172', 'Booths (3 x 2m)': '&ndash;'},
           'Plenary 2': {'Theatre': '195', 'Classroom': '120', 'Banquet': '120', 'Cabaret': '96', 'Cocktail': '156', 'Booths (3 x 2m)': '&ndash;'}},
    area='450 sq m &middot; 4,844 sq ft', tour_img='plenary-cabaret', feat_img='plenary-1-theatre', feat_title='One hall or two',
    feat_text='Divide the hall into two fully self-contained rooms, each with high-spec audio visual, or use it as one for keynotes and large seminars. Natural light and two large projection screens.',
    bullets=['Flat floor for accessible, flexible seating', 'Two self-contained rooms', 'High-spec AV in each room', 'Presentations, panels and hybrid events'],
    great_for=[('Keynote sessions', 'Full-room presentations.'), ('Executive briefings', 'Divide the hall for smaller groups.'), ('Large seminars', 'Seminars and industry conferences.'),
               ('Hybrid events', 'Built-in AV for in-person and online.'), ('Multi-day conferences', 'Flexible across the programme.'), ('Breakout transitions', 'Move between plenary and breakouts.')],
    more=[dict(img='room-trinity-empty', badge='Space', title='Trinity Rooms', text='Gala dinners and cocktail functions for up to 500 guests.', link=('View space', '@plan/rooms/trinity-rooms')),
          dict(img='auditorium-stage', badge='Space', title='Auditorium', text='Tiered seating for keynotes and performances. [Capacity to add]', link=('View space', '#')),
          dict(img='meeting-room-audience', badge='Space', title='Meeting Rooms', text='Rooms in a range of sizes for breakouts. [Capacity to add]', link=('View space', '#'))],
    prev=('Auditorium', '#', 'Previous space'), next=('Trinity Rooms', '@plan/rooms/trinity-rooms', 'Next space'),
    gallery=['plenary-1-theatre', 'plenary-2-theatre', 'plenary-cabaret', 'ph:Plenary photo', 'ph:Plenary photo'])

def vr_tour():
    return page('plan/virtual-tour', 'Virtual tour', 'plan/virtual-tour.html', 'plan', 'CCC_vr_tour_concept_v5', group='Plan', nav='Virtual tour',
                crumbs=[('Home', 'home'), ('Plan', 'plan'), ('Rooms and spaces', 'plan/rooms-and-spaces'), ('Virtual tour', 'plan/virtual-tour')], body=[
        page_title('Step inside the Centre', 'Walk through our spaces in 360°. Jump to a room, check its capacities and share it with your team.', 'Virtual tour'),
        vr_viewer('trinity-lounge', 'Trinity Room', [('Banquet', '[000]'), ('Area', '[000] sqm'), ('Pre-function space', 'Yes')],
                  '[Placeholder for the existing VR tool. Hotspot tags pull capacity data from the space database.]'),
        tiles([('Plenary Rooms', 'plenary-1-theatre', '@plan/rooms/plenary-rooms'), ('Mezzanine Exhibition', 'exhibition-concourse', '#'), ('Arena', 'ph:', '#'), ('Auditorium', 'ph:', '#'),
               ('Trinity Room', 'room-trinity-empty', '@plan/rooms/trinity-rooms'), ('Meeting rooms', 'ph:', '#'), ('City Terrace', 'foyer-event-setup', '#')], 'Jump to a space', active='Trinity Room'),
        docs([dict(title='Floorplans', meta='Level-by-level plans for every space, to go with the tour.')], tint=True),
        video('Cairns Convention Centre walkthrough', 'foyer-crocodile-art', 'Watch the walkthrough', 'A guided look around the Centre, from arrival to the Arena and Auditorium.',
              '[Placeholder: video embedded in the page. Player and chapters to be confirmed.]', [('Arrival &amp; foyer', '0:00'), ('Plenary Rooms', '0:35'), ('Arena', '1:05'), ('Auditorium', '1:25'), ('Trinity Room', '1:45')]),
        band('Prefer to see it in person?', "Book a site visit and we'll walk you through the spaces. [Copy to confirm.]", [('Book a site visit', '@contact/sales-enquiry')]),
        note('Concept only: tour tool, capacities, layouts and copy are placeholders to be confirmed.'),
        NEWS(),
        enquiry(),
    ])

def menus():
    return page('plan/menus', 'Food and beverage', 'plan/menus.html', 'plan', 'CCC_menus_concept_v10', group='Plan', nav='Menus', body=[
        hero('A taste of Tropical North Queensland.', 'Seasonal menus from Executive Chef David Hart and the culinary team.', 'food-share-plates', 'Food &amp; beverage',
             [('Download full menu', '#'), ('Request a menu', '@contact/sales-enquiry')]),
        split('Executive Chef', ['With a passion for using only the best seasonal produce and a food philosophy of simple, fresh and local, Executive Chef, David Hart, has developed a menu where every guest will find something they love and taste flavour combinations they have never experienced before.',
                                  'With an abundance of native ingredients; tropical fruits, fresh vegetables, local beef, dairy products, coffee, vanilla, chocolate, and a large array of seafood available in our region, our passionate culinary team has created a menu that will take your event experience to the next level.',
                                  'Our menu is more than just food, it is about giving guests a taste of our region, Tropical North Queensland.'],
              'ph:Executive Chef David Hart', sub='David Hart', btns=[('Download full menu', '#')], reverse=True, tone='tint'),
        cards([dict(img=i, title=n, link=('Download menu [PDF]', '#')) for n, i in [('Breakfast', 'food-breakfast'), ('Morning &amp; afternoon tea', 'food-opera-cake'), ('Lunch', 'food-salad'),
                                                                                  ('Plated menus', 'food-plated-entree'), ('Canapés', 'food-tartlets'), ('Beverages', 'drinks-cocktails')]],
              3, 'Our menus', 'Download a menu to see the full range, or talk to the team about building your own.', variant='tall',
              after='<div style="margin-top:22px">' + buttons([('Download full menu', '#', 'dark'), ('Dietary requirements and allergens', '#faqs', 'link')]) + '</div>'),
        video('Cairns Convention Centre Menu', 'menu-video-poster', 'Watch the menu', "A look at what's on the plate at the Centre.", length='1:45'),
        split('Burii: On The Fire', ["Here, where rainforest meets reef, one of the world's oldest living cultures has walked, gathered, eaten, danced and sung for countless generations.",
                                     'Burii, meaning on the fire, is a First Nations menu inspired by Country, culture and connection, respectfully shared through the stories and knowledge of Gimuy Walubara Yidinji Elder, Professor Henrietta Marrie.'],
              'food-oyster', btns=[('Explore the Burii Menu', '@about/burii', 'link')], h='h2'),
        split('Sustainable food service', "We source from local suppliers wherever we can. It backs established and emerging Far North Queensland businesses, cuts food miles and puts fresher, more ethically sourced food on your guests' plates.",
              'ph:Chef with a local grower', numbered=[('Seasonal and local', 'All seasonal fruit and vegetables are sourced locally, working directly with Tablelands farmers and suppliers so produce arrives fresh from the region.'),
                                                      ('Responsibly caught seafood', 'Premium line-caught seafood from our coastal location, from suppliers aligned with the <a href="#">Queensland Sustainable Fisheries Strategy</a>.'),
                                                      ('Local Produce Map', 'See where your food comes from, from the farm gate to the plate.', ('Explore the Local Produce Map', '@plan/local-produce-map'))],
              reverse=True, tone='tint'),
        cards([dict(variant='soft', label='Rooms &amp; spaces', title='Pair your menu with a space', text='Find the right room for your numbers and layout.', link=('Explore rooms and spaces', '@plan/rooms-and-spaces')),
               dict(variant='soft', label='For organisers', title='Event planner resources', text='Spec sheets, floorplans, capacity charts and bid support.', link=('Planner resources', '@plan/planner-resources'))],
              2, 'Plan the rest of your event'),
        faq([('Can you cater for dietary and allergen requirements?', '[Answer to confirm: dietary process, allergen information, how far ahead to advise.]'),
             ('Is there a minimum number for catering?', '[Answer to confirm.]'), ('Can we customise a menu?', '[Answer to confirm.]'), ('How far ahead do we need to order?', '[Answer to confirm.]')],
            'Food &amp; beverage FAQs', id='faqs'),
        tip_band('Ready to talk menus?', "Tell us your numbers and the occasion, and we'll suggest a menu.", [('Request a menu', '@contact/sales-enquiry')]),
        note('Concept only: menus, suppliers, copy and photos are placeholders to be confirmed.'),
        enquiry(),
    ])

def av():
    return page('plan/audio-visual', 'Audio visual, technology and IT', 'plan/audio-visual.html', 'plan', 'CCC_av_concept_v3', group='Plan', nav='Audio visual', body=[
        hero('AV built into every room.', 'An in-house AV and ICT team, integrated technology and support for hybrid and live-streamed events.', 'plenary-conference-screens',
             'Audio visual, technology &amp; IT', [('Talk to our AV team', '@contact'), ('Download spec sheet', '#')],
             stats_=[('15 m', 'screen, three-projector blend'), ('4K', 'PTZ and webcast cameras'), ('3&times;', 'redundant internet'), ('In-house', 'AV and ICT team')]),
        intro_split('State-of-the-art AV, integrated across every room.', ["The Centre's AV integration spans all rooms and spaces, giving planners the flexibility to meet even the most demanding requirements.",
                    'Our in-house technology team brings best practice, creativity and a passion for success to every event, so audiences are connected and inspired.'], 'h2 plain', label='In-house technology'),
        video('Cairns Convention Centre AV', 'plenary-conference-screens', 'Watch our AV in action', 'A look at the technology and the team behind it.',
              '[Placeholder: AV video embedded in the page. Video and length to be confirmed.]', length='1:30'),
        cards([dict(img='plenary-conference-screens', title='15 m screen', text='Three-projector blend that can show multiple content at once.'),
               dict(img='ph:', title='LED walls', text='Large-format, configurable to your event.'),
               dict(img='ph:', title='Digital lecterns', text='Preview monitor, microphone, laptop connection and slide advancer built in.'),
               dict(img='trinity-lounge', title='Meyer Sound audio', text='In the Auditorium and Trinity Room. Immersive Ready.'),
               dict(img='show-dancers', title='RGB lighting', text='With brand colour matching, including the Terrace.'),
               dict(img='ph:', title='Cameras &amp; projection', text='PTZ cameras and laser projectors across the rooms.')],
              3, 'Our technology', "What's available, and where."),
        cta_band('Reach beyond the room', 'In-room and virtual audiences, live speaker integration and webcasting, with 4K cameras, triple-redundancy internet and onsite AV and ICT teams.',
                 'ph:Photo: webcast or hybrid session', 'Hybrid &amp; live-streamed', chips=['Webcasting', '4K cameras', 'Redundant internet']),
        gallery([('plenary-conference-screens', '[Caption: 15 m screen in the Plenary]'), 'ph:AV photo', 'trinity-lounge', 'show-dancers'], intro='See the technology at work across the Centre.', more=('View all 10 photos', '#')),
        cards([dict(variant='plain', title='Rigging', text='Primary (top point) rigging, banner hanging and most secondary rigging. [Load limits to confirm.]'),
               dict(variant='plain', title='Speaker preparation', text='A private rehearsal space, with support on hand for last-minute changes.')], 2, 'Services'),
        table(['', 'Laser projection', 'PTZ cameras', 'Meyer audio', 'RGB lighting', 'Hearing loop'],
              [['Auditorium', 'y', 'o', 'y', 'y', 'o'], ['Arena', 'y', 'o', 'o', 'y', 'o'], ['Plenary', 'y', 'o', 'o', 'y', 'o'], ['Trinity Room', 'y', 'o', 'y', 'y', 'o'], ['Meeting rooms', 'y', 'y', '-', '-', 'y']],
              'AV by space', 'What each room offers. [Some details to confirm with the AV team.]', legend=True),
        cards([dict(variant='soft', label='Download', title='AV spec sheet [PDF]', text='Room-by-room equipment and technical details.', link=('Download', '#', 'down')),
               dict(variant='soft', label='For organisers', title='Event planner resources', text='Spec sheets, floorplans, capacity charts and bid support.', link=('Planner resources', '@plan/planner-resources'))], 2),
        faq([('Is AV included in room hire?', "[Answer to confirm: what's standard and what's an add-on.]"), ('Can we bring our own AV supplier?', '[Answer to confirm.]'),
             ('Can you run a hybrid or live-streamed event?', '[Answer to confirm.]'), ('How early should we brief the AV team?', '[Answer to confirm.]')], 'AV FAQs'),
        tip_band('Talk to our AV team', "Tell us about your event and we'll recommend the right set-up. (07) 4042 4200", [('Contact the team', '@contact')]),
        note('Concept only: equipment details are from the current site; the room matrix, photos and FAQ answers are to be confirmed.'),
        enquiry(),
    ])

def pages():
    out = [plan_page(), why_cairns(), spaces(), room_page(TRINITY), room_page(PLENARY), vr_tour(), menus(), av()]
    try:
        import pages_plan2
        out += pages_plan2.pages()
    except ModuleNotFoundError as e:
        if e.name != 'pages_plan2': raise
    return out
