from ccc import *

EVENTS = [  # From the live What's On listing (cairnsconvention.com.au/whats-on), December 2026
    dict(img='event-nbl-perth', badge=('20', 'Dec'), tags=['NBL'], title='Cairns Taipans v Perth Wildcats', date='20 Dec 2026', cats='nbl', href='https://tickets.taipans.com/event/cairns-taipans-v-perth-wildcats-ohqgge'),
    dict(img='event-nbl-nz', badge=('31', 'Dec'), tags=['NBL'], title='Cairns Taipans v New Zealand Breakers', date='31 Dec 2026', cats='nbl', href='https://tickets.taipans.com/event/cairns-taipans-v-new-zealand-breakers-ryee89'),
    dict(img='event-nbl-tas', badge=('9', 'Jan'), tags=['NBL'], title='Cairns Taipans v Tasmania JackJumpers', date='9 Jan 2027', cats='nbl', href='https://tickets.taipans.com/event/cairns-taipans-v-tasmania-jackjumpers-3ea8jq'),
    dict(img='event-nbl-sydney', badge=('27', 'Jan'), tags=['NBL'], title='Ignite Cup: Cairns Taipans v Sydney Kings', date='27 Jan 2027', cats='nbl', href='https://tickets.taipans.com/event/ignite-cup-cairns-taipans-v-sydney-kings-qpz6yp'),
    dict(img='event-nbl-sem', badge=('31', 'Jan'), tags=['NBL'], title='Cairns Taipans v SE Melbourne Phoenix', date='31 Jan 2027', cats='nbl', href='https://tickets.taipans.com/event/cairns-taipans-v-se-melbourne-phoenix-7ei1zo'),
    dict(img='event-nbl-adelaide', badge=('12', 'Feb'), tags=['NBL'], title='Cairns Taipans v Adelaide 36ers', date='12 Feb 2027', cats='nbl', href='https://tickets.taipans.com/event/cairns-taipans-v-adelaide-36ers-vji7b0'),
    dict(img='event-toddler', badge=('13', 'Mar'), tags=['Kids &amp; family', 'New'], title='Lenny Pearce: Toddler Rave', date='13 Mar 2027', cats='family', href='https://premier.ticketek.com.au/shows/show.aspx?sh=TOTPARTY27'),
    dict(img='event-asa', badge=('19&ndash;21', 'Mar'), tags=['Conference'], title='2027 ASA Cairns Sonography Summit', date='19&ndash;21 Mar 2027', cta='More details', cats='conferences', href='https://asa-summit-2027.eventsairsite.com/registration'),
    dict(img='event-ajf', badge=('10&ndash;11', 'Apr'), tags=['Exhibition'], title='2027 Australian Jewellery Fair', date='10&ndash;11 Apr 2027', cta='More details', cats='exhibitions', href='https://expertiseevents.eventsair.com/ajf27/rego/Site/Register'),
    dict(img='event-crocs', badge=('25&ndash;27', 'May'), tags=['Conference'], title='Cairns Crocodiles 2027', date='25&ndash;27 May 2027', cats='conferences', href='https://cairnscrocodiles.jomablue.com/reg/store/cairns_crocs_2027'),
    dict(img='event-cdic', badge=('22&ndash;24', 'Jun'), tags=['Conference'], title='Communicable Diseases &amp; Immunisation Conference 2027', date='22&ndash;24 Jun 2027', cta='More details', cats='conferences', href='http://www.cdic2027.com/', detail='@whats-on/event-conference'),
    dict(img='event-tenors', badge=('26', 'Jun'), tags=['Live event', 'New'], featured=True, title='The TEN Tenors', date='26 Jun 2027', cats='live', href='https://premier.ticketek.com.au/shows/show.aspx?sh=TENORTEN27', detail='@whats-on/event-show'),
    dict(img='event-rma', badge=('27&ndash;30', 'Oct'), tags=['Conference'], title='Rural Medicine Australia 2027', date='27&ndash;30 Oct 2027', cta='More details', cats='conferences', href='https://rma.acrrm.org.au/rma27/'),
]

def whats_on():
    # What's On updates sign-up: the same form as the What's On card on the Newsletters page
    nl = ('<form class="c-form-card c-wo-signup" data-demo><h3>What&rsquo;s On updates</h3><p class="c-form-card__sub">New shows, on-sale dates and family events at the Centre.</p>'
          + field('Name', req=True, fid='wo-name') + field('Email', 'email', req=True, fid='wo-email') + field('Post code', req=True, fid='wo-pc')
          + '<fieldset class="c-field" style="border:0;padding:0"><legend>I&rsquo;m interested in:</legend>'
          + field('Live events and performances', 'check', fid='wo-a') + field('Christmas, Gala Dinners &amp; Special Venue Packages', 'check', fid='wo-b')
          + field('Careers &amp; Opportunities', 'check', fid='wo-c') + '</fieldset>'
          + f'<button class="c-btn c-btn--primary" type="submit">Sign me up{A}</button></form>')
    return page('whats-on', "What's On", 'whats-on/index.html', 'whats-on', 'CCC_whats_on_concept_v2', group="What's On", nav="What's On listing", css=['whats-on.css'], js=['whats-on.js'], elementor='Archive template (Events CPT) + Loop Grid', body=[
        hero("What's on at<br><em>the Convention Centre.</em>", 'Live shows, family events, NBL, and national and international conferences and exhibitions.', 'arena-concert-crowd', "What's on", [('Get event updates', '#never-miss')]),
        events(EVENTS, [('All', 'all'), ('Conventions &amp; conferences', 'conferences'), ('Exhibitions', 'exhibitions'), ('Kids &amp; family', 'family'), ('Live events', 'live'), ('NBL', 'nbl')],
               more=None, cal_html=calendar('December 2026', 0, 31, events=(20, 31), status='2 events in December', prev_days=(30,))),
        alert('Buy tickets only from authorised sellers', "Ticket buttons link to the official seller for each event. To avoid fraud, don't buy from unofficial sites."),
        cta_band('Never miss an event', 'Get new shows, on-sale dates and conference news in your inbox.', 'arena-bull-riders-fire', None, btns=[('Sign up for updates', '@news-media/newsletters')], id='never-miss'),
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
    ])

def pages():
    return [whats_on(), event_show(), event_conference()]
