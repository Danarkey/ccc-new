from ccc import *

def visit():
    return page('visit', 'Plan your visit', 'visit/index.html', 'visit', 'CCC_visit_concept_v4', nav='Visit', group='Visit', elementor='Page (section parent)', body=[
        hero('Plan your visit<br><em>to the Centre.</em>', 'Everything you need before you arrive: where to stay, what to do, and how to get here and around.', 'esplanade-sunset-reflection', 'Visit',
             [('Getting here', '@visit/car-park'), ("What's on", '@whats-on')]),
        jump_pills([('Cairns', '@visit/discover-cairns'), ('Accommodation', '@visit/accommodation'), ('Things to do', '@visit/things-to-do'), ('Food &amp; Drink', '@visit/food-and-drink'), ('Accessibility', '@visit/accessibility'), ('Car park', '@visit/car-park')]),
        cards([dict(img='cairns-esplanade-aerial', badge='Destination', title='Discover Cairns', text='A walkable city set between two World Heritage areas, with the Lagoon, markets and gardens close by.', link=('Discover Cairns', '@visit/discover-cairns')),
               dict(img='cairns-marina-aerial', badge='Stay', title='Accommodation', text='More than 8,000 hotel rooms from luxury to budget, many within a 10-minute walk of the Centre.', link=('Find accommodation', '@visit/accommodation')),
               dict(img='rainforest-river-aerial', badge='Explore', title='Things to do', text='Over 150 tour operators with daily trips to the Reef, rainforest, islands and tablelands.', link=('See things to do', '@visit/things-to-do')),
               dict(img='ph:Photo: waterfront dining', badge='Eat &amp; drink', title='Food &amp; Drink', text='Waterfront dining, tropical fruit markets and rooftop bars, all close to the Centre.', link=('Find food and drink', '@visit/food-and-drink')),
               dict(img='ph:Photo: accessible entry', badge='Access', title='Accessibility', text='Accessible entries and parking, lifts, Changing Places, hearing and vision support, and the Sunflower program.', link=('Accessibility information', '@visit/accessibility')),
               dict(img='ph:Photo: car park', badge='Parking', title='Car park', text='Undercover parking beneath the Centre. Pay by app, with daily and monthly rates and EV charging.', link=('Car park information', '@visit/car-park'))],
              3, 'Everything for your visit', 'Choose a topic to get started.', variant='tall'),
        newsletter(text='Event news and visitor updates in your inbox.'),
        note('Concept only: content is from the current site; photos are to be confirmed.'),
    ])

def discover():
    glance = [('Getting here', 'Airport about 10 min from the city'), ('Time zone', 'AEST, no daylight saving'), ('Climate', 'Tropical, [avg temps to confirm]'), ('Population', '[000,000]'), ('Language &amp; currency', 'English &middot; AUD')]
    wonders = [dict(variant='overlay big top', img='reef-turtle', badge='Great Barrier Reef', meta='<span class="c-card__big">2,300 km</span><br>of reef, the world\'s largest coral system', title='Dive into the Reef', chips=['Snorkel', 'Dive', 'Scenic flights', 'Island trips']),
               dict(variant='overlay big top', img='rainforest-river-aerial', badge='Wet Tropics', meta='<span class="c-card__big">180M years</span><br>[to confirm] among the oldest rainforests on Earth', title='Step into the Rainforest', chips=['River cruises', 'Canopy walks', 'Skyrail', 'Cape Tribulation'])]
    todo = [dict(variant='overlay span2', img='esplanade-lagoon', title='Great Barrier Reef &amp; Ocean', text='Snorkel, dive and sail', link=('Explore', '#')),
            dict(variant='overlay', img='rainforest-river-aerial', title='Rainforest', text='Canopy walks and river cruises', link=('Explore', '#')),
            dict(variant='overlay', img='ph:Photo to come', title='Adrenaline', text='Rafting, bungy and skydiving', link=('Explore', '#')),
            dict(variant='overlay span2', img='ph:Photo to come', title='Waterfalls', text='Swim beneath the cascades', link=('Explore', '#')),
            dict(variant='overlay span2', img='ph:Photo to come', title='Luxury &amp; Wellness', text='Spas, retreats and fine dining', link=('Explore', '#')),
            dict(variant='overlay', img='ph:Photo to come', title='Wildlife', text='Cassowaries, crocodiles and more', link=('Explore', '#'))]
    form_html = ('<form class="c-newsletter__form" data-demo style="margin-top:18px"><label class="u-sr" for="dc-email">Email address</label><input id="dc-email" type="email" placeholder="Your email address">'
                 '<button class="c-btn c-btn--primary" type="submit">Subscribe</button></form><p style="font-size:12.5px;margin-top:8px;opacity:.8">No spam. Unsubscribe any time.</p>')
    return page('visit/discover-cairns', 'Discover Cairns', 'visit/discover-cairns.html', 'visit', 'CCC_about_cairns_concept_v13', group='Visit', body=[
        hero('A tropical city between<br><em>the Reef and the Rainforest.</em>', 'Your guide to where to go, when to come and what to see.', 'cairns-esplanade-aerial', 'About Cairns', tall=True),
        prose(['<span style="font-size:22px;line-height:1.45;color:var(--e-global-color-primary);font-weight:500">Cairns is the gateway to Tropical North Queensland: a relaxed, walkable city on the waterfront, with two World Heritage areas on its doorstep.</span>',
               '[Welcome paragraph: a short, warm introduction to the city, its people and its pace. Draft copy to come from Tourism and Events Queensland / Tropical North Queensland content, with approval.]',
               link("See what's on in Cairns", '@whats-on')], aside=glance),
        split_reveal(('rainforest-river-aerial', 'Wet Tropics Rainforest'), ('reef-turtle', 'Great Barrier Reef'),
                     'Where the Rainforest<br>meets the Reef.', 'Two UNESCO World Heritage sites sit either side of the city. Give delegates a reason to arrive early and stay longer.',
                     [('150+', 'operators with daily tours'), ('Daily', 'departures to the Reef, rainforest and islands'), ('2', 'World Heritage areas, side by side')],
                     ('Explore things to do', '@visit/things-to-do'), label='The destination'),
        cards(wonders, 2, 'Two World Heritage wonders.<br>One unforgettable region.', 'The Great Barrier Reef and the Wet Tropics Rainforest meet at Cairns, so you can wake up in the city and spend the day in either.',
              label='World Heritage', tinted='navy', after='<p class="c-note" data-note>Stats and activities to be confirmed with Tourism Tropical North Queensland.</p>'),
        climate_chart(intro='Average monthly temperature and rainfall at Cairns Airport. Source: Bureau of Meteorology.',
                      facts=[('26&ndash;32°C', 'Average daily maximum, in every month of the year'), ('27 mm', 'Average August rainfall, the driest month'), ('438 mm', 'Average February rainfall, the wettest month')]),
        cards(todo, 3, 'Things to do', "From the Reef to the rainforest, there's something for every kind of visitor."),
        btn_row([('Explore all things to do', '@visit/things-to-do', 'dark'), ('Browse every experience, tour and activity in Tropical North Queensland.', '#', 'link')]),
        cta_band('Country, culture and connection.', '[Acknowledgement of Traditional Owners: wording to be confirmed with the relevant Traditional Owners.] Cairns sits on a living First Nations landscape. [Copy to confirm.]',
                 'ph:First Nations photo, with permission', 'Culture &amp; Country', [('Discover First Nations experiences', '#', 'link-light')], reverse=True),
        split('Taste the tropics.', 'From waterfront dining to tropical fruit markets, Cairns is built for long lunches and late dinners. [Copy to confirm.]', 'food-share-plates', 'Food &amp; drink',
              extra=deflist([('Waterfront dining', 'Seafood and sunsets on the Esplanade'), ('Markets &amp; local produce', 'Tropical fruit, coffee and bush foods'), ('Bars &amp; rooftops', 'Cocktails with a view'), ('Breakfast &amp; coffee', 'Where the locals start the day')]),
              btns=[('Explore food &amp; drink', '@visit/food-and-drink', 'link')], tone='flat'),
        tour_banner('[Number] rooms within walking distance of the Centre', None, 'esplanade-sunset-reflection', None, ('Explore accommodation', '@visit/accommodation'), play=False,
                    title_above='Where to stay', intro_above='Stay close to the action or settle in by the sea. [Copy to confirm.]', compact=True),
        cards([dict(variant='plain', title='City centre', meta='[00] min walk to the Centre', text='Hotels, apartments and dining on your doorstep.'),
               dict(variant='plain', title='Esplanade &amp; waterfront', meta='[00] min walk to the Centre', text='Lagoon views, restaurants and evening strolls.'),
               dict(variant='plain', title='Beaches &amp; beyond', meta='[00] min drive to the Centre', text='Resorts and retreats along the northern beaches.')], 3,
              after='<p class="c-also">' + link('Explore accommodation', '@visit/accommodation') + '<span>Planning an event? Business Events Cairns can help with group bookings.</span></p>'),
        stats([('[0h 00m]', 'Brisbane'), ('[0h 00m]', 'Sydney'), ('[0h 00m]', 'Melbourne'), ('[0h 00m]', 'Singapore')], 'panel', title='Getting here', intro='The airport is about 10 minutes from the city centre.'),
        tip_band('Accessible for everyone', 'Planning your visit with access needs in mind? Find step-free routes, accessible parking, hearing support and more. [Copy to confirm.]',
                 [('Accessibility information', '@visit/accessibility')], checks=['Step-free access', 'Accessible parking', 'Hearing loop', 'Accessible toilets', 'Assistance animals', 'Quiet spaces'], icon_=icon('check')),
        cta_band("Never miss what's on in Cairns.", 'Shows, festivals and events, straight to your inbox.', 'show-dancers', "What's on", reverse=True, extra_html=form_html),
        note('Concept only: headline, copy, statistics, season dates and photos are drafts or stand-ins to be confirmed.'),
    ])

def accommodation():
    return page('visit/accommodation', 'Accommodation', 'visit/accommodation.html', 'visit', 'CCC_accommodation_concept_v1', group='Visit', body=[
        hero('Stay close<br><em>to everything.</em>', 'More than 8,000 hotel rooms in a compact, walkable city, many within 10 minutes of the Centre.', 'cairns-marina-aerial', 'Accommodation',
             [('Find delegate accommodation', '#booking-for-groups'), ('Things to do', '@visit/things-to-do')]),
        jump_pills([('A compact city', '#a-compact-city'), ('Where to stay', '#where-to-stay'), ('Booking for groups', '#booking-for-groups'), ('FAQs', '#faqs')]),
        stats([('8,000+', 'hotel rooms, luxury to budget'), ('Under 10 min', 'walk to many hotels'), ('5 min', 'to the Reef Fleet Terminal'), ('1 city', 'walkable and compact')], 'panel'),
        split('Everything within walking distance', 'Cairns is compact, so most amenities are close by. Many hotels are under a 10 minute walk from the Centre and from local attractions.', 'cairns-compact-city', 'A compact city',
              bullets=['Esplanade and Lagoon', 'Marina and Reef Fleet Terminal', 'Night Markets and Botanic Gardens'], btns=[('Explore the map', '@plan/why-cairns', 'link')], tone='flat', id='a-compact-city'),
        cards([dict(img='esplanade-sculptures-sunset', badge='Esplanade', title='On the Esplanade', text='Waterfront stays beside the Lagoon, close to restaurants and bars.', link=("See what's nearby", '#')),
               dict(img='ph:Photo: city centre', badge='City centre', title='In the city centre', text='Close to shopping, dining and the Convention Centre.', link=("See what's nearby", '#')),
               dict(img='cairns-marina-aerial', badge='Marina &amp; wharf', title='Marina and wharf', text='Stays near the marina and Reef Fleet Terminal for reef trips.', link=("See what's nearby", '#'))],
              3, 'Where to stay', 'Choose the area that suits your delegates.', id='where-to-stay'),
        cta_band('Find accommodation for your group', 'Search accommodation and group booking support through Business Events Cairns and Great Barrier Reef. The Centre does not recommend individual properties.',
                 'ph:Photo', 'For delegates and planners', [('Visit BEC and GBR', '#'), ('Contact the team', '@contact', 'link-light')], id='booking-for-groups'),
        faq([('How far are hotels from the Centre?', 'Many hotels are under a 10 minute walk from the Convention Centre, and most amenities in Cairns are within walking distance.'),
             ('Can the Centre book rooms for my delegates?', '[Answer to confirm.]'), ('Are there accessible rooms?', '[Answer to confirm.]'), ('What about airport transfers?', '[Answer to confirm.]')], 'Accommodation FAQs', id='faqs'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def things_to_do():
    return page('visit/things-to-do', 'Things to do', 'visit/things-to-do.html', 'visit', 'CCC_things_to_do_concept_v2', group='Visit', body=[
        hero('Top things to do in Cairns<br><em>for delegates.</em>', 'Combine work and leisure, from relaxing to thrilling, with the Reef and rainforest on your doorstep.', 'reef-turtle', 'Things to do',
             [('Explore experiences', '#experience-cairns'), ('Delegate activity guide', '#more-ideas')]),
        section('jump-pills', '<div class="c-pills" data-filter="todo-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('All', 'all'), ('Indigenous culture', 'culture'), ('Adventure', 'adventure'), ('Wildlife', 'wildlife'), ('Food and wine', 'food'), ('Art', 'art')]) + '</div>', label='Filter experiences'),
        stats([('150+', 'tour operators'), ('Daily', 'trips to the Reef and rainforest'), ('5 min', 'walk to the Reef Fleet Terminal'), ('2', 'World Heritage areas')], 'panel'),
        cards([dict(img='first-nations-culture', badge='Indigenous culture', title='Indigenous culture', text='Rainforest experiences with bush medicine and boomerang throwing, plus dance, ceremony, music and art.', link=('Learn more', '#'), cats='culture'),
               dict(img='ph:Photo: adventure', badge='Adventure', title='Adventure', text='Skydiving, jet boating, mountain biking and canyoning.', link=('Learn more', '#'), cats='adventure'),
               dict(img='ph:Photo: reef wildlife', badge='Wildlife', title='Wildlife', text='Dive with turtles, spot clownfish, or meet koalas and kangaroos at wildlife parks.', link=('Learn more', '#'), cats='wildlife'),
               dict(img='esplanade-lagoon', badge='Lagoon', title='Esplanade Lagoon', text='Swim, stroll and watch the sunset on the Esplanade, minutes from the Centre.', link=('Learn more', '#'), cats='adventure'),
               dict(img='ph:Photo: tea plantation', badge='Food &amp; wine', title='Food and wine trails', text='Atherton Tablelands coffee and tea plantations, dairies, tropical fruit wineries and distilleries.', link=('Learn more', '#'), cats='food'),
               dict(img='ph:Photo: gallery', badge='Art', title='Art and galleries', text='Galleries and boutiques showing painting, ceramics, glass, sculpture and photography.', link=('Learn more', '#'), cats='art')],
              3, 'Experience Cairns', 'Ideas to fill your free time.', id='experience-cairns', grid_id='todo-grid'),
        docs([dict(title='Delegate activity guide', meta='Business Events Cairns and GBR', action='Visit'), dict(type='WEB', title='Support services', meta='Tours, transport and more', action='Explore')],
             'More ideas for delegates', cols=2, id='more-ideas'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def food_drink():
    return page('visit/food-and-drink', 'Food and drink', 'visit/food-and-drink.html', 'visit', 'CCC_food_drink_concept_v1', group='Visit', nav='Food &amp; Drink', body=[
        hero('Eat and drink<br><em>in Cairns.</em>', 'From waterfront dining to tropical fruit markets, Cairns is built for long lunches and late dinners.', 'drinks-cocktails', 'Food &amp; Drink',
             [('Where to eat', '#where-to-eat-and-drink'), ('Dining at the Centre', '#dining-at-the-centre')]),
        jump_pills([('Waterfront dining', '#where-to-eat-and-drink'), ('Markets &amp; local produce', '#where-to-eat-and-drink'), ('Bars &amp; rooftops', '#where-to-eat-and-drink'), ('Breakfast &amp; coffee', '#where-to-eat-and-drink')], active=None),
        cards([dict(variant='side', img='ph:', title='Waterfront dining', text='Fresh seafood and sunset views along the Esplanade and the marina.', link=('Explore', '#')),
               dict(variant='side', img='ph:', title='Markets &amp; local produce', text='Tropical fruit, coffee and bush foods from weekend markets and farm stalls.', link=('Explore', '#')),
               dict(variant='side', img='drinks-cocktails', title='Bars &amp; rooftops', text='Cocktails with a view, from rooftop bars to laneway favourites.', link=('Explore', '#')),
               dict(variant='side', img='food-breakfast', title='Breakfast &amp; coffee', text='Where the locals start the day, from beachside cafes to the best flat white.', link=('Explore', '#'))],
              2, 'Where to eat and drink', 'A guide to the Esplanade, the marina and beyond, all within easy reach of the Centre.', id='where-to-eat-and-drink'),
        cards([dict(variant='plain', num=1, title='Barramundi and reef fish', text='Line-caught and served fresh.'), dict(variant='plain', num=2, title='Tropical fruit', text='Mango, lychee and finger lime.'),
               dict(variant='plain', num=3, title='Tablelands coffee and cacao', text='Grown and roasted in the hills.'), dict(variant='plain', num=4, title='Bush foods', text='Native ingredients with a story.')],
              4, 'Taste the region', 'Tropical North Queensland produce to look out for on menus.'),
        split('Dining at the Centre', 'Seasonal menus from Executive Chef David Hart and the culinary team, with produce sourced from Tablelands farms and Queensland fisheries.', 'food-share-plates', 'At the Centre',
              btns=[('See the menus', '@plan/menus', 'link')], id='dining-at-the-centre'),
        tip_band('Planning a group dinner?', 'Our sales and events team can suggest restaurants and help with group bookings. [Copy to confirm.]', [('Talk to our sales and events team', '@contact')]),
        newsletter(text='Event news and visitor updates in your inbox.'),
        note('Concept only: content is from the current site; photos are to be confirmed.'),
    ])

def accessibility():
    sup = [('Hearing', 'Hearing assistance', 'Hearing loops in all meeting rooms, operational during all events. [Confirm loop vs Wi-Fi audio streaming.]'),
           ('Assistance animals', 'Guide dogs and assistance animals', 'Accredited assistance animals are welcome, with an identification badge or medallion.'),
           ('Vision', 'Vision impairment', 'Braille on room door signage, directional signs, bathroom doors and all lift buttons.'),
           ('Sunflower', 'Hidden Disabilities Sunflower', 'Wear a sunflower lanyard, badge or wristband. Staff are trained to help. [How to get one: to confirm.]'),
           ('Wheelchairs', 'Wheelchair loans', 'Complimentary loans, limited stock, daily and first-come, first-served. Inside the Centre only; arranged via the event organiser.'),
           ('Prayer', 'Multi-faith room', 'A quiet prayer space with prayer mats, seating and a foot bath.'),
           ('Parenting', 'Parenting room', 'Ground Level Foyer, with change tables, high chairs, feeding lounges, a microwave and an accessible toilet.'),
           ('Auslan &amp; captions', 'Auslan and captioning', '[To confirm: how organisers can arrange interpreters and live captioning.]'),
           ('Quiet', 'Quiet and calm space', '[To confirm: a dedicated quiet space. See sensory information below.]')]
    return page('visit/accessibility', 'Accessibility', 'visit/accessibility.html', 'visit', 'CCC_accessibility_concept_v1', group='Visit', body=[
        hero('Welcoming and<br><em>accessible to all.</em>', 'Plan your visit with details on getting in, getting around and the support available at the Centre.', 'delegates-esplanade', 'Accessibility',
             [('Download the accessibility guide', '#guide'), ('Contact the team', '@contact')]),
        jump_pills([('Getting around', '#arriving'), ('Support &amp; facilities', '#support-and-facilities'), ('Sensory &amp; quiet spaces', '#sensory'), ('Events', '#for-event-organisers'), ('FAQs', '#faqs')]),
        section('split', head('Arriving at the Centre', 'Drop-off zones, entries and parking.', id='arriving') + '<div class="c-split__card" style="box-shadow:none;background:none;gap:28px;overflow:visible">'
                '<ol class="c-rowlist" style="align-self:start">' + ''.join(f'<li><div class="c-rowlist__item"><span class="c-rowlist__n">{i + 1:02d}</span><span>{a}</span><span></span><span class="c-rowlist__text">{b}</span></div></li>' for i, (a, b) in enumerate([
                    ('Wharf Street entry', 'Undercover porte cochère, with a lift to registration. Closest drop-off to the Centre.'), ('Hartley Street entry', 'Ramp to City Terrace, leading to the Arena. Closest drop-off for Arena events.'),
                    ('Car park entry', 'Two lifts to ground level. The main lift is between the Auditorium and Arena; another is next to registration.')])) + '</ol>'
                '<div class="c-split__media" style="border-radius:var(--ccc-radius-card);overflow:hidden;min-height:300px">' + img('ph:Placeholder: simple map of drop-off zones, lifts and step-free routes') + '</div></div>'),
        cards([dict(variant='plain', label='Lifts', title='Lifts and escalators', text='Lifts link the car park, Business Centre, Mezzanine, Arena foyers and Trinity Level. Escalators run from the main foyer.'),
               dict(variant='plain', label='Seating', title='Accessible seating', text='Wheelchair and companion seating in the Arena and Auditorium. All meeting rooms accommodate wheelchairs.'),
               dict(variant='plain', label='Toilets', title='Accessible toilets', text='Wheelchair and ambulant facilities throughout the Centre. [Locations to add.]'),
               dict(variant='plain', label='Changing Places', title='Changing Places', text='Accredited by Changing Places Australia, on the Mezzanine Level next to the Plenary.')], 4, 'Getting around'),
        stats([('239', 'undercover bays, access from Sheridan Street'), ('7', 'accessible bays by the two lift lobbies'), ('2,200 mm', 'height limit, with two 2,000 mm low points'), ('~5 min', 'by wheelchair from the car park to most rooms')], 'panel', title='Parking'),
        cards([dict(variant='plain', label=a, title=b, text=c) for a, b, c in sup], 3, 'Support and facilities', 'Everything on hand to make your visit comfortable.', id='support-and-facilities'),
        split('Wear it. We\'ll notice.', "Wear a sunflower lanyard, badge or wristband and our trained staff will offer patience, time and support. You don't need to explain or show proof.", 'ph:Placeholder: Sunflower program video',
              'Hidden Disabilities Sunflower', bullets=['Staff trained to recognise the Sunflower', 'Available at [location: to confirm]', 'Free to borrow during your visit [to confirm]'],
              btns=[('About the Sunflower program', '#', 'link')], tone='tint', reverse=True),
        split('Plan your visit with our accessibility guide', 'Entries, parking, lifts, toilets, Changing Places, hearing and vision support and more, in one printable guide. [Confirm current version: 2026.]',
              'ph:Guide cover', 'Accessibility guide [PDF]', btns=[('Download the guide', '#', 'dark')], tone='wide', id='guide'),
        split('A calmer way to visit', '[New section to confirm: where quieter areas are, typical noise and lighting at events, and any quiet times or sensory guides available in advance.]',
              'ph:Photo: calm space or foyer', 'Sensory &amp; quiet spaces', btns=[('Ask the team about your visit', '@contact', 'link')], reverse=True, tone='flat', id='sensory'),
        cards([dict(variant='soft', label='Download', title='Accessibility guide [PDF]', text='Full access details for you and your delegates. [Confirm current version.]', link=('Download the guide', '#', 'down')),
               dict(variant='soft', label='Planning an event', title='Planning an accessible event?', text='Our team can help with seating, access and support for your delegates.', link=('Talk to our team', '@contact'))],
              2, 'For event organisers', id='for-event-organisers'),
        docs([dict(type='WEB', title='Cairns Regional Council', meta='Disability information for the region.', action='Visit'), dict(type='WEB', title='Tourism Tropical North Queensland', meta='Accessible travel guide for visitors.', action='Visit')],
             'Accessible travel in Cairns', cols=2),
        faq([('Can I borrow a wheelchair?', 'Yes. The Centre has a complimentary loan service with limited stock, daily and first-come, first-served. Chairs are for use inside the Centre only and are arranged through the event organiser.'),
             ('Are assistance animals welcome?', 'Accredited assistance animals are welcome, with an identification badge or medallion.'), ('Is there a Changing Places facility?', 'Yes, on the Mezzanine Level next to the Plenary.'),
             ('How do I get a Sunflower lanyard?', '[Answer to confirm.]')], 'Accessibility FAQs', id='faqs'),
        tip_band('Need help planning your visit?', 'Call (07) 4042 4200 or email [accessibility contact to add]. Cnr Wharf &amp; Sheridan Street, Cairns.', [('Contact the team', '@contact')]),
        note('Concept only: access details are from the current site; items in brackets, new sections and photos are to be confirmed.'),
    ])

def car_park():
    return page('visit/car-park', 'Car park', 'visit/car-park.html', 'visit', 'CCC_car_park_concept_v1', group='Visit', body=[
        hero('Easy,<br><em>undercover parking.</em>', 'Park beneath the Centre and pay by app, with rates, hours and monthly options all in one place.', 'car-park-driver', 'Car park',
             [('Pay with EasyPark', '#easypark'), ('Monthly parking', '#monthly-parking')]),
        jump_pills([('Rates', '#rates-and-hours'), ('EasyPark', '#easypark'), ('EV charging', '#ev-charging'), ('Monthly parking', '#monthly-parking'), ('Events', '#events'), ('Nearby parking', '#nearby'), ('FAQs', '#faqs')]),
        stats([('219', 'undercover bays [confirm: other pages say 239]'), ('$5', 'first 4 hours, including GST'), ('$10', 'daily rate, including GST'), ('2', 'EV charging stations')], 'panel'),
        cards([dict(variant='plain', label='First 4 hours', title='$5', text='Pay only for the time you park, using EasyPark or the pay station. [Confirm pay station options.]'),
               dict(variant='plain', label='Daily rate', title='$10', text='The maximum for a day of parking at the Centre.'),
               dict(variant='plain', label='Overnight', title='Not permitted', text='Overnight parking attracts a $30 per night penalty.')],
              3, 'Rates and hours', 'All prices include GST.', id='rates-and-hours', variant='price',
              after='<p class="c-also" style="margin-top:18px"><strong>Monday to Friday, 6:00 am to 8:00 pm</strong><span>(excluding public holidays)</span></p><p style="font-size:14px">For events, hours follow the event schedule. Parking may close during Cairns Taipans games and certain events, and accessible parking stays open.</p>'),
        split('Pay with EasyPark', 'Pay by mobile and only for the time you park, with no loading or minimum use.', 'ph:Phone mockup / EasyPark screen',
              numbered=[('Download the app', 'From the Apple App Store or Google Play.'), ('Add your details', 'Enter your vehicle registration and mobile number, and connect a credit card.'), ('Park and pay', 'Start and stop parking in the app and pay for the time used.')],
              btns=[('EasyPark how-to guide', '#', 'link')], tone='tint', reverse=True, id='easypark'),
        cards([dict(variant='soft', label='EV charging', title='2 charging stations', text='Powered by the Chargefox network at $0.55 per kWh [confirm current rate]. Use the Chargefox app to start a session.', link=('Open Chargefox', '#')),
               dict(variant='soft', label='Height &amp; access', title='Entry from Sheridan Street', text='Maximum height is 2,200 mm at the entrance, with two 2,000 mm low points marked by height bars. [Confirm accessible bays: 9 here, 7 on the accessibility page.]', link=('Accessibility information', '@visit/accessibility'))],
              2, id='ev-charging'),
        split('$135 a month', 'Including GST, for regular day parkers. Same hours and conditions as the standard car park, with no overnight parking.', 'ph:Photo: car park entry', 'Prepaid monthly parking',
              numbered=[('Apply', 'Complete the application form and email it to parking@cairnsconvention.com.au.'), ('Get your QR code', "Once processed, we'll send a QR code for your registered vehicle."),
                        ('Activate', 'Scan it at the pay station next to the Arena Entrance in the car park and pay.')],
              btns=[('Instructions', '#', 'link'), ('Terms &amp; conditions', '#', 'link')], tone='flat', id='monthly-parking'),
        cards([dict(variant='plain', label='Event days', title='Hours match the event', text='Outside standard hours, the car park opens to suit the event, except Cairns Taipans games.'),
               dict(variant='plain', label='Taipans &amp; big events', title='Plan for closures', text='Parking may close during Cairns Taipans games and certain events. Accessible parking stays open.'),
               dict(variant='plain', label='Drop-off', title='Wharf and Hartley Streets', text='Wharf Street porte cochère is closest to the Centre. Hartley Street is closest for Arena events.')],
              3, 'Attending an event?', 'Parking for events follows the event schedule, so check your event details before you travel.', id='events'),
        docs([dict(type='P', title='Hartley Street car park', meta='Near the Sheridan Street intersection. [Confirm rate: currently $2.40 an hour, capped at $6 a day.]', action='Directions'),
              dict(type='P', title='Cairns Performing Arts Centre', meta='Corner of Sheridan and Florence Streets. [Confirm rate and distance to the Centre.]', action='Directions')],
             'Other parking nearby', "If the Centre's car park is full, Cairns Regional Council runs car parks close by. Rates change, so check before you travel.", cols=2, id='nearby'),
        faq([('Can I park overnight?', 'No. Overnight parking is not permitted and attracts a $30 per night penalty.'), ('Do I need to book?', '[Answer to confirm.]'),
             ('Is there accessible parking?', 'Yes. [Confirm number of accessible bays.]'), ('Can I use my EasyPark account here?', '[Answer to confirm.]')], 'Car park FAQs', id='faqs'),
        tip_band('Parking questions?', 'Email parking@cairnsconvention.com.au or call (07) 4042 4200.', [('Email parking', 'mailto:parking@cairnsconvention.com.au')]),
        note('Concept only: details are from the current site; items in brackets and photos are to be confirmed.'),
    ])

def pages():
    return [visit(), discover(), accommodation(), things_to_do(), food_drink(), accessibility(), car_park()]
