from ccc import *

POSTS = [
    dict(img='ph:', badge='Featured blog', meta='30 Jul 2026', title='How Cairns built a $1.67bn business events economy', text='A look at the economic impact of business events in Cairns.', link=('Read more', '#'), cats='blogs'),
    dict(img='ph:', badge='Featured blog', meta='19 Aug 2026', title='Inside the Changing Places facility at Cairns Convention Centre', text='Why accessible facilities matter for delegates and guests.', link=('Read more', '#'), cats='blogs'),
    dict(img='ph:', badge='Media release', meta='23 Jun 2026', title='Breakthrough skin cancer detection technology showcased at BioEM 2026', text='Research on show at a Cairns conference.', link=('Read more', '#'), cats='releases'),
    dict(img='food-oyster', badge='Case study', meta='12 Jun 2026', title='Burii: First Nations dining experience at Cairns Convention Centre', text='A cultural dining experience inspired by Country and story.', link=('Read more', '@about/burii'), cats='cases'),
    dict(img='ph:', badge='Media release', meta='11 May 2026', title='World Ecoacoustics Congress 2026', text='Cairns wins the congress with James Cook University.', link=('Read more', '#'), cats='releases'),
    dict(img='delegates-buffet', badge='Case study', meta='[Date]', title='ALGA National Roads Congress 2026', text='[Summary to add]', link=('Read more', '@news-media/case-study'), cats='cases'),
]
MEDIA_TIP = lambda: tip_band('Media enquiries', '[Media contact name, email and phone to add.]', [('Contact media team', '@contact')])

def news():
    return page('news-media', 'News and media', 'news-media/index.html', 'news-media', 'CCC_news_media_concept_v2', nav='News &amp; Media overview', group='News &amp; Media', elementor='Page (section parent) + Loop Grid (Posts)', body=[
        hero('Stories from the Centre.', 'Media releases, event highlights and behind-the-scenes insights from the Cairns Convention Centre.', 'conference-panel', 'News &amp; Media', [('Media releases', '@news-media/media-releases'), ('Subscribe', '@news-media/newsletters')]),
        section('jump-pills', '<div class="c-pills" data-filter="news-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('Latest', 'all'), ('Media releases', 'releases'), ('Case studies', 'cases'), ('Featured blogs', 'blogs')]) + '</div>'
                + '<div class="c-pills" style="margin-top:10px"><a class="c-pill" href="@news-media/newsletters">Newsletters</a><a class="c-pill" href="@news-media/media-library">Media library</a></div>', label='Filter stories'),
        cards(POSTS[:5], 3, 'Latest', grid_id='news-grid', after='<div style="text-align:center;margin-top:28px">' + btn('Load more stories', '#', 'outline', arrow=False, size='lg') + '</div>'),
        MEDIA_TIP(),
        newsletter(),
        note('Concept only: posts and dates are from the current site; categories, filters and media contact are to be confirmed.'),
    ])

def releases():
    items = [dict(img='ph:', badge='Media release', meta='30 Jul 2026', title='How Cairns built a $1.67bn business events economy', text='A look at the economic impact of business events in Cairns.', link=('Read more', '#'), cats='y2026'),
             dict(img='food-oyster', badge='Media release', meta='12 Jun 2026', title='Burii: First Nations dining experience at Cairns Convention Centre', text='A cultural dining experience inspired by Country and story.', link=('Read more', '#'), cats='y2026'),
             dict(img='ph:', badge='Media release', meta='11 May 2026', title='World Ecoacoustics Congress 2026', text='Cairns wins the congress with James Cook University.', link=('Read more', '#'), cats='y2026'),
             dict(img='ph:', badge='Media release', meta='23 Mar 2026', title='Cairns Convention Centre launches Innovate Reconciliation Action Plan 2026', text='A commitment to embed reconciliation across the Centre.', link=('Read more', '#'), cats='y2026'),
             dict(img='ph:', badge='Media release', meta='[Date]', title='Cairns Convention Centre to host RotorTech 2028', text='[Summary to add.]', link=('Read more', '#'), cats='y2025'),
             dict(img='ph:', badge='Media release', meta='[Date]', title='Rural Medicine Australia is coming to Cairns in 2027', text='Hundreds of rural and remote doctors will gather in Cairns.', link=('Read more', '#'), cats='y2025')]
    return page('news-media/media-releases', 'Media releases', 'news-media/media-releases.html', 'news-media', 'CCC_media_releases_concept_v1', group='News &amp; Media', elementor='Archive template (Posts, Media release category)', body=[
        page_title('Official announcements', 'The latest news from the Cairns Convention Centre.', 'Media releases'),
        section('jump-pills', '<div class="c-pills" data-filter="release-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('All years', 'all'), ('2026', 'y2026'), ('2025', 'y2025'), ('2024', 'y2024')]) + '</div>', label='Filter by year'),
        cards(items, 3, 'Media releases', grid_id='release-grid', after='<div style="text-align:center;margin-top:28px">' + btn('Load more releases', '#', 'outline', arrow=False, size='lg') + '</div>'),
        MEDIA_TIP(),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

CASES = [dict(img='ph:', badge='Case study', meta='6 May 2026', title='20th International Bat Research Conference at Cairns Convention Centre', text='How the Centre supported a global research conference.', link=('Read more', '@news-media/case-study'), cats='health'),
         dict(img='ph:', badge='Case study', meta='3 Feb 2026', title='CAPA Airline Leader Summit redefines regional event potential', text='A major aviation summit in a regional destination.', link=('Read more', '@news-media/case-study'), cats='aviation'),
         dict(img='delegates-buffet', badge='Case study', meta='[Date]', title='ALGA National Roads Congress 2026', text='[Summary to add]', link=('Read more', '@news-media/case-study'), cats='government')]

def case_studies():
    return page('news-media/case-studies', 'Case studies', 'news-media/case-studies.html', 'news-media', 'CCC_case_studies_concept_v1', group='News &amp; Media', elementor='Archive template (Case studies CPT)', body=[
        page_title('Events that came to life in Cairns.', 'Real stories, delegate numbers and results from events hosted at the Centre.', 'Case studies', [('Start an enquiry', '@contact/sales-enquiry')]),
        section('jump-pills', '<div class="c-pills" data-filter="case-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('All', 'all'), ('Health and science', 'health'), ('Aviation', 'aviation'), ('Government', 'government'), ('Association', 'association'), ('Corporate', 'corporate')]) + '</div>', label='Filter case studies'),
        cards(CASES, 3, 'Case studies', grid_id='case-grid'),
        cta_band('Your event could be next', 'Tell us about your event and we will help you shape it.', 'plenary-conference-screens', None, [('Start an enquiry', '@contact/sales-enquiry'), ('Explore rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        note('Concept only: listing uses studies from the current site; ALGA and filters are to be confirmed.'),
    ])

def case_study():
    return page('news-media/case-study', '20th International Bat Research Conference', 'news-media/case-studies/bat-research-conference.html', 'news-media', 'CCC_case_study_template_concept_v1',
                group='Case study template', nav='Case study (template)', template='Case studies (CPT single)', elementor='Theme Builder > Single (Case studies CPT)',
                crumbs=[('Home', 'home'), ('News &amp; Media', 'news-media'), ('Case studies', 'news-media/case-studies'), ('20th International Bat Research Conference', 'news-media/case-study')], body=[
        hero('20th International Bat Research Conference', 'How the Cairns Convention Centre supported a global research conference.', 'ph:Photo', 'Case study', [('Plan your event', '@contact/sales-enquiry')],
             stats_=[('[Number]', 'delegates'), ('[Number]', 'countries represented'), ('[Dates]', 'event dates'), ('[Rooms]', 'spaces used')]),
        prose(['[Overview of the event, the organiser and what they wanted to achieve.]', '[The challenge: what the organiser needed from the venue and destination.]',
               '[How the Centre and the Cairns community delivered.]', '[Results and feedback from delegates and the organiser.]'], 'The event',
              aside=[('Event', '20th International Bat Research Conference'), ('Organiser', '[Organiser]'), ('Dates', '[Dates]'), ('Delegates', '[Number]'), ('Spaces', '[Rooms used]')], aside_title='Event details'),
        quote('[Client testimonial to add: a short quote about the experience of hosting in Cairns.]', '[Name, role, organisation]', tint=True),
        gallery(['ph:Photo', 'ph:Photo', 'ph:Photo', 'ph:Photo', 'ph:Photo']),
        cards(CASES[1:] + [CASES[2]], 3, 'More case studies'),
        cta_band('Plan your next event', 'Tell us about your event and we will help you shape it.', 'ph:Photo', 'Host with us', [('Start an enquiry', '@contact/sales-enquiry'), ('Explore rooms and spaces', '@plan/rooms-and-spaces', 'link-light')]),
        note('Concept only: template shown with the IBRC case study; all figures, copy and quotes are placeholders to confirm with the client.'),
    ])

def blogs():
    items = [dict(img='ph:', badge='Featured blog', meta='19 Aug 2026', title='Inside the Changing Places facility at Cairns Convention Centre', text='Why accessible facilities matter for delegates and guests.', link=('Read more', '#')),
             dict(img='ph:', badge='Featured blog', meta='23 Jun 2026', title='Breakthrough skin cancer detection technology showcased at BioEM 2026', text='Research on show at a Cairns conference.', link=('Read more', '#')),
             dict(img='rainforest-fig-tree', badge='Featured blog', meta='8 Dec 2025', title='Cairns as a living laboratory', text="How Cairns' setting shapes research and events.", link=('Read more', '#'))]
    return page('news-media/featured-blogs', 'Featured blogs', 'news-media/featured-blogs.html', 'news-media', 'CCC_featured_blogs_concept_v2', group='News &amp; Media', elementor='Archive template (Posts, Blog category)', body=[
        page_title('Longer stories from the Centre.', 'Facilities, research and regional topics.', 'Featured blogs'),
        cta_band('Inside the Changing Places facility', 'Why accessible facilities matter for delegates and guests. [Excerpt to confirm.]', 'ph:Photo', 'Featured blog', [('Read more', '#')],
                 extra_html='<p style="font-size:13.5px;opacity:.85">19 August 2026</p>'),
        cards(items, 3, 'All blogs'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def newsletters():
    f1 = (field('Name', req=True, fid='n1-name') + field('Email', 'email', req=True, fid='n1-email') + field('Post code', req=True, fid='n1-pc')
          + '<fieldset class="c-field" style="border:0;padding:0"><legend>I\'m interested in</legend>' + field('Live events and performances', 'check', fid='n1-a') + field('Gala dinners and venue packages', 'check', fid='n1-b') + '</fieldset>')
    f2 = (field('Name', req=True, fid='n2-name') + field('Email', 'email', req=True, fid='n2-email') + field('Company', req=True, fid='n2-co')
          + field('Organisation type', 'select', ['Select', 'Association', 'Corporate', 'Government', 'Professional conference organiser', 'Other'], fid='n2-type'))
    def nl_card(label, title, text, fields, archive):
        return (f'<form class="c-form-card" data-demo>{pill_label(label)}<h3 style="margin-top:10px">{t(title)}</h3><p class="c-form-card__sub">{t(text)}</p>{fields}'
                f'<button class="c-btn c-btn--primary" type="submit">Sign me up{A}</button></form>')
    grid = '<div class="l-grid l-grid--2">' + nl_card('General', "What's On updates", 'New shows, on-sale dates and family events at the Centre.', f1, 2) + nl_card('Business', 'Business event updates', 'Conferences, exhibitions and news for planners and industry.', f2, 2) + '</div>'
    return page('news-media/newsletters', 'Newsletters', 'news-media/newsletters.html', 'news-media', 'CCC_newsletters_concept_v1', group='News &amp; Media', body=[
        hero('Stay in the loop.', 'Choose the updates you want and we will send them straight to your inbox.', 'plenary-conference-screens', 'Newsletters', [('Choose your newsletter', '#choose')]),
        section('form', head('Choose your newsletter', id='choose') + grid),
        docs([dict(title='[Newsletter issue title]', meta='[Month Year]', action='View') for _ in range(4)], 'Past issues', '[Archive of recent newsletters to add.]', cols=2),
        note("Concept only: form fields match the current site's two newsletter forms; archive is to be confirmed."),
    ])

def media_library():
    assets = [('Cairns aerial', 'cairns-esplanade-aerial', 'photos'), ('Cairns marina', 'cairns-marina-aerial', 'photos'), ('Rainforest river', 'rainforest-river-aerial', 'photos'), ('Plenary', 'plenary-conference-screens', 'photos'),
              ('Trinity Room', 'trinity-room', 'photos'), ('Gala performance', 'show-dancers', 'photos'), ('Live event', 'concert-stage', 'videos'), ('Centre exterior', 'centre-exterior-dusk', 'photos')]
    return page('news-media/media-library', 'Media library', 'news-media/media-library.html', 'news-media', 'CCC_media_library_concept_v1', group='News &amp; Media', body=[
        page_title('Images, logos and assets.', 'Download approved assets for media and event partners.', 'Media library'),
        section('jump-pills', '<div class="c-pills" data-filter="asset-grid">' + ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for l, v in
                [('All', 'all'), ('Photos', 'photos'), ('Videos', 'videos'), ('Logos and brand', 'logos'), ('Floor plans', 'plans'), ('Fact sheets', 'facts')]) + '</div>', label='Filter assets'),
        cards([dict(img=im, title=n, text='[Credit and size to add]', link=('Download', '#', 'down'), cats=c) for n, im, c in assets], 4, 'Assets', grid_id='asset-grid', keep2=True,
              after='<div style="text-align:center;margin-top:28px">' + btn('Load more assets', '#', 'outline', arrow=False, size='lg') + '</div>'),
        cards([dict(variant='plain', label='Usage', title='Usage terms', text='[Usage and credit terms to add, including artwork and photographer credits.]'),
               dict(variant='plain', label='Brand', title='Brand guidelines', text='[Logo files and guidelines to add.]', link=('Download', '#', 'down')),
               dict(variant='plain', label='Media', title='Media enquiries', text='[Media contact name, email and phone to add.]', link=('Contact', '@contact'))], 3, 'Using our assets'),
        note('Concept only: content is from the current site; items in brackets and photos are to be confirmed.'),
    ])

def pages():
    return [news(), releases(), case_studies(), case_study(), blogs(), newsletters(), media_library()]
