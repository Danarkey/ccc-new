from ccc import *

def pages():
    return [page('home', 'Cairns Convention Centre', 'index.html', 'home', 'CCC_homepage_mockup_v26', crumbs=None, nav='Home', elementor='Page (Home)', body=[
        hero_home(None, 'Where exceptional comes naturally.', 'centre-exterior-dusk',
                  [('Explore the venue', '@plan/rooms-and-spaces'), ('Plan your event', '@plan', 'outline-light', True)]),
        intro_split('Passion is in our nature',
                    'A world-class convention centre in a tropical setting like no other. We bring people, ideas and industries together in Cairns, where the Great Barrier Reef meets the Wet Tropics Rainforest.'),
        cards([
            dict(img='esplanade-sculptures-sunset', title='A remarkable destination', text='Two World Heritage sites, unique experiences and a warm, welcoming culture, all on your doorstep.', link=('A remarkable destination', '@plan/why-cairns')),
            dict(img='plenary-conference-screens', title='Spaces to inspire', text='Flexible, state-of-the-art spaces designed to bring people together, collaborate and create impact.', link=('Spaces to inspire', '@plan/rooms-and-spaces')),
            dict(img='show-dancers', title='Exceptional events', text='From global conferences to bespoke events, we make memorable experiences happen with ease.', link=('Exceptional events', '@plan')),
        ], cols=3, variant='feature'),
        whats_on_home([
            dict(img='poster-ten-tenors', date='[FRI 5 FEB]', title='[Event name]', cats='concerts live'),
            dict(img='poster-toddler-rave', date='[SAT 13 FEB]', title='[Event name]', cats='family live'),
            dict(img='poster-big-little-show', date='[FRI 5 MAR]', title='[Event name]', cats='family live'),
            dict(img='plenary-conference-screens', date='19&ndash;21 MAR', title='2027 ASA Cairns Sonography Summit', cats='conferences', cta='More details', href='@whats-on/event-conference'),
        ]),
        bento([
            dict(img='delegates-buffet', badge='Case study', meta='[Date]', title='ALGA Roads Congress 2026', link=('Read the case study', '@news-media/case-study')),
            dict(img='community-snorkel', badge='Community &amp; CSR', meta='[Date]', title='Community engagement', link=('Learn more', '@about/community')),
            dict(img='burii-terrace', badge='Feature', meta='[Publication] &middot; [Date]', title='[Recent feature article headline]', link=('Read the article', '@news-media/featured-blogs')),
            dict(img='news-franchise-expo', badge='News', meta='[Date]', title='Cairns Convention Centre attends National Franchise Conference', link=('Read more', '@news-media/media-releases')),
        ], dict(badge='Reconciliation', img='reef-connections', credit='<em>Reef Connections</em> by Elverina Johnson, a Gungganji Gurugulu and Gimuy Walubara Yidinji artist from Yarrabah', title='Innovate Reconciliation Action Plan 2026&ndash;28',
                text='[One or two sentences on our reconciliation commitments and First Nations partnerships.]', link=('Read our RAP', '@about/reconciliation')),
           note_='Illustrative layout: photos, headlines, dates and copy are placeholders until content is confirmed.'),
        enquiry(),
    ])]
