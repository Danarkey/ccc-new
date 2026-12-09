from ccc import *
import pages_plan

def not_found_page():
    pop = [dict(variant='plain', label='Plan', title='Rooms and spaces', text='Capacities, floor plans and tours.', link=('Explore', '@plan/rooms-and-spaces')),
           dict(variant='plain', label="What's on", title="What's on", text='Upcoming shows and conferences.', link=('View events', '@whats-on')),
           dict(variant='plain', label='Visit', title='Plan your visit', text='Parking, access and Cairns.', link=('Visit', '@visit')),
           dict(variant='plain', label='Contact', title='Contact us', text='Talk to our team.', link=('Contact', '@contact'))]
    search = section('not-found', '<form class="c-search c-search--lg" role="search" data-demo>' + icon('search') + '<label class="u-sr" for="nf-q">Search the site</label><input id="nf-q" type="search" placeholder="Search for events, rooms, menus..."><button class="c-btn c-btn--dark c-btn--sm" type="submit">Search</button></form>')
    return page('404', 'Page not found', '404.html', 'utility', 'CCC_404_concept_v1', nav='404', group='Utility', elementor='Theme Builder > 404', crumbs=[('Home', 'home'), ('Page not found', '404')], body=[
        hero("We can't find<br><em>that page.</em>", 'It may have moved. Try searching, or head to one of these popular pages.', 'esplanade-sculptures-sunset', '404'),
        search,
        cards(pop, 4, 'Popular pages'),
        note('Concept only: 404 template. Search results, privacy policy and terms pages would use the standard page layout.'),
    ])

def sg(key, n, example, extra_note=''):
    name, el, notes = COMPONENTS[key]
    example = example.replace('<h1', '<h2').replace('</h1>', '</h2>')
    return (f'<div class="sg-head" id="sg-{key}" data-sg="{key}"><div class="l-container"><span class="sg-num">{n:02d}</span><div><h2>{name}</h2>'
            f'<p><code>.c-{key}</code> &middot; <strong>Elementor:</strong> {el}</p><p class="sg-notes">{notes} {extra_note}</p></div></div></div>' + example)

def swatches():
    cols = [('primary', '#003B5C', 'Navy'), ('text', '#003B5C', 'Body'), ('secondary', '#0077C8', 'Accent teal-blue'), ('accent', '#FC4C02', 'Orange'),
            ('muted', '#5F7396', 'Muted grey'), ('footer', '#003B5C', 'Footer navy'), ('deep-teal', '#00807E', 'Deep teal'), ('ack', '#0077C8', 'Acknowledgement band'),
            ('teal-tint', '#C7F3F4', 'Teal tint'), ('card-tint', '#E7F3F9', 'Card tint'), ('pill-tint', '#D9F2F9', 'Pill tint'), ('border', '#D6E5F0', 'Border'), ('divider', '#E4ECF3', 'Divider'), ('white', '#FFFFFF', 'White')]
    sw = ''.join(f'<div class="sg-swatch"><span style="background:var(--e-global-color-{k})"></span><strong>{label}</strong><code>--e-global-color-{k}</code><small>{hx}</small></div>' for k, hx, label in cols)
    types = [('Display', 'var(--ccc-fs-display)', 700, 'Where exceptional comes naturally.'), ('H1', 'var(--ccc-fs-h1)', 700, 'Exceptional events begin in Cairns.'), ('H2', 'var(--ccc-fs-h2)', 700, 'What are you planning?'),
             ('H3', 'var(--ccc-fs-h3)', 700, 'Conferences and Conventions'), ('Lead', 'var(--ccc-fs-lead)', 430, 'Smooth, flexible event planning with a team behind you.'), ('Body', 'var(--ccc-fs-body)', 430, 'Purpose-built for conferences and conventions in Tropical North Queensland.'),
             ('Small', 'var(--ccc-fs-small)', 430, 'Illustrative layout: placeholders to be confirmed.'), ('Button', 'var(--ccc-fs-button)', 650, 'Start your enquiry')]
    ty = ''.join(f'<div class="sg-type"><small>{n}<br><code>{s.replace("var(", "").replace(")", "")}</code> &middot; {w}</small><span style="font-size:{s};font-weight:{w};color:var(--e-global-color-primary);line-height:1.15">{x}</span></div>' for n, s, w, x in types)
    return (f'<section class="c-section-head" data-component="section-head" id="tokens"><div class="l-container"><h2 style="margin-bottom:6px">Design tokens</h2>'
            f'<p>All values live in <code>assets/css/tokens.css</code>, named the way Elementor names its globals. Paste them into Site Settings &gt; Global Colors and Global Fonts.</p>'
            f'<h3 style="margin:24px 0 12px">Global Colors</h3><div class="sg-swatches">{sw}</div><h3 style="margin:28px 0 12px">Global Fonts: Source Sans 3 (Source Sans Pro)</h3><div class="sg-types">{ty}</div>'
            f'<h3 style="margin:28px 0 12px">Buttons</h3><div class="c-btn-row">{btn("Primary", "#")}{btn("Dark", "#", "dark")}{btn("Deep teal", "#", "teal")}{btn("Outline", "#", "outline", False)}'
            f'<span style="background:var(--e-global-color-primary);padding:10px;border-radius:999px;display:inline-flex;gap:10px">{btn("Light", "#", "light")}{btn("Outline light", "#", "outline-light", False)}</span>{link("Text link", "#")}</div>'
            f'<h3 style="margin:28px 0 12px">Labels and pills</h3><div class="c-btn-row">{pill_label("Pill label")}{pill_label("Accent", "accent")}<span class="c-pill">Pill</span><span class="c-pill is-active">Active pill</span><span class="c-chip">Chip</span></div>'
            f'<h3 style="margin:28px 0 12px">Shape</h3><div class="sg-shapes"><div style="border-radius:var(--ccc-radius-card)">Card 20</div><div style="border-radius:var(--ccc-radius-hero)">Hero 24</div><div style="border-radius:var(--ccc-radius-band)">Band 26</div><div style="border-radius:999px">Pill</div></div>'
            f'</div></section>')

def style_guide():
    R = pages_plan.ROOMS
    sample_cards = [dict(img='conference-speaker', title='Conferences and Conventions', text='Purpose-built for conferences and conventions in Tropical North Queensland.', link=('More info', '#')),
                    dict(img='exhibition-hall', badge='Badge', title='Photo card with badge', text='Image on top, badge pill on the image, title, short description, link with an arrow.', link=('More info', '#')),
                    dict(help=True, title='Ready to start planning your event?', text='Tell us about your event and our team will help you shape it.', link=('Get in touch', '#'))]
    variants = [dict(variant='soft', label='Soft', title='Soft card', text='Tinted card with no photo.', link=('Planner resources', '#')),
                dict(variant='plain', label='Plain', title='Plain card', text='White card with no photo.', link=('Learn more', '#')),
                dict(variant='resource', img='centre-3d-model', badge='PDF', title='Resource tile', text='PDF or ONLINE badge with a download link.', link=('Download', '#', 'down')),
                dict(variant='overlay', img='reef-turtle', badge='The Reef', title='Overlay card'),
                dict(variant='side span2', img='car-park-driver', label='Visit', title='Side card', text='Text left, image right.', link=('Getting here', '#'))]
    n = [0]
    def nx(): n[0] += 1; return n[0]
    body = [
        page_title('Component library', 'Every building block used across the site. Each one becomes one Elementor container, saved template or global widget. Sign these off before the pages are rebuilt in WordPress.', 'Style guide',
                   [('Open the canvas', '@canvas'), ('Homepage', '@home')]),
        swatches(),
        sg('header', nx(), '', 'Shown at the top of this page.'),
        sg('breadcrumb', nx(), breadcrumb([('Home', 'home'), ('Plan', 'plan'), ('Why Cairns', 'plan/why-cairns')])),
        sg('hero-home', nx(), hero_home('Cairns Convention Centre', 'Where exceptional comes naturally.', 'centre-exterior-dusk', [('Explore the venue', '#'), ('Plan your event', '#', 'outline-light', True)])),
        sg('hero', nx(), hero('Exceptional events<br>begin in Cairns.', 'Smooth, flexible event planning with a team behind you.', 'plenary-conference-screens', 'Plan', [('Start your enquiry', '#'), ('Explore spaces', '#')], full=False)
           + hero('Bring your event somewhere delegates say yes to.', 'Variant with the stats bar.', 'cairns-esplanade-aerial', 'Why Cairns', [('Get a quote', '#', 'light')], full=False, stats_=[('2,500', 'delegates'), ('30', 'years'), ('2', 'World Heritage sites'), ('2&times;', "World's Best")])),
        sg('page-title', nx(), page_title('Step inside the Centre', 'For pages that open with a tool or a listing.', 'Virtual tour', h1=False)),
        sg('jump-pills', nx(), jump_pills(['Event types', 'The venue', 'Tailor your event', 'Resources'])),
        sg('section-head', nx(), section_head('Section heading', 'H2 with a one-line intro and an optional link.', ('View all', '#'))),
        sg('intro-split', nx(), intro_split('Passion is in our nature', 'A world-class convention centre in a tropical setting like no other.')),
        sg('prose', nx(), prose(['Long-form copy sits in a Text Editor widget.', 'An optional "At a glance" card sits beside it.'], 'Rich text', aside=[('Opened', '1996'), ('Capacity', 'Up to 2,500 delegates')])),
        sg('cards', nx(), cards(sample_cards, 3, 'Photo cards', 'Default card and the help card.') + cards(variants, 3, 'Card variants', 'Soft, plain, resource, overlay and side.')
           + cards([dict(img='esplanade-sculptures-sunset', title='Feature card', text='No card chrome. Used on the homepage.', link=('A remarkable destination', '#'))] * 3, 3, variant='feature')),
        sg('docs', nx(), docs([dict(title='Exhibitor guide', meta='Everything in one place [PDF]'), dict(title='Floor plans', meta='Arena, Auditorium and Mezzanine [PDF]')], cols=2)),
        sg('split', nx(), split('Split feature card', 'Image one side, copy the other.', 'food-plated-mains', 'Label', bullets=['Bullet one', 'Bullet two'], btns=[('Text link', '#', 'link')])
           + split('Tint variant with numbered list', 'Text left, image right.', 'food-salad', numbered=[('Seasonal and local', 'Sourced from Tablelands farmers.'), ('Responsibly caught seafood', 'Line-caught.')], reverse=True, tone='tint')),
        sg('cta-band', nx(), cta_band('Give back during your event', 'Add community impact to your event with reef, turtle and rainforest programs.', 'ph:Artwork', 'Make an impact', [('Community engagement', '#'), ('Contact the team', '#', 'link-light')])),
        sg('band', nx(), band('Visit the Centre', 'Book a site visit and walk your spaces with our team.', [('Book a site visit', '#')])),
        sg('photo-band', nx(), photo_band('Where the Rainforest meets the Reef.', 'Two UNESCO World Heritage sites sit either side of the city.', 'daintree-coast-aerial', 'The destination', ('Explore the destination', '#'))),
        sg('tip-band', nx(), tip_band('Planning a group dinner?', 'Our sales and events team can suggest restaurants and help with group bookings.', [('Talk to our team', '#')])),
        sg('newsletter', nx(), newsletter()),
        sg('alert', nx(), alert('Buy tickets only from authorised sellers', "To avoid fraud, don't buy from unofficial sites.")),
        sg('steps', nx(), steps([('Delegates want to be here', 'Two World Heritage sites on the doorstep.', '[Data to add]'), ('Built for scale', 'A $176 million expansion.')], 'Numbered rows')
           + step_cards([('Before', 'Booking and approvals.'), ('Bump-in', 'Loading dock access.'), ('Show days', 'Power and Wi-Fi.'), ('Bump-out', 'Pack down.')], 'Numbered cards')),
        sg('stats', nx(), stats([('2,500', 'delegate capacity'), ('35', 'event spaces'), ('10 min', 'from the airport')]) + stats([('8,000+', 'hotel rooms'), ('5 min', 'to the Reef Fleet Terminal'), ('1 city', 'walkable and compact'), ('2', 'World Heritage areas')], 'panel')),
        sg('video', nx(), video('Cairns Convention Centre walkthrough', 'foyer-crocodile-art', chapters=[('Arrival', '0:00'), ('Plenary Rooms', '0:35')])),
        sg('tour-banner', nx(), tour_banner('Step inside the Trinity Rooms', 'Look around, check the layout and share the view.', compact=True)),
        sg('vr-viewer', nx(), vr_viewer('trinity-lounge', 'Trinity Room', [('Banquet', '[000]'), ('Area', '[000] sqm')])),
        sg('events', nx(), events([dict(img='poster-ten-tenors', badge=('26', 'Jun'), tags=['Live event', 'New'], featured=True, title='The TEN Tenors: Great Southern Land', date='26 Jun 2027', cats='live'),
                                   dict(img='poster-toddler-rave', badge=('13', 'Mar'), tags=['Kids &amp; family'], title='Lenny Pearce: Toddler Rave', date='13 Mar 2027', cats='family'),
                                   dict(img='plenary-conference-screens', badge=('19', 'Mar'), tags=['Conference'], title='2027 ASA Cairns Sonography Summit', date='19&ndash;21 Mar 2027', cta='More details', cats='conferences'),
                                   dict(img='ph:Image to confirm', badge=('5', 'Dec'), tags=['NBL'], title='Cairns Taipans v SE Melbourne Phoenix', date='5 Dec 2026', cats='nbl')],
                                  [('All', 'all'), ('Live events', 'live'), ('Kids &amp; family', 'family'), ('Conferences', 'conferences')], cal_html=calendar(), id='ex-events')),
        sg('whats-on-home', nx(), whats_on_home([dict(img='poster-ten-tenors', date='[FRI 5 FEB]', title='[Event name]'), dict(img='poster-toddler-rave', date='[SAT 13 FEB]', title='[Event name]')])),
        sg('bento', nx(), bento([dict(img='delegates-buffet', badge='Case study', meta='[Date]', title='ALGA Roads Congress 2026', link=('Read the case study', '#')),
                                 dict(img='community-snorkel', badge='Community', meta='[Date]', title='Community engagement', link=('Learn more', '#'))],
                                dict(badge='Reconciliation', img='ph:Artwork', title='Innovate Reconciliation Action Plan', text='[One or two sentences.]', link=('Read our RAP', '#')))),
        sg('enquiry', nx(), enquiry(uid='sg-enq')),
        sg('form', nx(), form(row(field('First name', req=True, fid='sg-f1'), field('Last name', req=True, fid='sg-f2')) + field('Your enquiry', 'textarea', fid='sg-f3'), contact_box('Prefer to talk?', ['+61 7 4042 4200'], navy=True))),
        sg('checker', nx(), checker('Check what you may be eligible for', 'Indicative only.', [('Event type', ['Conference']), ('Delegates', ['1,200']), ('Year', ['2028'])])),
        sg('faq', nx(), faq([('How many delegates can the Centre host?', 'Up to 2,500 delegates. [Confirm by layout.]'), ('How far is the airport?', 'About 10 minutes.')])),
        sg('quote', nx(), quote('[Client quote about choosing Cairns.]', '[Name, role, organisation]', ('Read the case study', '#'))),
        sg('table', nx(), table(['', 'Laser projection', 'PTZ cameras', 'Meyer audio'], [['Auditorium', 'y', 'o', 'y'], ['Meeting rooms', 'y', 'y', '-']], legend=True)),
        sg('gallery', nx(), gallery(['trinity-room', 'trinity-lounge', 'trinity-terrace', 'room-pre-function'], more=('View all 10 photos', '#'))),
        sg('tiles', nx(), tiles([('Plenary Rooms', 'plenary-1-theatre', '#'), ('Trinity Room', 'room-trinity-empty', '#'), ('Arena', 'ph:', '#'), ('City Terrace', 'foyer-event-setup', '#')], active='Trinity Room', cols=4)),
        sg('logos', nx(), logos(['[Client logo]'] * 5)),
        sg('list-feature', nx(), list_feature([('Health &amp; medical research', '#'), ('Local government', '#'), ('Aviation &amp; aerospace', '#')],
                                              feature_card('[How an industry event thrived in Cairns]', None, 'Case study', [('[000]', 'delegates'), ('[00]%', 'from interstate')], ('Read the story', '#')))),
        sg('map', nx(), map_('cairns-marina-aerial', [(30, 20, 'Botanical Gardens'), (40, 52, '[4] min walk', True), (22, 78, 'Cairns Convention Centre')],
                             popup=dict(x=60, y=24, label='Explore', title='Esplanade Lagoon', sub='[4] min walk'), filters=['All', 'Stay', 'Dine &amp; drink'], legend=[('Airport', 'About 10 minutes'), ('Hotels', '[000] rooms')])),
        sg('flight-map', nx(), flight_map([('8', 'international cities'), ('7 km', 'to Cairns Airport')], popup=('Singapore', 'Direct &middot; [0h 00m]', '[Flight times to confirm]'))),
        sg('climate-chart', nx(), climate_chart(title=None)),
        sg('season-chart', nx(), season_chart([('Fruit &amp; veg', '#3C9A5F', [(0, 11, False), (8, 11, True)]), ('Seafood', '#1B6FB3', [(0, 11, False), (3, 8, True)])], title=None, note_='Lighter bar = available, darker bar = peak.')),
        sg('capacity', nx(), capacity(pages_plan.TRINITY['rooms'], pages_plan.TRINITY['area'], id='ex-capacities')),
        sg('room-browser', nx(), room_browser([r for r in R if r['name'] in ('Plenary', 'Trinity Room', 'Arena')], 'Trinity Room', id='ex-browse')),
        sg('finder', nx(), finder(pages_plan.FINDER_ROOMS[:4], id='ex-finder', tinted=False)),
        sg('panels', nx(), panels([dict(img='conference-speaker', label='Conferences', title='Conferences &amp; conventions', text='Plenaries for up to 2,500 delegates.', href='#'),
                                   dict(img='exhibition-hall', label='Exhibitions', title='Exhibitions', text='Flexible halls.', href='#'),
                                   dict(img='gala-table-portrait', label='Gala dinners', title='Gala dinners', text='Banquets for up to 990.', href='#')])),
        sg('prevnext', nx(), prevnext(('Plenary Rooms', '#', 'Previous space'), ('City Terrace', '#', 'Next space'))),
        sg('timeline', nx(), timeline([('1996', 'The Centre opens', 'Opens in Cairns.'), ('2021', 'Expansion complete', 'A major expansion.', True)])),
        sg('not-found', nx(), section('not-found', '<form class="c-search c-search--lg" role="search" data-demo>' + icon('search') + '<input type="search" aria-label="Search" placeholder="Search for events, rooms, menus..."><button class="c-btn c-btn--dark c-btn--sm" type="submit">Search</button></form>')),
        sg('ack', nx(), '', 'Part of the footer, shown at the bottom of this page.'),
        sg('partners', nx(), '', 'Part of the footer, shown at the bottom of this page.'),
        sg('footer', nx(), '', 'Shown at the bottom of this page.'),
    ]
    return page('components', 'Component library', 'components.html', 'utility', '', nav='Component library', group='Utility', elementor='Style guide (not a WordPress page)', crumbs=[('Home', 'home'), ('Component library', 'components')], body=body, css=['styleguide.css'])

def pages():
    return [not_found_page(), style_guide()]
