from ccc import *

def contact():
    find = ('<div class="c-split__card c-split__card--find"><div class="c-split__body" style="padding:30px 32px">' + head('Find us') +
            deflist([('Address', 'Cnr Wharf &amp; Sheridan Street, Cairns QLD 4870'), ('Phone', '(07) 4042 4200'), ('Postal', 'PO Box 8084, Cairns QLD 4870'), ('Email', '[General email to add]'), ('Opening hours', '[Office hours to add]')]) +
            '</div><div class="c-split__media c-map-ph"><span class="c-map-ph__pin" aria-hidden="true"></span><span class="c-map-ph__label">[Placeholder: embedded map with directions link]</span></div></div>')
    return page('contact', 'Contact us', 'contact/index.html', 'contact', 'CCC_contact_concept_v2', nav='Contact', group='Contact', body=[
        hero('Get <em>in touch.</em>', 'Our team is ready to help with your event, your visit or your enquiry.', 'cairns-esplanade-aerial', 'Contact', [('Sales and event enquiry', '@contact/sales-enquiry'), ('Call (07) 4042 4200', 'tel:+61740424200')]),
        cards([dict(variant='plain', label='Events', title='Sales and event enquiry', text='Planning a conference, exhibition, function or show? Tell us about your event.', link=('Send an enquiry', '@contact/sales-enquiry')),
               dict(variant='plain', label='General', title='General enquiry', text='Questions about the Centre, visiting or anything else.', link=('Send an enquiry', '#general')),
               dict(variant='plain', label='Media', title='Media enquiries', text='[Media contact to add.]', link=('Contact media team', '@news-media')),
               dict(variant='plain', label='Careers', title='Careers', text='See current roles and get job alerts.', link=('View careers', '@about/careers'))],
              4, 'How can we help?', 'Choose the right team.'),
        section('split', find, id='find-us'),
        cards([dict(variant='soft', label='Visit', title='Getting here', text='Parking, drop-off zones and directions.', link=('Visit information', '@visit')),
               dict(variant='soft', label='Access', title='Accessibility', text='Access information for every guest.', link=('Accessibility', '@visit/accessibility')),
               dict(variant='soft', label='Parking', title='Car park', text='Rates, hours and EV charging.', link=('Car park', '@visit/car-park'))], 3),
        newsletter(),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def sales_enquiry():
    yn = lambda label, n: f'<fieldset class="c-field" style="border:0;padding:0;margin:0 0 12px"><legend>{label}</legend><div style="display:flex;gap:10px">' + ''.join(f'<label class="c-choice"><input type="radio" name="{n}"> {x}</label>' for x in ('Yes', 'No')) + '</div></fieldset>'
    extras = '<fieldset class="c-field" style="border:0;padding:0"><legend>Additional requirements</legend><div style="display:flex;flex-wrap:wrap;gap:10px">' + ''.join(
        f'<label class="c-choice"><input type="checkbox"> {x}</label>' for x in ('Breakout rooms', 'Gala dinner', 'Exhibition space', 'Welcome function')) + '</div></fieldset>'
    f = ('<h3 style="margin-bottom:12px">Your details</h3>' + row(field('First name', req=True), field('Last name', req=True)) + row(field('Company name', req=True), field('Position'))
         + row(field('Company location (country)', 'select', ['Select country', 'Australia', 'New Zealand', 'Singapore', 'Other'], req=True), field('State (if Australia)', 'select', ['Select state', 'QLD', 'NSW', 'VIC', 'WA', 'SA', 'TAS', 'ACT', 'NT']))
         + row(field('Phone', 'tel', req=True), field('Email', 'email', req=True))
         + '<h3 style="margin:18px 0 12px">Your event</h3>' + row(field('Type of event', 'select', ['Conference, meetings, live event, exhibition, gala...', 'Conference', 'Exhibition', 'Meeting', 'Gala dinner', 'Live event'], req=True), field('Number of attendees', 'number', ph='e.g. 500', req=True))
         + row(field('Start date', 'date', req=True), field('End date', 'date', req=True)) + row(field('Alternate start date', 'date'), field('Alternate end date', 'date'))
         + row(yn('Audio visual required?', 'av'), yn('Catering required?', 'cat')) + yn('Have you used our facilities before?', 'used') + extras
         + field('Your enquiry', 'textarea', ph='Event brief, timings, purpose, catering and AV needs, room set-up, access and bump-in times', req=True))
    aside = (contact_box('Prefer to talk?', ['Call our sales team<br><strong><a href="tel:+61740424200">+61 7 4042 4200</a></strong>', 'Email<br><strong><a href="mailto:sales@cairnsconvention.com.au">sales@cairnsconvention.com.au</a></strong>', "We'll respond within [X] business days."], navy=True)
             + '<div class="c-contact-box"><h3>While you plan</h3><ul class="c-linklist" style="margin-top:6px">' + ''.join(f'<li><a href="{h}">{l}{A}</a></li>' for l, h in [('Rooms and spaces', '@plan/rooms-and-spaces'), ('Event planner resources', '@plan/planner-resources'), ('Event funding support', '@plan/event-funding')]) + '</ul></div>')
    return page('contact/sales-enquiry', 'Sales and event enquiry', 'contact/sales-enquiry.html', 'contact', 'CCC_sales_enquiry_concept_v1', group='Contact', body=[
        hero('Tell us<br><em>about your event.</em>', 'Our team is ready to help with your enquiry, call +61 7 4042 4200 or complete the form.', 'centre-facade-day', 'Sales and event enquiry'),
        form(f, aside, submit='Send enquiry'),
        note('Concept only: fields follow the current site; privacy text, response time and layout are to be confirmed.'),
    ])

def pages():
    return [contact(), sales_enquiry()]
