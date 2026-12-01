from ccc import *

def crumbs(title, id):
    return [('Home', 'home'), ('About', 'about'), (title, id)]

def about():
    return page('about', 'About the Centre', 'about/index.html', 'about', 'CCC_about_concept_v2', nav='About overview', group='About', elementor='Page (section parent)', body=[
        hero('A world-class venue between two World Heritage sites.', 'Learn about the Centre, our people, our commitments and our place in Cairns.', 'centre-exterior-dusk', 'About',
             [('About us', '@about/about-us'), ('Contact the team', '@contact')],
             stats_=[('2,500', 'delegates in our largest conferences'), ('1996', 'opened in Cairns'), ('2&times;', "AIPC World's Best Congress Centre"), ('450+', 'venues in the Legends Global network')]),
        cards([dict(img='centre-exterior-dusk', badge='Our story', title='About us', text='Who we are, who manages the Centre and what we stand for.', link=('About us', '@about/about-us')),
               dict(img='ph:Photo: sun blade facade', badge='Our expansion', title='Expansion', text='A major expansion completed in 2021, with new spaces and upgraded technology.', link=('Our expansion', '@about/expansion')),
               dict(img='rainforest-fig-tree', badge='Sustainability', title='Sustainability', text='Designed for energy efficiency and a lighter footprint.', link=('Our commitment', '@about/sustainability')),
               dict(img='ph:Photo: turtle', badge='Community', title='Community engagement', text='Partnerships supporting reef, turtle and rainforest conservation.', link=('Our community work', '@about/community')),
               dict(img='ph:Reconciliation artwork', badge='First Nations', title='First Nations and Burii', text='Our reconciliation journey and the Burii dining experience.', link=('Learn more', '@about/reconciliation')),
               dict(img='ph:Photo: awards', badge='Awards', title='Awards and accreditations', text='Recognised by industry and clients since 1996.', link=('Our awards', '@about/awards')),
               dict(img='ph:Photo: partners', badge='Partners', title='Our partners', text='The organisations we work with and are proud to support.', link=('Our partners', '@about/partners')),
               dict(img='ph:Photo: client event', badge='Clients', title='Our clients', text='Associations, governments and companies that choose Cairns.', link=('Our clients', '@about/clients')),
               dict(img='ph:Photo: team', badge='Careers', title='Careers', text='Join a team that delivers major events.', link=('Careers', '@about/careers'))],
              3, 'Explore the Centre', 'Choose a topic to get started.', variant='tall'),
        newsletter(),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def about_us():
    return page('about/about-us', 'About us', 'about/about-us.html', 'about', 'CCC_about_us_concept_v1', group='About', body=[
        hero('An international, purpose-built venue.', 'Set between the Great Barrier Reef and the Wet Tropics Rainforest, in the heart of Cairns.', 'cairns-esplanade-aerial', 'About us',
             [('Download our brochure', '#'), ('Contact the team', '@contact')]),
        stats([('2,500', 'delegate conferences'), ('7 km', 'from Cairns Airport'), ('EarthCheck', 'certified'), ('Qld Govt', 'owned, managed by Legends Global')], 'panel'),
        prose(['The Cairns Convention Centre is an international purpose-built venue, designed to host conferences of up to 2,500 delegates. It sits between two UNESCO World Heritage Sites: the Great Barrier Reef and the Wet Tropics Rainforest.',
               'The Centre is owned by the Queensland Government and managed by Legends Global. Our team of industry professionals covers event management, audio visual, food and beverage, IT and administration. [Copy to confirm.]'],
              'Our story', aside=[('Opened', '1996'), ('Capacity', 'Up to 2,500 delegates'), ('Location', 'About 7 km from the airport'), ('Owner', 'Queensland Government'), ('Manager', 'Legends Global')], aside_title='Key facts'),
        timeline([('1996', 'The Centre opens', 'Opens in Cairns.'), ('2004', "World's Best", "AIPC APEX Award for World's Best Congress Centre."), ('2014', "World's Best again", "Named World's Best Congress Centre a second time."),
                  ('2021', 'Expansion complete', 'A major expansion and refurbishment.'), ('2026', '30 years', 'Innovate RAP 2026 to 2028 launched.', True)], 'Our journey', horizontal=True),
        split('Part of a global network', 'Legends Global provides venue management, hospitality and sales services across more than 450 venues, hosting 20,000 events and 165 million guests a year.',
              'ph:Photo: team', 'Legends Global', bullets=['Over 450 venues', '20,000 events a year', '165 million guests a year'], btns=[('Visit Legends Global', '#', 'link')], tone='tint'),
        cta_band('Take the Centre with you', 'Download our brochure for an overview of our spaces and services.', 'ph:Brochure cover', 'Our brochure', [('View the brochure', '#'), ('Explore rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def clients():
    return page('about/clients', 'Our clients', 'about/clients.html', 'about', 'CCC_clients_concept_v1', group='About', nav='Clients', crumbs=crumbs('Clients', 'about/clients'), body=[
        hero('Trusted by leading organisations.', 'Associations, governments and companies choose Cairns for events that matter.', 'plenary-conference-screens', 'Clients',
             [('Start your enquiry', '@contact/sales-enquiry'), ('Read client stories', '#client-stories')],
             stats_=[('[Number]', 'events hosted each year'), ('[Number]', 'delegates welcomed'), ('[%]', 'repeat clients'), ('2,500', 'largest conference capacity')]),
        logos(['[Client logo]'] * 10, 'Who hosts with us', '[Client logos to add, subject to client approval.]'),
        quote('[Client testimonial to add: a short quote about the team, the venue or the destination.]', '[Name, role, organisation]', tint=True),
        cards([dict(img='ph:', badge='Case study', meta='6 May 2026', title='20th International Bat Research Conference', text='How the Centre supported a global research conference.', link=('Read more', '@news-media/case-study')),
               dict(img='ph:', badge='Case study', meta='3 Feb 2026', title='CAPA Airline Leader Summit at Cairns redefines regional event', text='A major aviation summit in a regional destination.', link=('Read more', '@news-media/case-study')),
               dict(img='ph:', badge='Case study', meta='[Date]', title='[Case study to add]', text='[Short summary to add.]', link=('Read more', '@news-media/case-studies'))],
              3, 'Client stories', 'See how events came to life in Cairns.', id='client-stories'),
        cta_band('Plan your next event', 'Tell us about your event and we will help you shape it.', 'gala-dinner', 'Host with us', [('Start your enquiry', '@contact/sales-enquiry'), ('Explore spaces', '@plan/rooms-and-spaces', 'link-light')]),
        note('Concept only: client logos, figures and quotes are placeholders pending client approval.'),
    ])

def expansion():
    return page('about/expansion', 'Expansion', 'about/expansion.html', 'about', 'CCC_expansion_concept_v1', group='About', body=[
        hero('A bigger, better Centre.', 'A major expansion and refurbishment, completed in 2021. [Confirm year]', 'trinity-room', 'Expansion',
             [('Take a virtual tour', '@plan/virtual-tour'), ('Explore rooms and spaces', '@plan/rooms-and-spaces')],
             stats_=[('440', 'seat plenary'), ('500', 'guest Trinity banquet room'), ('30', 'display booths in the Mezzanine'), ('10,500 sqm', 'of new and refurbished space')]),
        cards([dict(img='ph:Photo: porte cochère', title='New porte cochère and lobby', text='A covered, tropically planted porte cochère and an enlarged main entry lobby.'),
               dict(img='plenary-1-theatre', badge='Plenary', title='440-seat plenary', text='A lecture-style space for conferences and keynotes.', link=('View space', '@plan/rooms/plenary-rooms')),
               dict(img='exhibition-concourse', badge='Exhibition', title='Mezzanine exhibition space', text='Room for up to 30 display booths.'),
               dict(img='trinity-room', badge='Trinity Room', title='Trinity Room', text='A banquet room for 500 guests with a large adjoining pre-function area.', link=('View space', '@plan/rooms/trinity-rooms')),
               dict(img='ph:Photo: meeting room', title='Meeting rooms and boardroom', text='Three new meeting rooms and a new boardroom.'),
               dict(img='trinity-terrace', title='Trinity Terrace', text='An external terrace overlooking Trinity Inlet.')],
              3, "What's new", 'New spaces and upgrades throughout the Centre.'),
        split('Designed for the tropics', 'Major rooms face the Trinity Inlet through a large glass facade shaded by a sun-control screen, with blades angled by computer modelling.', 'ph:Photo: sun blade facade',
              bullets=['Chillagoe marble and Weipa timber', 'Carpet by Australian manufacturer Ontera', 'Upgraded technology in every room'], btns=[('Read about sustainability', '@about/sustainability', 'link')], tone='tint'),
        tour_banner('Explore the new spaces', 'Walk through the Centre online or contact our sales team to host an event.', 'room-pre-function', 'See it for yourself', ('Take a virtual tour', '@plan/virtual-tour')),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
        enquiry(),
    ])

def partners():
    groups = [('Ownership and management', ['Queensland Government', 'Legends Global']), ('Industry bodies', ['AIPC', 'QTIC', 'Business Events Cairns and GBR', 'Australian Tourism Awards']),
              ('Accreditations and programs', ['Hidden Disabilities Sunflower', 'Changing Places', 'EarthCheck', 'ISO 9001', 'ISO 22000']),
              ('Community and conservation', ['Citizens of the Reef', 'Cairns Turtle Rehabilitation Centre', 'Reef Restoration Foundation', 'Reforest']),
              ('Technology and services', ['Eftsure', 'Fans First', '[Partner]', '[Partner]'])]
    return page('about/partners', 'Our partners', 'about/partners.html', 'about', 'CCC_partners_concept_v1', group='About', nav='Partners', crumbs=crumbs('Our partners', 'about/partners'), body=[
        hero('The organisations we work with.', 'From industry bodies to conservation groups, our partners help us deliver more for events and Cairns.', 'community-snorkel', 'Partners', [('Partner with us', '#partner-with-us')]),
        *[logos(names, g, cols=5) for g, names in groups],
        cta_band('Work with the Centre', 'Interested in partnering with the Cairns Convention Centre? Get in touch.', False, 'Partner with us', [('Contact the team', '@contact')], id='partner-with-us'),
        note('Concept only: partner list is drawn from logos on the current site; logos, groupings and descriptions are to be confirmed.'),
    ])

def sustainability():
    return page('about/sustainability', 'Sustainability', 'about/sustainability.html', 'about', 'CCC_sustainability_concept_v1', group='About', body=[
        hero('Designed for energy efficiency and a lighter footprint.', 'Between the Reef and the Rainforest, we apply strict environmental controls in everything we do.', 'rainforest-fig-tree', 'Sustainability',
             [('Download the action plan', '#'), ('Local produce map', '@plan/local-produce-map')]),
        stats([('130 m', 'external screen facade'), ('1,200', 'sun blades'), ('~200,000L', 'rainwater tank'), ('50%+', 'native plants in landscaping'), ('190+', 'eco-certified regional businesses')], 'panel'),
        split('EarthCheck Bronze 2026', "Sustainability is built into the Centre's design, water systems, waste management, materials, food sourcing and support for local conservation.",
              'ph:Photo: EarthCheck / facade', 'Certified', bullets=['EarthCheck Bronze Benchmark 2026', 'QTIC Sustainable Tourism framework'], tone='flat'),
        cards([dict(img='ph:Photo: facade', badge='Design', title='Passive design', text='A 130 metre screen facade of 1,200 sun blades, angled by computer modelling.'),
               dict(img='ph:Photo: rainwater', badge='Water', title='Water', text='Rainwater storage, low-flow fittings and electrolysed water instead of chemicals.'),
               dict(img='ph:Photo: green facade', badge='Energy', title='Energy', text='Low-E glazing, a living green facade, efficient chillers and LED lighting.'),
               dict(img='ph:Photo: recycling', badge='Waste', title='Waste and materials', text='Onsite recycling, compost and locally sourced materials.'),
               dict(img='food-salad', badge='Food', title='Local food', text='Tablelands produce and line-caught seafood.', link=('Local produce map', '@plan/local-produce-map')),
               dict(img='rainforest-fig-tree', badge='Biodiversity', title='Biodiversity', text='At least 50 percent native plants in our landscaping.')],
              3, 'What we do', 'Practical initiatives across the building.'),
        split('Sharon the green sea turtle', 'We sponsor Sharon, rehabilitated through the Cairns Turtle Rehabilitation Centre, with her rehabilitation funded for over two years.', 'reef-turtle', 'Conservation',
              bullets=['Six of seven marine turtle species live on the Reef'], btns=[('Learn about Sharon', '#', 'link')], reverse=True, tone='tint'),
        split('Plant trees with your delegates', 'Delegates can support tree planting on the Atherton Tablelands, including the endangered Mabi rainforest.', 'ph:Photo: Mabi rainforest', 'Reforest',
              bullets=['Start at registration, continue at the event'], btns=[('Reforest program', '#', 'link')], tone='tint'),
        docs([dict(title='Sustainability Action Plan 2025 to 26', meta='Our commitments and progress [PDF]'), dict(type='MAP', title='Local produce map', meta='Where our food comes from', action='View map', href='@plan/local-produce-map')], cols=2),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def community():
    return page('about/community', 'Community engagement', 'about/community.html', 'about', 'CCC_community_concept_v1', group='About', body=[
        hero('Supporting the Reef and the region.', 'Partnerships with reef and wildlife organisations that make a difference in Cairns.', 'community-snorkel', 'Community engagement', [('Our partners', '#our-partners'), ('Add impact to your event', '#add-impact')]),
        stats([('1', "turtle's rehabilitation funded each year"), ('6 of 7', 'marine turtle species found on the Reef'), ('5', 'community and conservation partners')], 'panel'),
        cards([dict(variant='plain', label='Founding partner', title='Citizens of the Reef', text='A collaborative, data-driven movement for Great Barrier Reef conservation.', link=('Visit website', '#')),
               dict(variant='plain', label='Supporter', title='Cairns Turtle Rehabilitation Centre', text='A non-profit rehabilitating sick and injured turtles.', link=('Visit website', '#')),
               dict(variant='plain', label='Program', title='Reef Unlimited: Reef Connect', text='Adds conservation, cultural and citizen-science activities to Reef trips.', link=('Visit website', '#')),
               dict(variant='plain', label='Reef restoration', title='Reef Restoration Foundation', text='Runs a coral nursery growing coral to replant on nearby reefs.', link=('Visit website', '#')),
               dict(variant='plain', label='Reforest', title='Reforest', text='Lets delegates support ecosystem restoration, including Mabi rainforest habitat.', link=('Visit website', '#'))],
              3, 'Our partners', 'Organisations we work with for reef and rainforest.', id='our-partners'),
        cta_band('Add community impact to your event', 'Explore corporate social responsibility activities for delegates through Business Events Cairns and Great Barrier Reef.', 'reef-turtle', 'Make an impact',
                 [('Explore CSR activities', '#'), ('Contact the team', '@contact', 'link-light')], id='add-impact'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def awards():
    years = [('2026', 'Winner, Best Convention Centre Catering', "Spice's Hot 100 Hotels and Venues"), ('2025', 'Silver, Business Events Venue', 'Qantas Australian Tourism Awards'),
             ('2025', 'Gold, Business Events Venue', 'Queensland Tourism Awards'), ('2025', 'Winner, Marketing and Communications Award', 'Cairns Chamber of Commerce'),
             ('2025', 'Finalist, Venue Team of the Year', 'Australian Business Events Association'), ('2024', 'Finalist, Venue of the Year', 'Australian Business Events Association'),
             ('2024', 'Finalist, People Management Award', 'Cairns Chamber of Commerce'), ('2017', "Delegate's Choice, AIPC Innovation Award", 'AIPC'),
             ('2015', 'Hall of Fame, Business Tourism', 'Queensland Tourism Awards'), ('2014', "Ranked number 1, World's Best Congress Centres", 'AIPC APEX Awards'),
             ('2013', 'Gold, Business Tourism', 'Queensland Tourism Awards')]
    return page('about/awards', 'Awards and accreditations', 'about/awards.html', 'about', 'CCC_awards_concept_v1', group='About', nav='Awards', crumbs=crumbs('Awards and accreditations', 'about/awards'), body=[
        hero('Recognised since 1996.', 'Awards for our building design, our service and our people.', 'gala-banquet-lights', 'Awards', [('Read the stories', '@news-media/media-releases')]),
        stats([('2004 &amp; 2014', "AIPC APEX World's Best Congress Centre"), ('2025', 'Gold, Business Events Venue, Queensland Tourism Awards'), ('2025', 'Silver, Business Events Venue, Australian Tourism Awards'), ('2026', 'Best Convention Centre Catering, Spice Hot 100')], 'panel'),
        table(['Year', 'Award', 'Awarded by'], [list(y) for y in years], 'Awards by year', left=True),
        logos(['AIPC', 'HD Sunflower', 'QTIC Sustainable', 'ISO 9001', 'ISO 22000'], 'Accreditations'),
        tip_band('The stories behind the awards', 'Catch up on our latest wins in News and Media.', [('Read more', '@news-media/media-releases')]),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def reconciliation():
    return page('about/reconciliation', 'Reconciliation journey', 'about/reconciliation.html', 'about', 'CCC_reconciliation_journey_concept_v2', group='About', body=[
        hero('Our reconciliation journey.', 'Embedding reconciliation across our operations and the way we welcome guests.', 'first-nations-culture', 'Reconciliation', [('Read our Innovate RAP', '#'), ('Burii', '@about/burii')]),
        jump_pills([('Our RAP', '#our-rap'), ('Partnership', '#focus'), ('Reef Connections', '#reef-connections'), ('Burii', '#burii'), ('First Nations experiences', '#experiences')]),
        stats([('17', 'actions'), ('82', 'deliverables'), ('Innovate', 'Reconciliation Action Plan stage'), ('2026&ndash;2028', 'plan period')], 'panel'),
        prose(['<strong>Reconciliation is part of how we operate, not a standalone initiative.</strong>',
               'The Centre is guided by its Innovate Reconciliation Action Plan, and works with First Nations communities to bring culture, knowledge and storytelling into how it welcomes guests, connects people and delivers events in Tropical North Queensland.',
               'Our goals are to deepen cultural connection and to support the growth of First Nations businesses and experiences across the region.'],
              'Our Reconciliation Action Plan', id='our-rap', aside=[('Stage', 'Innovate RAP'), ('Actions', '17 actions, 82 deliverables'), ('Guided by', 'Professor Henrietta Marrie'), ('Elder', 'Gimuy Walubara Yidinji')], aside_title='The plan'),
        cards([dict(variant='plain', label='Partnerships', title='Strengthening partnerships', text='Working with First Nations communities.'),
               dict(variant='plain', label='Suppliers', title='First Nations suppliers', text='Increasing engagement with First Nations suppliers and businesses.'),
               dict(variant='plain', label='Cultural safety', title='A welcoming environment', text='Creating a culturally safe, welcoming place for everyone.'),
               dict(variant='plain', label='Tourism and arts', title='First Nations experiences', text='Promoting First Nations tourism, arts and cultural experiences.'),
               dict(variant='plain', label='Delegate experience', title='Local storytellers and artists', text='Bringing local operators, storytellers, artists and suppliers into the client and delegate experience.'),
               dict(variant='soft', label='The plan', title='Read the full plan', text='See every action and deliverable in the Innovate RAP.', link=('Read our Innovate RAP', '#'))],
              3, 'Where we are focusing', id='focus'),
        timeline([('[Year]', 'Reflect RAP', '[Milestone to confirm]'), ('23 Mar 2026', 'Innovate RAP launched', 'The 2026 to 2028 plan is announced.'),
                  ('12 Jun 2026', 'Burii launched', 'A First Nations-inspired dining experience.', True), ('[Date]', 'Next milestone', '[To confirm]')], 'Our journey', horizontal=True),
        split('Reef Connections', 'Artist Elverina Johnson, a Gungganji Gurugulu and Gimuy Walubara Yidinji artist from Yarrabah, created the artwork. It shows fish, turtles, coral, mangroves, rainforest forms and people, and the flow of life from sea to rainforest.',
              'ph:RAP artwork: Reef Connections', 'RAP artwork', bullets=['Themes of reef, ocean, land and people', 'Hunting and gathering stories passed down'], btns=[('Learn about the artwork', '#', 'link')], tone='flat', id='reef-connections'),
        split('First Nations dining experience', 'Burii means on the fire. Created with Professor Henrietta Marrie, the menu draws on native Australian ingredients and seasonal knowledge, with Supply Nation suppliers.',
              'food-oyster', 'Burii', bullets=['Rainforest, sea and savannah flavours', 'Developed on Country with certified suppliers'], btns=[('Explore Burii', '@about/burii', 'link')], reverse=True, tone='flat', id='burii'),
        cta_band('First Nations experiences', 'Explore Indigenous-owned and operated tours, art and cultural experiences across rainforest, reef and coastal Country.', 'first-nations-culture', None,
                 [('Explore experiences', '@visit/things-to-do')], id='experiences'),
        docs([dict(title='Innovate Reconciliation Action Plan', meta='Online flipbook', action='Read'), dict(title='Our brochure', meta='Online flipbook', action='Read')], cols=2),
        note('Concept only: copy follows the current page; copy and approvals to be confirmed with Professor Marrie. Timeline entries in brackets are to be confirmed.'),
    ])

def careers():
    teams = ['Accounting', 'Audio Visual &amp; IT', 'Business Development', 'Culinary Services', 'Event Services', 'Facilities Management', 'Human Resources', 'IT &amp; Systems', 'Marketing', 'Venue Presentation']
    return page('about/careers', 'Careers', 'about/careers.html', 'about', 'CCC_careers_concept_v1', group='About', body=[
        hero('Your career starts here.', 'A place with energy, teamwork and room to grow, for people at any career stage.', 'av-control-desk', 'Careers', [('See current roles', '#current-roles'), ('Hear about future roles', '#future-roles')]),
        cards([dict(variant='plain', label='Casual &amp; full time', title='Security Coordinators', text='[Short role summary to add.]', link=('View on job board', '#')),
               dict(variant='plain', label='Casual', title='Event Services Supervisor', text='[Short role summary to add.]', link=('View on job board', '#'))],
              2, 'Current roles', 'Applications are made through our job board.', id='current-roles'),
        section('section-head', head('Where you could work', 'Teams across the Centre.') + '<div class="c-pills">' + ''.join(f'<span class="c-pill">{x}</span>' for x in teams) + '</div>'),
        split('Be part of major events', '[Short copy about the team, culture and what it is like to work at the Centre. Benefits to confirm.]', 'ph:Photo: team', 'Life at the Centre',
              bullets=['Supportive, inclusive workplace', 'Work on major events in a beautiful setting'], tone='tint'),
        tip_band('Hear about future roles', 'Subscribe and choose Careers and Opportunities.', [('Sign me up', '@news-media/newsletters')], id='future-roles'),
        note('Concept only: the live page also says no positions are available, which conflicts with the listed roles; role summaries and benefits are to be confirmed.'),
    ])

def burii():
    return page('about/burii', 'First Nations and Burii', 'about/burii.html', 'about', 'CCC_burii_concept_v1', group='About', nav='First Nations and Burii', body=[
        hero('Burii: on the fire.', 'A First Nations-inspired dining experience, shared with respect through story and Country.', 'food-oyster', 'Burii', [('Download the Burii menu', '#'), ('Event enquiry', '@contact/sales-enquiry')]),
        jump_pills([('The story', '#the-story'), ('How it works', '#how-it-works'), ('Partnerships', '#partnerships'), ('Reconciliation', '#reconciliation')]),
        split('Inspired by Country and connection', "Burii means on the fire. The menu was developed with Gimuy Walubara Yidinji Elder Professor Henrietta Marrie AM and the Centre's culinary team, inspired by her memories of gathering around the fire on Country. [Copy to confirm.]",
              'ph:Photo: Burii dish', 'The story', bullets=['Developed with Professor Henrietta Marrie AM', 'Led in the kitchen by our Executive Chef'], tone='flat', id='the-story'),
        cards([dict(img='ph:Burii dish', title=x, text='[Menu to confirm.]') for x in ['Three courses', 'Four courses', 'Five courses']] + [dict(img='ph:Burii canapés', title='Canapé option', text='[Menu to confirm.]')],
              4, 'Built for conferences', 'Formats that work at scale.', id='how-it-works'),
        split('First Nations partners', 'Burii is shaped through partnerships with First Nations collaborators and trusted Australian suppliers. [Named suppliers to confirm.]', 'ph:Photo: suppliers', 'Partnerships',
              bullets=['Ingredients sourced through First Nations businesses where possible'], reverse=True, tone='flat', id='partnerships'),
        cards([dict(variant='soft', label='Reconciliation', title='Innovate RAP 2026 to 2028', text="Read about the Centre's commitment to reconciliation across its operations and the delegate experience.", link=('Our reconciliation journey', '@about/reconciliation')),
               dict(variant='soft', label='Download', title='Burii menu', text='Corporate style menu [PDF]', link=('Download', '#', 'down'))], 2, id='reconciliation'),
        tip_band('Bring Burii to your event', 'Talk to our team about menus for your delegates.', [('Event enquiry', '@contact/sales-enquiry')]),
        note('Concept only: all Burii and First Nations copy is to be confirmed with Professor Marrie and the Centre before publication.'),
    ])

def pages():
    return [about(), about_us(), clients(), expansion(), partners(), sustainability(), community(), awards(), reconciliation(), careers(), burii()]
