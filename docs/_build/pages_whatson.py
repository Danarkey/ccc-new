from ccc import *

EVENTS = [
    dict(img='ph:Image to confirm', badge=('5', 'Dec'), tags=['NBL'], title='Cairns Taipans v SE Melbourne Phoenix', date='5 Dec 2026', cats='nbl'),
    dict(img='ph:Image to confirm', badge=('9', 'Dec'), tags=['NBL'], title='Ignite Cup: Cairns Taipans v Adelaide 36ers', date='9 Dec 2026', cats='nbl'),
    dict(img='poster-toddler-rave', badge=('13', 'Mar'), tags=['Kids &amp; family', 'New'], title='Lenny Pearce: Toddler Rave', date='13 Mar 2027', cats='family live', detail='@whats-on/event-show'),
    dict(img='plenary-conference-screens', badge=('19&ndash;21', 'Mar'), tags=['Conference'], title='2027 ASA Cairns Sonography Summit', date='19&ndash;21 Mar 2027', cta='More details', cats='conferences', detail='@whats-on/event-conference'),
    dict(img='ph:Image to confirm', badge=('25&ndash;27', 'May'), tags=['Live event'], title='Cairns Crocodiles 2027', date='25&ndash;27 May 2027', cats='live'),
    dict(img='ph:Image to confirm', badge=('22&ndash;24', 'Jun'), tags=['Conference'], title='Communicable Diseases &amp; Immunisation Conference 2027', date='22&ndash;24 Jun 2027', cta='More details', cats='conferences', detail='@whats-on/event-conference'),
    dict(img='poster-ten-tenors', badge=('26', 'Jun'), tags=['Live event', 'New'], featured=True, title='The TEN Tenors: Great Southern Land', date='26 Jun 2027', cats='live', detail='@whats-on/event-show'),
    dict(img='ph:Image to confirm', badge=('27&ndash;30', 'Oct'), tags=['Conference'], title='Rural Medicine Australia 2027', date='27&ndash;30 Oct 2027', cta='More details', cats='conferences', detail='@whats-on/event-conference'),
]

def whats_on():
    nl = ('<div class="c-choice-grid" style="grid-template-columns:auto auto;justify-content:start;margin:14px 0 4px">'
          '<label class="c-choice" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.3)"><input type="checkbox" checked> What\'s On updates</label>'
          '<label class="c-choice" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.3)"><input type="checkbox" checked> Business event updates</label></div>'
          '<form class="c-newsletter__form" data-demo style="margin-top:10px"><label class="u-sr" for="wo2-email">Email address</label><input id="wo2-email" type="email" placeholder="Email address">'
          '<button class="c-btn c-btn--primary" type="submit">Sign me up</button></form>')
    return page('whats-on', "What's On", 'whats-on/index.html', 'whats-on', 'CCC_whats_on_concept_v2', group="What's On", nav="What's On listing", elementor='Archive template (Events CPT) + Loop Grid', body=[
        hero("What's on at<br><em>the Convention Centre.</em>", 'Live shows, family events, NBL, and national and international conferences and exhibitions.', 'arena-concert-crowd', "What's on", [('Get event updates', '#never-miss')]),
        events(EVENTS, [('All', 'all'), ('Live events', 'live'), ('Kids &amp; family', 'family'), ('NBL', 'nbl'), ('Conventions &amp; conferences', 'conferences')],
               cal_html=calendar('March 2027', 0, 31, events=(13, 19, 20, 21), status='4 events in March', prev_days=(28,))),
        alert('Buy tickets only from authorised sellers', "Ticket buttons link to the official seller for each event. To avoid fraud, don't buy from unofficial sites."),
        cta_band('Never miss an event', 'Get new shows, on-sale dates and conference news in your inbox.', 'plenary-conference-screens', 'Newsletter', extra_html=nl, id='never-miss'),
        note('Concept only: events and dates are from the current site (Nov 2026); items in brackets and photos are to be confirmed.'),
    ])

def event_show():
    return page('whats-on/event-show', 'The TEN Tenors', 'whats-on/event-show.html', 'whats-on', 'CCC_event_detail_show_concept_v1', group='Event templates', nav='Event detail: show',
                template='Events (CPT single, ticketed)', elementor='Theme Builder > Single (Events CPT)', body=[
        hero('The TEN Tenors', 'Great Southern Land [show description to confirm]', 'poster-ten-tenors', 'Live event', [('Buy tickets', '#tickets'), ('Add to calendar', '#')]),
        stats([('26 Jun 2027', 'date'), ('[Time]', 'doors and show start'), ('Arena', 'Cairns Convention Centre'), ('[From $]', 'ticket prices'), ('[All ages]', 'age guidance')], 'panel'),
        prose(['[Show description to confirm. A short paragraph about the performance, the artists and what audiences can expect.]', '[A second paragraph with highlights, program or supporting acts.]'],
              'About the show', aside=[('Date', 'Saturday 26 June 2027'), ('Venue', 'Arena, Cairns Convention Centre'), ('Tickets', 'Ticketek [confirm seller]'), ('Accessibility', 'Accessible seating available'), ('Parking', 'Undercover car park beneath the Centre')], aside_title='Event details'),
        cta_band('Get your tickets', 'Tickets are sold through our official seller. To avoid fraud, buy only from authorised sellers.', 'ph:Photo', 'Tickets', [('Buy tickets', '#'), ('Ticketing help', '#', 'link-light')], id='tickets'),
        cards([dict(variant='plain', label='Getting here', title='Parking and transport', text='Undercover parking is beneath the Centre, with drop-off on Hartley Street for Arena events.', link=('Car park information', '@visit/car-park')),
               dict(variant='plain', label='Access', title='Accessibility', text='Accessible seating, lifts and Changing Places. Sunflower trained staff on site.', link=('Accessibility information', '@visit/accessibility')),
               dict(variant='plain', label='Eat &amp; stay', title='Make a night of it', text='Hotels and restaurants are within a 10 minute walk.', link=('Stay and explore', '@visit'))],
              3, 'Plan your night', 'Everything you need to know before you arrive.'),
        cards([dict(img='ph:', badge='Live event', title='Cairns Crocodiles 2027', meta='25 to 27 May 2027', link=('View event', '#')),
               dict(img='poster-toddler-rave', badge='Kids &amp; family', title='Lenny Pearce: Toddler Rave', meta='13 March 2027', link=('View event', '#')),
               dict(img='poster-big-little-show', badge='Live event', title='The Wiggles: The Big Little Show', meta='[Date to confirm]', link=('View event', '#'))], 3, 'You might also like'),
        newsletter(text='Event news and updates in your inbox.'),
        note('Concept only: ticketed event page template; show details, prices and times are placeholders to confirm.'),
    ])

def event_conference():
    return page('whats-on/event-conference', 'Communicable Diseases &amp; Immunisation Conference 2027', 'whats-on/event-conference.html', 'whats-on', 'CCC_event_detail_conference_concept_v2', group='Event templates',
                nav='Event detail: conference', template='Events (CPT single, conference)', elementor='Theme Builder > Single (Events CPT, conference condition)', body=[
        hero('Communicable Diseases &amp; Immunisation Conference 2027', '22 to 24 June 2027, Cairns Convention Centre', 'plenary-conference-screens', 'Conference', [('Register on the conference website', '#'), ('Plan your trip', '#plan-your-trip')]),
        stats([('22 to 24 Jun 2027', 'dates'), ('Cairns', 'Convention Centre'), ('PHAA', 'organiser'), ('[Number]', 'expected delegates')], 'panel'),
        prose(['[Conference description supplied by the organiser. A short paragraph about the theme, audience and program.]', '[Who should attend, and what delegates will gain.]'],
              'About the conference', aside=[('Dates', '22 to 24 June 2027'), ('Venue', 'Cairns Convention Centre'), ('Organiser', 'Public Health Association of Australia'), ('Registration', 'On the conference website'), ('Enquiries', '[Organiser contact]')]),
        tip_band('Register on the conference website', 'Registration, program and abstracts are managed by the organiser.', [('Go to registration', '#')]),
        cards([dict(img='cairns-marina-aerial', badge='Stay', title='Accommodation', text='More than 8,000 rooms, many within a 10 minute walk of the Centre.', link=('Find accommodation', 'https://businesseventscairns.org.au/planning-resources/accommodation/')),
               dict(img='rainforest-river-aerial', badge='Explore', title='Things to do', text='Extend your stay with the Reef and rainforest on your doorstep.', link=('See things to do', 'https://businesseventscairns.org.au/planning-resources/attractions-experiences/')),
               dict(img='car-park-driver', badge='Arrive', title='Getting here', text='Parking, drop-off zones and accessibility information.', link=('Visit information', '@visit'))],
              3, 'Plan your trip to Cairns', 'Help for delegates travelling to the conference.', id='plan-your-trip'),
        note('Concept only: conference event page template; details are placeholders to confirm with the organiser.'),
    ])

def pages():
    return [whats_on(), event_show(), event_conference()]
