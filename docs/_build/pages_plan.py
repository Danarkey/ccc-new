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


PLAN_TAILOR = [
            dict(img='food-canapes', kicker='Menus', title='Fresh, local, seasonal.', text='Our menu is more than just food, it is about giving guests a taste of Tropical North Queensland.', link=('See the menus', '@plan/menus')),
            dict(img='auditorium-stage', kicker='Audio visual', title='Technology and IT.', text='In-house audio, visual production and technology for events of every size.', link=('Explore audio visual', '@plan/audio-visual')),
            dict(img='csr-great-reef-census', kicker='Make an impact', title='Give back during your event.', text='Add community impact to your event with reef, turtle and rainforest programs.', link=('Community engagement', '@about/community')),
]

PLAN_RESOURCES = [
            ('Support', 2, [
                dict(icon='users', feature=True, title='Planning support', text='Business Events Cairns &amp; Great Barrier Reef offers a complimentary service for planners considering the region. [Confirm services and link.]', link=('Learn more', '#')),
                dict(icon='funding', feature=True, title='Event funding support', text='State and federal funding programs may be available for your event. See how the Centre can help bring it to Cairns.', link=('Explore funding', '@plan/event-funding')),
            ]),
            ('Guides and information', 4, [
                dict(icon='doc', title='Event planner resources', text='Fact sheets, floor plans, specifications and forms in one place.', link=('Go to planner resources', '@plan/planner-resources')),
                dict(icon='pin', title='Why Cairns', text='Two World Heritage sites, a compact walkable city and 30+ years of business events.', link=('Discover', '@plan/why-cairns')),
                dict(icon='access', title='Accessibility', text='Getting in, getting around and the support available for guests at the Centre.', link=('Plan an accessible event', '@visit/accessibility')),
                dict(icon='leaf', title='Sustainability', text='Designed for energy efficiency and a lighter footprint.', link=('Our commitment', '@about/sustainability')),
            ]),
]

def plan_page():
    return page('plan', 'Plan your event', 'plan/index.html', 'plan', 'CCC_plan_concept_v7', nav='Plan', group='Plan', elementor='Page (section parent)', body=[
        hero_layered('Exceptional events', 'begin in Cairns.',
                     'Smooth, flexible event planning with an experienced team behind you, from small meetings to large-scale conference, exhibitions and concerts.',
                     'plenary-conference-screens', ['gala-dinner', 'food-canapes', 'exhibition-visitors'], None,
                     [('Start your enquiry', '@contact/sales-enquiry'), ('Explore spaces', '@plan/rooms-and-spaces', 'outline-light')],
                     []),
        events_under_one_roof([
            dict(img='conference-speaker', label='Conferences and conventions', title='Conferences and conventions', text='Purpose-built for conferences and conventions in Tropical North Queensland.', href='@plan/conventions', cta='More info'),
            dict(img='exhibition-hall', label='Exhibitions', title='Exhibitions', text='A flexible, full-service venue for exhibitions and trade shows, including the Arena.', href='@plan/exhibitions', cta='More info'),
            dict(img='conference-panel', label='Meetings and seminars', title='Meetings and seminars', text='Multi-functional rooms in a range of sizes for meetings and sessions.', href='@plan/meetings', cta='More info'),
            dict(img='gala-table-portrait', label='Functions and gala dinners', title='Functions and gala dinners', text='Black-tie galas, corporate functions, awards nights and fundraisers.', href='@plan/gala-dinners', cta='More info'),
            dict(img='concert-stage', label='Concerts and entertainment', title='Concerts and entertainment', text='Concerts and sporting events, from intimate shows to large crowds.', href='@plan/concerts', cta='More info'),
        ], id='event-types', after=ready_card(), stats_=()),
        cards([
            dict(img='centre-3d-model', badge='3D model', title='Rooms and spaces', text='Capacity charts, floor plans and an interactive 3D model of the building.', link=('Explore rooms and spaces', '@plan/rooms-and-spaces')),
            dict(img='room-pre-function', badge='360°', title='VR tours', text='Walk through our flexible spaces online, from the dollhouse view to room level.', link=('Take the virtual tour', '@plan/virtual-tour')),
        ], 2, 'Explore the venue', 'See how our spaces work for your event before you visit.', id='explore-the-venue'),
        tall_cards(PLAN_TAILOR, 'Tailor your event', 'Explore the options that bring your event to life.', id='tailor-your-event'),
        parallax_band('Plan beyond the venue.', 'Connect your event with the industries and expertise of Cairns, local strengths to build your program around.',
                      'industry-aviation', btn_=('Explore key industries', '@plan/key-industries'), id='key-industries',
                      aside=feature_card('[How an industry event thrived in Cairns]', None, 'Case study', [('[000]', 'delegates'), ('[00]%', 'from interstate'), ('[$0m]', 'economic impact')],
                                         ('Read the story', '@news-media/case-study'), img_='delegates-buffet')),
        resource_tiles(PLAN_RESOURCES, 'Planning resources', 'Support, guides and information to help you plan your event.', id='planning-resources'),
        faq([('How many delegates can the Centre host?', 'The Centre is designed to host conferences of up to 2,500 delegates. [Confirm by layout.]'),
             ('How far is the airport from the Centre?', 'Cairns Airport is about 10 minutes from the city centre. [Add transfer options.]'),
             ('What accommodation is nearby?', '[Answer to confirm.]'), ('Is the venue accessible?', '[Answer to confirm. Link to the Accessibility page.]')],
            'FAQs', id='plan-faqs', lines=True),
        note('Concept only: Plan page content is from the current site; items in brackets and photos are to be confirmed.'),
        NEWS(),
        enquiry(),
        chapter_bar([('Events', '#event-types'), ('Venue', '#explore-the-venue'), ('Tailor', '#tailor-your-event'),
                     ('Industries', '#key-industries'), ('Resources', '#planning-resources'), ('FAQs', '#plan-faqs')]),
    ])

WHY_PLACES = [  # (name, category, label x %, label y %, place x %, place y %, photo or 'ph', travel time, blurb)
            ('The Esplanade', 'Explore', 51.2, 23.1, 48.8, 28.3, 'esplanade-bench-waterfront', '[0] min walk', 'Palm-lined waterfront boardwalk, parks and public art.'),
            ('Cafes, restaurants and bars', 'Dine &amp; drink', 56.0, 28.9, 52.5, 33.3, 'food-share-plates', '[0] min walk', 'Waterfront dining along the Esplanade.'),
            ('Esplanade Lagoon', 'Explore', 63.8, 33.6, 60.9, 38.9, 'esplanade-lagoon', '[0] min walk', 'Free saltwater swimming lagoon on the foreshore. [to confirm]'),
            ('Marina Waterfront Dining', 'Reef &amp; marina', 80.4, 34.4, 76.9, 39.4, 'cairns-marina-aerial', '[0] min walk', 'Restaurants and bars overlooking the marina.'),
            ('Restaurants and bars', 'Dine &amp; drink', 76.8, 45.3, 74.4, 46.7, 'drinks-cocktails', '[0] min walk', 'Bars and restaurants around the waterfront.'),
            ('Reef trips', 'Reef &amp; marina', 79.1, 57.3, 76.0, 52.0, 'reef-turtle', '[0] min walk', 'Daily departures to the Great Barrier Reef from the Reef Fleet Terminal.'),
            ('Hotel precinct (waterfront)', 'Stay', 70.8, 40.0, 68.8, 42.2, 'ph', '~5 min walk', 'Waterfront hotels near the marina. [Hotels to confirm]'),
            ('The Reef Hotel Casino', 'Stay', 54.1, 49.1, 53.8, 45.6, 'reef-hotel-casino', '~5 min walk', 'Hotel and casino in the heart of the city.', 9.8),
            ('Hotel precinct (city)', 'Stay', 38.5, 65.8, 37.5, 62.0, 'ph', '~5 min walk', 'City hotels a short walk from the Centre. [Hotels to confirm]'),
            ('Cairns Art Gallery', 'Explore', 56.3, 37.3, 51.9, 41.0, 'ph', '[0] min walk', 'Regional gallery on the Esplanade precinct. [to confirm]'),
            ('Night Markets', 'Dine &amp; drink', 46.5, 39.6, 45.0, 40.5, 'ph', '[0] min walk', 'Evening food court and market stalls.'),
            ('Cairns Aquarium', 'Explore', 39.8, 35.1, 39.0, 38.9, 'cairns-aquarium-tank', '[0] min walk', 'Aquarium showcasing the Reef and rainforest waterways.'),
            ("Rusty's Markets", 'Dine &amp; drink', 25.0, 42.4, 25.6, 40.0, 'rustys-market-fruit', '[0] min walk', 'Weekend produce markets with tropical fruit and local food.'),
            ('Cairns Central Shopping Centre', 'Explore', 12.1, 39.3, 6.0, 37.0, 'ph', '[0] min walk', 'Shopping centre and Cairns railway station.'),
            ('Cairns Botanic Gardens', 'Explore', 25.0, 10.9, 22.8, 16.4, 'ph', '[00] min drive', 'Tropical gardens at the foot of Mount Whitfield.'),
            ('Cairns International Airport', 'Getting around', 50.0, 8.9, 47.5, 14.2, 'ph', '~10 min drive', 'Domestic and international flights, about 10 minutes from the city centre.'),
]

def why_cairns():
    return page('plan/why-cairns', 'Why Cairns', 'plan/why-cairns.html', 'plan', 'CCC_why_cairns_concept_v26', group='Plan', body=[
        hero_statement('Bring your event to a destination', 'delegates say yes to.', 'A world-class venue between two World Heritage sites, built for up to 2,500 delegates.',
                       'cairns-esplanade-aerial', None, [('Enquire', '@contact/sales-enquiry'), ('Download the corporate brochure', '#', 'outline-light')],
                       [('2,500', 'delegate conference capacity'), ('30', 'years of business events'), ('2', 'World Heritage sites'), ('2&times;', "AIPC World's Best Congress Centre")]),
        reasons([
            ('daintree-coast-aerial', 'A globally sought-after destination', 'An extraordinary setting where two UNESCO World Heritage-listed wonders meet: the Great Barrier Reef and the ancient Wet Tropics rainforest.', ''),
            ('centre-facade-day', 'A world-class venue', 'An internationally recognised, award-winning convention centre delivering exceptional business events.', ''),
            ('airport-qantas-tail', 'More connected than ever', 'Expanding international air connectivity and direct domestic services make Cairns increasingly accessible to delegates from around the world.', ''),
            ('rainforest-dome-photographer', 'Experiences beyond the conference', 'Local culture, regional dining and unforgettable natural encounters that enrich every event.', ''),
        ], 'Why choose Cairns.'),
        experience_bento([('reef-sand-cay-helicopter', None, 'Great Barrier Reef', 'https://businesseventscairns.org.au/planning-resources/attractions-experiences/reef/'), ('rainforest-river-mist', None, 'Wet Tropics Rainforest', 'https://businesseventscairns.org.au/planning-resources/attractions-experiences/rainforest/'),
                          ('delegates-esplanade', None, 'Program inspiration', 'https://businesseventscairns.org.au/program-inspiration/'), ('first-nations-portrait-inlet', None, 'First Nations experiences', 'https://businesseventscairns.org.au/planning-resources/attractions-experiences/indigenous/'),
                          ('wildlife-koala-joey', None, 'Wildlife', 'https://businesseventscairns.org.au/planning-resources/attractions-experiences/wildlife/'), ('bar-cocktails-friends', None, 'Restaurants &amp; Bars', 'https://businesseventscairns.org.au/planning-resources/restaurants-bars/'), ('csr-great-reef-census', None, 'Corporate Social Responsibility', 'https://businesseventscairns.org.au/planning-resources/corporate-social-responsibility/')],
                         'Give your delegates more to discover.', 'From the Reef to the rainforest, all within easy reach of the Cairns Convention Centre.',
                         None, None,
                         ('Explore Planning Resources', 'https://businesseventscairns.org.au/planning-resources/')),
        flight_globe((-16.88, 145.75), [
            dict(name='Brisbane', lat=-27.38, lon=153.12, type='dom', time='2:25 hrs', side='t'),
            dict(name='Sydney', lat=-33.94, lon=151.18, type='dom', time='3:10 hrs'),
            dict(name='Melbourne', lat=-37.67, lon=144.84, type='dom', time='3:20 hrs'),
            dict(name='Adelaide', lat=-34.95, lon=138.53, type='dom', time='3:00 hrs'),
            dict(name='Perth', lat=-31.94, lon=115.97, type='dom', time='4:10 hrs'),
            dict(name='Darwin', lat=-12.41, lon=130.88, type='dom', time='2:30 hrs'),
            dict(name='Gold Coast', lat=-28.16, lon=153.5, type='dom', time='2:15 hrs', side='b'),
            dict(name='Alice Springs', lat=-23.81, lon=133.9, type='dom', time='2:20 hrs'),
            dict(name='Singapore', lat=1.36, lon=103.99, type='intl', time='6 hrs+', meta='Singapore Airlines'),
            dict(name='Bali', lat=-8.75, lon=115.17, type='intl', time='4 hrs+', meta='Jetstar'),
            dict(name='Tokyo', lat=35.77, lon=140.39, type='intl', time='7 hrs+', meta='Jetstar', side='t'),
            dict(name='Osaka', lat=34.43, lon=135.23, type='intl', time='7 hrs+', meta='Jetstar', side='b'),
            dict(name='Fiji (Nadi)', lat=-17.76, lon=177.44, type='intl', time='4 hrs+', meta='Fiji Airways'),
            dict(name='Port Moresby', lat=-9.44, lon=147.22, type='intl', time='1 hr+'),
            dict(name='Auckland', lat=-37.0, lon=174.79, type='intl', time='4 hrs+'),
            dict(name='London', lat=51.47, lon=-0.45, type='conn', via='Singapore'),
            dict(name='Frankfurt', lat=50.04, lon=8.56, type='conn', via='Singapore'),
            dict(name='Vancouver', lat=49.19, lon=-123.18, type='conn', via='Fiji (Nadi)'),
            dict(name='San Francisco', lat=37.62, lon=-122.38, type='conn', via='Fiji (Nadi)'),
            dict(name='Los Angeles', lat=33.94, lon=-118.41, type='conn', via='Fiji (Nadi)'),
            dict(name='Dallas', lat=32.9, lon=-97.04, type='conn', via='Fiji (Nadi)'),
            dict(name='Santiago', lat=-33.39, lon=-70.79, type='conn', via='Sydney'),
        ], [('Europe and the United Kingdom', '19 hrs+', 'Connections through Singapore, Dubai or Hong Kong.'),
            ('South and North East Asia', '7 hrs+', 'Direct, or connect through Tokyo, Osaka and Bali.'),
            ('North America and Canada', '16 hrs+', 'Connections through Fiji (Nadi).')],
           [('7', 'international cities with direct flights'), ('27', 'domestic destinations with direct flights'), ('7 km', 'from the airport to the CBD'),
            ('3&times;', 'Airport of the Year: 2023, 2024 and 2025 Australian Aviation Awards')],
           'Cairns is closer than you think.', 'Cairns Airport is just 7 km from the city centre, with direct flights to major domestic and international cities. Choose a filter or drag the globe to explore.', id='closer-than-you-think', footnote='*Times vary depending on the flight path and stopover durations.'),
        compact_map('compact-city-map', (18.8, 73.0), WHY_PLACES, ['All', 'Stay', 'Dine &amp; drink', 'Explore', 'Reef &amp; marina', 'Getting around'],
        [('~8 min', 'Airport to the Convention Centre'), ('[000]', "hotel rooms within [X] minutes' walk"), ('[0] min', 'walk to the waterfront and dining'), ('[0] min', 'to the Reef Fleet Terminal')],
        'Everything&rsquo;s a short walk away.', 'Click a place on the map to zoom in and see how far it is from the Centre.',
        alt='Aerial map of central Cairns showing the Convention Centre, Esplanade, marina, hotels and attractions'),
        parallax_band('Over 8,000 hotel rooms.', 'From waterfront resorts to city hotels, with many a short walk from the Centre.',
                      'hotel-crystalbrook-render', btn_=('Discover accommodation', 'https://businesseventscairns.org.au/planning-resources/accommodation/'), id='accommodation'),
        cuisine_feature('food-tuna-mango', 'Local, tropical cuisine.', ('Discover our menu', '@plan/menus'), ['food-mango-dome', 'food-barramundi'],
                        chef=('chef-david-hart', 'David Hart', 'Executive Chef'), intro='Menus that give guests a taste of Tropical North Queensland.', id='cuisine'),
        blue_tile('Build local expertise into your event.', 'Tap into Cairns&rsquo; diverse industries, leading researchers and local expertise to enrich your programme. From specialist speakers and technical tours to knowledge exchange and industry collaboration, create meaningful connections that deliver real value for your delegates.',
                  ('Explore key industries', '@plan/key-industries'), id='key-industries', img_='industry-aviation'),
        venue_hero('A world-class venue.', 'The Cairns Convention Centre is a world-class venue ideal for business events with 300 to 2,500 delegates. Managed by the global venue management company Legends Global, the Centre offers everything you would expect from an international venue, including state-of-the-art facilities and advanced technology, all surrounded by breathtaking views.',
                   'centre-aerial-dusk', id='facilities',
                   aside=rooms_overlay(ROOMS, 'Trinity Room', intro='35 spaces for 4 to 5,000 guests.', all_link=('Explore all rooms and spaces', '@plan/rooms-and-spaces'), id='rooms-and-spaces')),
        impact_cards('Purpose beyond the programme.',
                     'Cairns offers unique opportunities for delegates to engage meaningfully with the region. From sea turtle conservation to reef restoration and rainforest regeneration, enrich your event with experiences that deepen connections to the destination and leave a positive legacy for generations to come.',
                     [(im, ('Reforest' if a == 'Ecosystem regeneration' else a), b) for im, (a, b) in zip(('csr-turtle-feeding', 'csr-coral-nursery', 'csr-tree-planting'), GIVE_BACK_STOPS)],
                     btns=[('Learn more', '@about/community')], id='give-back'),
        event_support('We&rsquo;re with you all the way.',
                      'From your first enquiry to your closing session, the Cairns Convention Centre is here to support your event, with a range of opportunities to help you attract delegates, fund your event and plan with confidence.',
                      [],
                      ('koala-joey', 'Watch an example of our destination video', '#'),
                      [('funding', 'Event funding support', 'Cairns Convention Centre', 'State and federal funding programs may be available for your event. See how the Centre can help bring it to Cairns.', ('Explore funding', '@plan/event-funding')),
                       ('users', 'Planning support', 'Business Events Cairns &amp; Great Barrier Reef', 'A complimentary service for planners considering the region. [Confirm services and link.]', ('Learn more', '#'))], id='event-support', cards_title='Funding and planning support',
                      tile=('Marketing support', 'The Cairns Convention Centre will support your team to promote your event to your delegates and regional community.', ('Get the marketing support pack', '@plan/planner-resources'))),
        planner_support([],
        None,
        [('How many delegates can the Centre host?', 'The Centre is designed to host conferences of up to 2,500 delegates. [Confirm by layout.]'),
         ('How far is the airport from the Centre?', 'Cairns Airport is about 10 minutes from the city centre. [Add transfer options.]'),
         ('What accommodation is nearby?', '[Answer to confirm.]'),
         ('Is the venue accessible?', '[Answer to confirm. Link to the Accessibility page.]')],
        None, id='planning-support'),
        note('Concept only: headline, copy, statistics, quotes and photos are drafts or stand-ins to be confirmed.'),
        NEWS(),
        enquiry(),
    ])

TOUR_AREAS = {  # clickable shapes traced from the live site's Draw Attention map (hotspot set 1225), % of centre-3d-model-clean.jpg
    'Arena': '60.8,14.2 59.3,15.3 60.4,16.4 61.9,17.4 63.4,18.5 64.8,19.8 66.2,21.2 67.7,22.5 69.1,23.9 70.5,25.2 71.9,26.6 73.1,28.4 74.3,30.1 75.5,31.9 76.8,30.8 78.2,30.1 79.3,28.3 80.6,27.3 82.0,26.1 83.2,24.5 84.6,23.2 86.0,22.2 87.2,20.6 88.5,19.4 88.5,17.3 87.9,14.9 87.4,13.1 85.9,12.1 84.4,11.1 82.8,10.0 81.3,9.0 79.8,8.0 78.3,7.0 77.0,5.4 75.4,4.9 73.8,4.9 72.1,4.9 70.8,5.9 69.3,7.1 67.8,8.2 66.3,9.2 64.8,10.3 63.3,11.3 61.8,12.4 60.2,13.5',
    'Auditorium': '56.3,18.0 57.8,19.3 59.3,20.6 60.8,20.3 62.4,21.2 63.8,22.4 65.3,23.7 66.7,24.9 68.2,26.2 69.6,27.6 71.0,29.1 72.3,30.6 71.9,32.6 72.6,33.6 73.1,34.9 71.8,36.4 70.4,37.9 69.0,39.3 67.7,40.8 66.3,42.3 64.9,43.8 63.6,45.2 62.0,46.1 60.7,47.5 59.6,49.0 58.5,47.1 57.3,45.3 56.2,43.4 55.0,41.6 53.9,39.7 52.7,37.8 51.6,36.0 50.4,34.1 49.2,32.5 47.8,31.1 46.4,29.7 45.0,28.3 46.5,27.1 48.0,25.9 49.5,24.7 51.0,23.6 52.5,22.4 54.0,21.2 55.4,20.0',
    'Plenary': '12.6,33.8 11.1,34.7 9.5,35.7 8.0,36.6 6.4,37.6 4.9,38.5 3.4,39.5 2.8,41.4 2.9,44.0 3.0,46.5 4.1,48.4 5.2,50.4 6.2,52.3 7.3,54.2 8.4,56.2 9.8,54.8 11.1,53.4 12.5,52.0 13.9,50.5 15.2,49.0 16.6,47.6 17.6,45.5 18.6,43.5 19.6,41.5 20.6,39.4 21.5,37.4 20.8,36.3 19.1,35.8 17.5,35.3 15.9,34.8 14.2,34.3',
    'Meeting Rooms': '37.6,28.6 36.2,30.0 34.8,31.4 33.5,33.1 32.2,34.8 31.0,36.5 29.7,38.3 28.6,40.1 27.8,42.4 27.0,44.7 26.2,47.0 27.5,47.8 29.1,48.5 30.8,49.1 32.4,49.6 34.1,49.8 35.8,50.0 37.5,50.2 39.2,50.4 40.8,50.6 42.5,50.8 44.2,51.0 45.9,51.2 47.6,51.4 49.3,51.6 51.0,51.8 52.6,52.0 52.5,51.7 50.9,51.1 49.2,50.4 47.6,49.8 46.0,49.1 44.3,48.5 42.7,47.9 41.0,47.2 39.4,46.6 37.9,45.9 39.0,44.0 40.1,42.0 40.0,39.5 40.7,37.4 41.8,35.5 41.5,33.0 40.6,31.1 39.1,29.9 | 31.9,72.6 31.4,75.1 30.8,77.5 30.3,80.0 31.9,80.6 33.5,81.2 35.2,81.8 36.8,82.4 38.5,82.8 40.2,83.1 41.8,83.4 43.5,83.7 45.2,83.8 46.9,83.8 48.6,83.7 50.3,83.6 52.0,83.3 53.6,83.0 55.3,82.7 57.0,82.3 58.6,81.7 59.6,80.1 59.8,77.5 59.9,75.0 60.1,72.4 58.6,73.0 56.9,73.7 55.3,74.4 53.6,75.0 52.0,75.3 50.3,75.6 48.6,76.0 46.9,76.1 45.2,76.0 43.6,76.0 41.9,75.8 40.2,75.5 38.5,75.0 36.9,74.6 35.2,74.1 33.6,73.4',
    'Trinity Room': '40.6,59.8 39.0,60.9 37.5,61.9 35.9,63.0 34.4,64.1 33.6,66.2 33.0,68.6 32.5,71.1 33.8,72.1 35.4,73.0 37.0,73.8 38.7,74.2 40.4,74.5 42.1,74.8 43.8,75.1 45.4,75.2 47.1,75.2 48.8,75.2 50.5,74.9 52.2,74.5 53.9,74.0 55.5,73.6 57.2,73.2 58.9,72.5 60.5,71.6 60.5,69.7 59.9,67.3 59.2,65.0 58.6,62.6 57.4,61.0 55.8,60.2 54.1,59.5 52.5,59.5 50.8,59.5 49.1,59.6 47.4,59.6 45.7,59.7 44.0,59.7 42.3,59.8',
    'Trinity Terrace': '16.2,47.9 17.8,48.8 19.0,49.6 18.3,50.8 19.8,51.9 21.2,53.0 22.7,54.1 24.2,55.2 24.1,56.7 23.0,58.6 21.8,60.4 20.6,62.2 19.5,64.0 18.2,63.7 16.8,62.4 15.3,61.0 13.9,59.7 12.5,58.3 11.1,57.0 9.7,55.7 10.9,54.1 12.3,52.6 13.6,51.0 14.9,49.5',
    'Mezzanine Exhibition': '8.8,56.2 8.1,58.3 8.9,60.5 9.7,62.7 11.1,64.1 12.5,65.5 13.9,66.9 15.2,68.3 16.6,69.8 18.0,71.2 19.4,72.6 20.6,73.1 21.5,70.9 22.4,68.8 23.3,66.7 24.2,64.6 25.1,62.5 26.1,60.3 25.8,58.1 24.9,57.8 23.6,59.5 22.4,61.2 21.2,62.9 20.0,64.7 18.7,65.5 17.3,64.2 15.9,62.9 14.5,61.5 13.1,60.2 11.7,58.9 10.2,57.6',
    'City Terrace': '63.7,61.7 64.3,64.7 63.9,67.7 64.4,69.5 66.4,69.5 68.3,68.5 70.0,66.8 71.6,64.8 73.2,62.7 74.8,60.7 76.3,58.7 77.9,56.7 79.5,54.6 81.1,52.6 82.7,50.6 84.2,48.6 85.8,46.6 87.4,44.6 89.0,42.5 90.6,40.5 92.1,38.5 93.7,36.5 95.3,34.5 96.9,32.4 96.0,31.0 94.1,29.7 94.8,27.2 95.3,25.3 93.6,24.6 91.9,26.4 90.3,28.3 88.6,30.2 87.0,32.1 85.3,34.0 83.7,35.9 82.0,37.7 80.4,39.6 78.7,41.5 77.1,43.4 75.4,45.3 73.8,47.1 72.1,49.0 70.5,50.9 69.3,53.0 69.8,56.0 69.0,59.0 67.7,61.2 65.8,61.9',
}

def spaces():
    by_name = {r['name']: r for r in ROOMS}
    tour = [dict(name=n, img=by_name[n]['img'], areas=[[tuple(map(float, pt.split(','))) for pt in poly.split()] for poly in shapes.split('|')],
                 cap=by_name[n]['cap'], rows=by_name[n]['caps'], text=by_name[n]['text'], href=by_name[n].get('href', '#'))
            for n, shapes in TOUR_AREAS.items() if n in by_name]
    return page('plan/rooms-and-spaces', 'Rooms and spaces', 'plan/rooms-and-spaces.html', 'plan', 'CCC_spaces_concept_v25', group='Plan', elementor='Page + Archive feel (Rooms CPT)', body=[
        hero('Find the right space<br><em>for your event&#46;</em>',  # &#46; keeps this full stop aqua (the build moves a plain '.' outside the highlight)
             'From a 2,500-delegate plenary to intimate boardrooms, all under one roof.', 'burii-terrace', 'Spaces',
             [('Start your enquiry', '@contact/sales-enquiry'), ('Virtual tour', '@plan/virtual-tour')], full=True,
             glass=[('35', 'individual event spaces'), ('2,500', 'delegate conference capacity'), ('5,000', 'seat arena')]),
        building_tour(tour, 'centre-3d-model-clean', 'Take the tour<br>from above.', 'Scroll through the spaces and the model zooms to each one, with its photo and capacities.'),
        download_cards([('Capacity chart', 'Every space, every layout [PDF to add]', '#', 'PDF'), ('Floorplans', 'Ground, level 1 and terraces [PDF to add]', '#', 'PDF'),
                        ('Venue fact sheet', 'Specs, AV and access [PDF to add]', '#', 'PDF')], 'Floorplans and capacities.'),
        space_finder(FINDER_ROOMS, 'How many guests?'),
        space_rail(ROOMS, 'All rooms &amp; spaces.'),
        vr_portal('Step inside<br>before you visit.', 'Walk the Plenary, Arena and Trinity Room in 360&deg; and share the view with your committee.',
                  'room-pre-function', None, ('Launch the VR tour', '@plan/virtual-tour')),
        tall_cards(PLAN_TAILOR, 'Tailor your event', 'Explore the options that bring your event to life.', id='tailor-your-event'),
        resource_tiles(PLAN_RESOURCES, 'Planning resources', 'Support, guides and information to help you plan your event.', id='planning-resources'),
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
        hero('Step inside<br><em>the Centre</em>', 'Walk through our spaces in 360°. Jump to a room, check its capacities and share it with your team.', 'trinity-room', 'Virtual tour'),
        tour_embed('Explore our rooms and spaces',
                   'Take a 360&deg; virtual tour of the Cairns Convention Centre and explore our award-winning spaces from anywhere in the world. Use it to see layouts, finishes and flow.',
                   'https://tour-au.metareal.com/apps/player?asset=7cb8b48d-712f-458d-9496-1d7b40ae9822&starting=tour&autostart=true&labels=1',
                   [('Walk through before you arrive', 'Move room to room at your own pace, and use full screen or a VR headset for the full effect.'),
                    ('Start planning today', 'Use the tour to shortlist your ideal spaces, then get in touch with our sales team for availability. Prefer a live visit? We&rsquo;ll help arrange it.')],
                   btns=[('Make an enquiry', '@contact/sales-enquiry'), ('Explore rooms and spaces', '@plan/rooms-and-spaces')],
                   frame_title='360 degree virtual tour of the Cairns Convention Centre', id='tour', cover='room-pre-function'),
        tiles([('Plenary Rooms', 'plenary-1-theatre', '@plan/rooms/plenary-rooms'), ('Mezzanine Exhibition', 'exhibition-concourse', '#'), ('Arena', 'ph:', '#'), ('Auditorium', 'ph:', '#'),
               ('Trinity Room', 'room-trinity-empty', '@plan/rooms/trinity-rooms'), ('Meeting rooms', 'ph:', '#'), ('City Terrace', 'foyer-event-setup', '#')], 'Jump to a space', active='Trinity Room'),
        docs([dict(title='Floorplans', meta='Level-by-level plans for every space, to go with the tour.')], tint=True),
        video('Cairns Convention Centre walkthrough', 'foyer-crocodile-art', 'Watch the walkthrough', 'A guided look around the Centre, from arrival to the Arena and Auditorium.',
              '[Placeholder: video embedded in the page. Player and chapters to be confirmed.]', [('Arrival &amp; foyer', '0:00'), ('Plenary Rooms', '0:35'), ('Arena', '1:05'), ('Auditorium', '1:25'), ('Trinity Room', '1:45')]),
        band('Prefer to see it in person?', "Book a site visit and we'll walk you through the spaces. [Copy to confirm.]", [('Book a site visit', '@contact/sales-enquiry')]),
        note('Concept only: the 360&deg; tour is the venue&rsquo;s existing Metareal tour; video and other copy are placeholders to be confirmed.'),
        NEWS(),
        enquiry(),
    ])

def menus():
    menu_items = [  # (name, photo, menu PDF)
        ('Breakfast', 'menu-breakfast-bruschetta', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/10/2627-CCC-Breakfast.pdf'),
        ('Morning &amp; Afternoon Tea', 'food-opera-cake', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/07/2627-CCC-Breaks-1.pdf'),
        ('Lunch', 'food-salad', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/07/2627-CCC-Lunch-1.pdf'),
        ('Canap&eacute;s', 'menu-canape-tartlets', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/07/2627-CCC-Canapes.pdf'),
        ('Plated Menu', 'menu-barramundi', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/07/2627-CCC-Plated.pdf'),
        ('Beverages', 'menu-beverages-mocktails', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/07/2627-CCC-Beverage.pdf'),
    ]
    return page('plan/menus', 'Food and beverage', 'plan/menus.html', 'plan', 'CCC_menus_concept_v11', group='Plan', nav='Menus', body=[
        hero_immersive('From the Tablelands<br><em>to your table&#46;</em>', "Simple, fresh and local, cooked by the Centre's own culinary team under Executive Chef David Hart.",
                       'menu-hero-spread', cue=None),
        intro_points('Taste of Tropical North Queensland',
                     'Inspired by our surroundings and the passionate producers of Tropical North Queensland, our menus showcase the best of our region, from rainforest to reef. We champion fresh, local ingredients and proudly serve Australian seafood, supporting local fisheries.',
                     [('Local first', 'Local suppliers prioritised wherever possible.', 'pin'),
                      ('Tablelands grown', 'Seasonal fruit and vegetables sourced locally, working with Tablelands farmers and suppliers.', 'pa:veg'),
                      ('Line-caught seafood', 'Premium, line-caught, with suppliers aligned to the Queensland Sustainable Fisheries Strategy.', 'pa:sea')],
                     ),
        panels([dict(href=h, img=i, label=n, title=n, cta='View menu') for n, i, h in menu_items],
               'Find your menu', 'Hover over a photo to open the menu.', id='our-menus',
               after=btn('Download full menu', 'https://www.cairnsconvention.com.au/wp-content/uploads/2026/10/2627-CCC-Menu-V4.pdf', 'primary', extra=' target="_blank" rel="noopener"')),
        chef_statement(['Simple.', 'Fresh.', 'Local.'], 'Guided by a philosophy of simple, fresh and local, Executive Chef David Hart and his passionate culinary team showcase the best of Tropical North Queensland&rsquo;s seasonal produce. From native ingredients and tropical fruits to premium local meats and seafood, our menus celebrate the region&rsquo;s unique flavours, creating a memorable dining experience for every guest.',
                       None, 'chef-david-hart-bok-choy', id='executive-chef', title='Executive Chef David Hart'),
        provenance('Locally sourced',
                   ['At the Cairns Convention Centre, we source from local suppliers wherever possible, helping both established and emerging businesses grow and showcase their products.',
                    'All seasonal fruit and vegetables come directly from Tablelands farmers, delivering fresh produce while reducing food miles and supporting sustainable agriculture.',
                    'Our coastal location means premium, line-caught seafood, sourced from suppliers who align with the <a href="https://www.dpi.qld.gov.au/business-priorities/fisheries/strategy" target="_blank" rel="noopener">Queensland Sustainable Fisheries Strategy</a> and responsible fisheries management.',
                    'By prioritising sustainability and local sourcing, we reduce our environmental footprint and deliver fresh, high-quality, ethically sourced produce to our guests.'],
                   ('Explore the local produce map', '@plan/local-produce-map'), 'produce-map-preview', None,
                   [],
                   id='sustainable-food-service'),
        video('Cairns Convention Centre Menu', 'kitchen-plating', youtube='YDi0f_WFSjE'),
        drift_gallery(['menu-pork-share', 'menu-prawn-plate', 'menu-dessert-peach', 'menu-chicken-plate', 'menu-tuna', 'menu-terrine'],
                      ['menu-chicken-roast', 'menu-canape-square', 'food-salad', 'menu-canape-tartlets', 'food-opera-cake', 'menu-barramundi'],
                      None),
        burii_band('Burii: On The Fire',
                   'Burii, meaning on the fire, is a First Nations menu inspired by Country, culture and connection, respectfully shared through the stories and knowledge of Gimuy Walubara Yidinji Elder, Professor Henrietta Marrie.',
                   'burii-fire-table', ['burii-clam', 'burii-quail-top', 'burii-dessert'],
                   btns=[('Explore the Burii Menu', '@about/burii'), ('Our First Nations partnerships', '@about/reconciliation', 'link-light')],
                   id='burii'),
        faq([('Can you cater for dietary and allergen requirements?', '[Answer to confirm: dietary process, allergen information, how far ahead to advise.]'),
             ('Is there a minimum number for catering?', '[Answer to confirm.]'), ('Can we customise a menu?', '[Answer to confirm.]'), ('How far ahead do we need to order?', '[Answer to confirm.]')],
            'FAQs', id='faqs'),
        tip_band("Let's build your menu", 'Tell us about your event and the team will help you shape a menu that fits.', [('Enquire now', '@contact/sales-enquiry')]),
        enquiry(),
    ])

def av():
    return page('plan/audio-visual', 'Audio visual, technology and IT', 'plan/audio-visual.html', 'plan', 'CCC_av_concept_v3', group='Plan', nav='Audio visual', body=[
        hero('AV built into<br><em>every room.</em>', 'An in-house AV and ICT team, integrated technology and support for hybrid and live-streamed events.', 'plenary-conference-screens',
             'Audio visual, technology &amp; IT', [('Talk to our AV team', '@contact'), ('Download fact sheet', '#')]),
        intro_split('Exceptional events. Seamless technology.', ['Bring your vision to life with cutting-edge technology and the expertise of our dedicated in-house audiovisual production team. From immersive plenary sessions and dynamic presentations to spectacular gala dinners, we deliver seamless technical experiences that engage audiences and elevate your event.',
                    'Advanced audiovisual systems, high-speed Wi-Fi and sophisticated network infrastructure ensure your event stays connected, whether your delegates are in the room or joining from across the globe.'], 'h2 plain',
                    media=video_frame('Cairns Convention Centre AV', 'av-control-desk', youtube='bPsvuxNKlWM')),
        section_head('Our technology', 'The Cairns Convention Centre features exceptional AV integration across all its rooms and spaces, offering remarkable flexibility to meet even the most demanding requirements.', id='our-technology'),
        split('All rooms', None, 'meeting-presenter', bullets=['PTZ cameras fitted across all the meeting spaces, with pan, tilt and zoom control.',
              'High-resolution laser projectors in every room, including smaller meeting rooms, for a bright, crisp image that shows the finest detail.'], tone='flat', h='h3'),
        split('Screens', None, 'plenary-conference-screens', bullets=['A large-format 15 metre screen with a three-projector blend, so multiple content can be shown at once on a huge surface.',
              'Large-format LED walls can be configured to meet your needs.'], tone='flat', reverse=True, h='h3'),
        split('Digital lecterns', None, 'conference-speaker', bullets=['An integrated digital lectern with a built-in preview monitor, microphone and seamless laptop connection to the in-room projector.',
              'Presenter-friendly controls, including a remote slide advancer for smooth, confident presentations.'], tone='flat', h='h3'),
        split('Meyer audio system', None, 'auditorium-stage', bullets=['Meyer Sound in the Auditorium and Trinity Room, with high-end, detailed room coverage.',
              'Multiple digital audio networks, including Dante for consoles and AVB for the Meyer Sound GALAXY processors.',
              '&ldquo;Immersive Ready&rdquo;, with Spacemap Go immersive mixing included with each GALAXY system.'], tone='flat', reverse=True, h='h3'),
        split('RGB lighting', None, 'gala-banquet-lights', bullets=['Throughout the Auditorium, Arena, Plenary and Trinity levels, including the Terrace.',
              'Spaces can be washed in your exact brand colours.'], tone='flat', h='h3'),
        split('Hybrid meetings', None, 'av-control-desk', bullets=['Seamless hybrid meetings that combine in-room and virtual audiences, with live speaker integration and webcasting to delegates worldwide.',
              'Reliable, broadcast-quality infrastructure, with 4K cameras, triple-redundancy internet and experienced onsite AV and ICT teams.'], tone='flat', reverse=True, h='h3'),
        btn_row([('Explore our rooms &amp; spaces', '@plan/rooms-and-spaces', 'primary'), ('Plan your event', '@plan', 'outline')], ('primary', 'outline')),
        cards([dict(variant='plain', title='Rigging', text='Exhibition, conference and concert rigging is a specialist field, and doing it well takes experts you can trust to keep everyone safe. We provide all primary (top point) rigging, including banner hanging, and most secondary rigging services.'),
               dict(variant='plain', title='Speaker preparation', text='A stress-free space for presenters. Speakers can rehearse in private, with our professionals on hand to make last-minute changes, calm nerves and offer support and expertise.')], 2, 'Our services'),
        gallery(['gala-dinner', 'plenary-cabaret', 'arena-concert-crowd', 'auditorium-audience', 'concert-stage'], 'Audio visual gallery'),
        cards([dict(variant='soft', label='Download', title='AV fact sheet [PDF]', text='Room-by-room equipment and technical details.', link=('Download', '#', 'down')),
               dict(variant='soft', label='For organisers', title='Event planner resources', text='Spec sheets, floorplans, capacity charts and bid support.', link=('Planner resources', '@plan/planner-resources'))], 2, 'Downloads'),
        faq([('Is AV included in room hire?', "[Answer to confirm: what's standard and what's an add-on.]"), ('Can we bring our own AV supplier?', '[Answer to confirm.]'),
             ('Can you run a hybrid or live-streamed event?', '[Answer to confirm.]'), ('How early should we brief the AV team?', '[Answer to confirm.]')], 'FAQs'),
        tip_band('Contact our team', "Tell us about your event and we'll recommend the right set-up. (07) 4042 4200", [('Contact the team', '@contact')]),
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
