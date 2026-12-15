"""
Cairns Convention Centre: component library for the static build.

Every function here renders ONE component as a top-level <section> with
class "c-<name>" and data-component="<name>". Each one becomes one Elementor
container (or saved template / global widget) in the WordPress rebuild.

Conventions used in page content:
  href="@plan/why-cairns"   link to another page by its id (resolved at build)
  img="reef-turtle"         photo in assets/img/photos/reef-turtle.jpg
  img="ph:Executive Chef"   photo still to come: renders a navy placeholder
  [Square brackets]         placeholder copy: highlighted on the page as [TBC]
"""
import re, os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHOTO_DIR = os.path.join(ROOT, 'assets', 'img', 'photos')

# --------------------------------------------------------------------------
# Component registry: names, Elementor equivalents, notes (feeds canvas + style guide)
# --------------------------------------------------------------------------
COMPONENTS = {
  'header':        ('Header', 'Theme Builder > Header. Nav Menu widget (dropdowns), Icon widgets, Button', 'Global. Search, 360 virtual tour and Google Maps icons sit in line with the menu, then the Contact button. Burger menu below 1024px.'),
  'breadcrumb':    ('Breadcrumb', 'Breadcrumbs widget (Yoast or Rank Math)', 'Home > Section > Page'),
  'hero-home':     ('Homepage video hero', 'Container with background video + Heading + Buttons', 'Full-bleed. Video, captions and the petal brand graphic still to supply.'),
  'hero':          ('Page hero', 'Container (background image + gradient overlay) + Heading + Buttons. Save as template', 'Pill label, two-line H1, intro, orange primary + white outline button. Variant: stats bar overlapping the bottom.'),
  'page-title':    ('Page title', 'Container + Heading + Text Editor', 'For pages that open with a tool or listing instead of a photo hero.'),
  'jump-pills':    ('Jump / tab pills', 'Buttons in a flex container linking to Menu Anchors', 'Active pill is solid navy. Scrolls sideways on mobile.'),
  'section-head':  ('Section heading', 'Heading + Text Editor (+ Button as text link)', 'H2, one-line intro, optional "View all" link on the right.'),
  'intro-split':   ('Intro split', 'Container (2 columns) + Heading + Text Editor, left border on column 2', 'Large statement heading left, copy right.'),
  'prose':         ('Rich text', 'Text Editor', 'Long-form copy.'),
  'cards':         ('Photo cards grid', 'Loop Grid with a Loop Item template, or Image Box global widgets in a Grid container', 'Variants: default, feature, overlay, soft (tinted, no photo), plain, side, resource (PDF / ONLINE), help ("Can\'t find it?").'),
  'docs':          ('Document rows', 'Icon Box widgets in a Grid container, or Loop Grid on Resources CPT', 'PDF icon, title, meta, Download link.'),
  'split':         ('Split feature card', 'Container (2 columns): Image + Heading/Text/Button', 'Image one side, copy the other. Variants: reverse, tint, flat, wide.'),
  'cta-band':      ('Navy CTA band', 'Saved section / global widget: Container (2 columns, navy background)', 'Image left, navy panel right, pill label, heading, copy, orange button + text link.'),
  'band':          ('Full-width navy band', 'Full-width Container + Heading + Button', 'Short call to action across the full page width.'),
  'tip-band':      ('Teal tip band', 'Saved section: Container (teal tint, radius 26)', 'Heading and copy left, navy button right.'),
  'newsletter':    ('Newsletter band', 'Saved section: Heading + Text + Button', '"Stay up to date" band with a button to the Newsletters page.'),
  'steps':         ('Numbered rows', 'Container rows: Heading (number) + Heading + Text Editor', '01 / 02 / 03 reasons or steps.'),
  'stats':         ('Stat / fact tiles', 'Counter widgets in a Grid container', 'Variants: tiles, stacked, bar (overlaps the hero), navy.'),
  'video':         ('Video', 'Video widget (YouTube / Vimeo / self-hosted)', 'Poster, play button, title, optional chapter pills.'),
  'tour-banner':   ('360 tour banner', 'Container (background image) + Heading + Button', 'Links to the VR tour.'),
  'events':        ('Event listing', 'Loop Grid on the Events CPT + Taxonomy Filter; calendar needs a plugin (e.g. The Events Calendar)', 'Grid / List / Calendar toggle and category filters.'),
  'alert':         ('Alert band', 'Icon Box widget in a bordered Container', 'Ticket-scam warning and other notices.'),
  'whats-on-home': ("What's On (homepage)", 'Container: calendar (plugin) + Loop Grid (4 upcoming) + Button', 'Category filters, calendar and event tiles at equal height, a Subscribe button (links to Newsletters) under the calendar and a View all events link under the tiles.'),
  'enquiry':       ('Enquiry block', 'Saved section: full-width Container (background image + overlay, 2 columns) + Form widget (Pro)', '"Bring your event to Cairns." on a darkened Esplanade Lagoon photo , three quick links + "Start your enquiry" form card: Event type (required select) and an Enquire now button.'),
  'form':          ('Full form', 'Form widget (Pro), multi-step', 'Contact and sales enquiry pages.'),
  'faq':           ('Accordion / FAQ', 'Accordion widget (uses <details>, FAQ schema on)', 'All items start closed.'),
  'quote':         ('Quote', 'Testimonial widget or Blockquote', 'Client quote with attribution.'),
  'table':         ('Table', 'TablePress shortcode or HTML widget', 'Capacity charts and the AV matrix.'),
  'gallery':       ('Gallery', 'Gallery widget (Pro) with lightbox', 'One large image + four small.'),
  'tiles':         ('Image tiles', 'Image Box widgets in a Grid container', 'Small linked image tiles (Jump to a space).'),
  'logos':         ('Logo grid', 'Image Carousel or Gallery widget', 'Client and partner logos.'),
  'list-feature':  ('List + feature card', 'Container (2 columns): Icon List + navy Container', 'Numbered list rows beside a case study card.'),
  'bento':         ('News bento', 'Loop Grid (Posts) with a featured Loop Item', 'Homepage News & Media.'),
  'map':           ('Interactive map', 'Embed (Google My Maps / Mapbox) or a map plugin. Decide later', 'Image with pins, popup card, filters and a legend.'),
  'capacity':      ('Capacity selector', 'Tabs widget: one tab per layout (Single template for Rooms CPT, fields from ACF)', 'Layout list, seating diagram, guests and area.'),
  'room-browser':  ('Room browser', 'Tabs widget with a Loop Item per room', 'Space pills, photo, specs, capacities.'),
  'finder':        ('Space finder', 'Custom code (small JS) or a filter plugin. Flag for the build', 'Guest slider and layout pills rank rooms by capacity.'),
  'panels':        ('Expanding panels', 'Container with custom CSS (flex-grow on hover), or an Image Accordion add-on', 'Events we host.'),
  'prevnext':      ('Previous / next', 'Post Navigation widget', 'Room and case study templates.'),
  'timeline':      ('Timeline', 'Icon List / Container rows (or a Timeline add-on)', 'Dated milestones.'),
  'photo-band':    ('Full-width photo band', 'Full-width Container (background image + overlay) + Heading + Text + Button', 'Destination statement over a landscape photo.'),
  'flight-map':    ('Flight routes', 'Counter widgets + embed or image for the route map', 'Airport facts beside a route map (interactive later).'),
  'vr-viewer':     ('VR tour embed', 'HTML widget with the existing VR / Matterport iframe', 'Placeholder for the existing VR tool. Hotspots pull capacity data.'),
  'season-chart':  ('Season chart', 'HTML widget (or an image) fed from a simple table', 'Month bars for what is in season.'),
  'checker':       ('Eligibility checker', 'Form widget (Pro) with select fields; results need custom logic or a simple redirect', 'Event type, delegates and year with a call to action.'),
  'climate-chart': ('Climate chart', 'HTML widget with an inline SVG chart (or an image); data from the Bureau of Meteorology', 'Temperature and rainfall by month.'),
  'not-found':     ('404', 'Theme Builder > 404', 'Search and quick links.'),
  'ack':           ('Acknowledgement of Country', 'Part of the Footer template', 'Fixed text.'),
  'partners':      ('Partner strip', 'Part of the Footer template: Image widgets + Text Editor', 'Queensland Government and Legends Global on the left; accreditation logos on the right.'),
  'footer':        ('Footer', 'Theme Builder > Footer', 'Logo, address, Subscribe, social, link columns, legal row.'),
}

# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
ICONS = {
  'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>',
  'down': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15M6 13l6 6 6-6"/></svg>',
  'chev': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
  'left': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>',
  'right': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>',
  'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
  'vr': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5C3 7.7 3.7 7 4.5 7h15c.8 0 1.5.7 1.5 1.5v7c0 .8-.7 1.5-1.5 1.5h-4l-2-2.5h-3L8.5 17h-4C3.7 17 3 16.3 3 15.5v-7Z"/><circle cx="8" cy="12" r="1.8"/><circle cx="16" cy="12" r="1.8"/></svg>',
  'map': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20V6.5Z"/><path d="M9 4v13.5M15 6.5V20"/></svg>',
  'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
  'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linejoin="round" aria-hidden="true"><path d="M12 21.5s-6.5-6.2-6.5-11.3a6.5 6.5 0 0 1 13 0c0 5.1-6.5 11.3-6.5 11.3Z"/><circle cx="12" cy="10.2" r="2.4"/></svg>',
  'tour360': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><text x="12" y="12.2" text-anchor="middle" font-size="8.6" font-weight="800" fill="currentColor" stroke="none" font-family="Arial, sans-serif">360&#176;</text><path d="M5.2 13.6C3.2 14.4 2 15.4 2 16.5c0 2.5 4.5 4.5 10 4.5 1.6 0 3.1-.2 4.4-.5"/><path d="M18.8 13.6c2 .8 3.2 1.8 3.2 2.9 0 1.3-1.2 2.4-3.2 3.2"/><path d="m14.8 18.6 1.8 1.5-1.6 1.7"/></svg>',
  'play': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5-13-7.5Z"/></svg>',
  'pause': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',
  'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>',
  'cal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
  'grid': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg>',
  'list': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/></svg>',
  'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
  'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg>',
  'volume': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5h4l5-4v13l-5-4H4v-5Z"/><path d="M16.5 9a4 4 0 0 1 0 6M19 6.5a7.5 7.5 0 0 1 0 11"/></svg>',
  'cc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M10.5 10.2a2.2 2.2 0 1 0 0 3.6M17 10.2a2.2 2.2 0 1 0 0 3.6"/></svg>',
  'full': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg>',
}
def icon(n): return ICONS[n]
A = ICONS['arrow']

_TBC = re.compile(r'\[([^\]<>]{1,160})\]')
def t(s):
    """Text content: allows inline HTML we write ourselves, highlights [placeholders]."""
    if s is None: return ''
    return _TBC.sub(r'<span class="tbc">[\1]</span>', str(s))

def attr(s): return escape(str(s), quote=True)

_PHOTO_SIZES = {}
def _size(name):
    if name not in _PHOTO_SIZES:
        try:
            from PIL import Image
            with Image.open(os.path.join(PHOTO_DIR, name + '.jpg')) as im: _PHOTO_SIZES[name] = im.size
        except Exception:
            _PHOTO_SIZES[name] = (1600, 1067)
    return _PHOTO_SIZES[name]

ALT = {}  # filled by photos.py

def img(name, alt=None, cls='', eager=False):
    """Photo or placeholder. name 'ph:Label' gives a placeholder block."""
    if not name: return ''
    if name.startswith('ph:'):
        label = name[3:] or 'Photo'
        return f'<div class="c-ph{(" " + cls) if cls else ""}" role="img" aria-label="Photo to come: {attr(label)}">[{escape(label)}]</div>'
    w, h = _size(name)
    alt = alt if alt is not None else ALT.get(name, '')
    load = '' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{{{{root}}}}assets/img/photos/{name}.jpg" alt="{attr(alt)}" width="{w}" height="{h}"{load} decoding="async">'

def btn(label, href='#', style='primary', arrow=True, size='', extra=''):
    cls = f'c-btn c-btn--{style}' + (f' c-btn--{size}' if size else '')
    return f'<a class="{cls}" href="{attr(href)}"{extra}>{t(label)}{A if arrow else ""}</a>'

def link(label, href='#', cls='', arrow='arrow'):
    ic = ICONS[arrow] if arrow else ''
    return f'<a class="c-link-arrow{(" " + cls) if cls else ""}" href="{attr(href)}">{t(label)}{ic}</a>'

def buttons(items, default_styles=('primary', 'outline-light')):
    """items: list of (label, href) or (label, href, style). Returns a btn-row."""
    if not items: return ''
    out = []
    for i, b in enumerate(items):
        style = b[2] if len(b) > 2 else default_styles[min(i, len(default_styles) - 1)]
        if style == 'link':
            out.append(link(b[0], b[1]))
        elif style == 'link-light':
            out.append(link(b[0], b[1], 'c-link-arrow--light'))
        else:
            out.append(btn(b[0], b[1], style, arrow=(style not in ('outline-light', 'outline')) or (len(b) > 3 and b[3])))
    return '<div class="c-btn-row">' + ''.join(out) + '</div>'

def pill_label(s, variant=''):
    if not s: return ''
    return f'<span class="c-pill-label{(" c-pill-label--" + variant) if variant else ""}">{t(s)}</span>'

def slug(s): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>', '', s).lower()).strip('-')

def section(name, inner, cls='', id=None, container=True, variant=None, tag='section', label=None):
    c = f'c-{name}' + (f' {cls}' if cls else '')
    i = f' id="{id}"' if id else ''
    v = f' data-variant="{variant}"' if variant else ''
    lab = f' aria-label="{attr(label)}"' if label else ''
    body = f'<div class="l-container">{inner}</div>' if container else inner
    return f'<{tag} class="{c}" data-component="{name}"{v}{i}{lab}>{body}</{tag}>'

def head(title=None, intro=None, link_=None, label=None, h='h2', center=False, id=None):
    """Section heading helper (H2 + intro + optional link). Lives inside a component."""
    if not (title or intro or link_): return ''
    lb = pill_label(label) if label else ''
    tt = f'<{h}{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</{h}>' if title else ''
    ii = f'<p>{t(intro)}</p>' if intro else ''
    ll = f'<div class="c-section-head__link">{link(*link_)}</div>' if link_ else ''
    return f'<div class="c-section-head{" c-section-head--center" if center else ""}"><div>{lb}{tt}{ii}</div>{ll}</div>'

def note(text):
    """Designer note from the mockup (placeholder status). Delete for Elementor."""
    return f'<div class="l-container" data-note><p class="c-note">{t(text)}</p></div>'

# --------------------------------------------------------------------------
# Site navigation
# --------------------------------------------------------------------------
NAV = [
  ('plan', 'Plan', [
    ('Planning', ['plan/why-cairns', 'plan/rooms-and-spaces', 'plan/menus', 'plan/audio-visual', 'plan/event-funding', 'plan/virtual-tour', 'plan/planner-resources', 'plan/exhibitor-resources']),
    ('Events', ['plan/conventions', 'plan/exhibitions', 'plan/meetings', 'plan/gala-dinners', 'plan/concerts', 'plan/christmas-functions']),
  ]),
  # Accommodation, Things to do and Food and drink are hidden from the menu for now (pages still build): 'visit/accommodation', 'visit/things-to-do', 'visit/food-and-drink'
  ('visit', 'Visit', [(None, ['visit/discover-cairns', 'visit/accessibility', 'visit/car-park'])]),
  ('whats-on', "What's On", None),
  ('about', 'About', [(None, ['about/testimonials', 'about/sustainability', 'about/community', 'about/awards', 'about/reconciliation', 'about/careers'])]),
  ('news-media', 'News &amp; Media', [(None, ['news-media/media-releases', 'news-media/case-studies', 'news-media/featured-blogs', 'news-media/newsletters', 'news-media/media-library'])]),
  ('contact', 'Contact', None),
]
# Menu labels (override the page's own nav label in the header dropdowns only)
NAV_MENU_LABELS = {
  'plan/why-cairns': 'Why Cairns', 'plan/rooms-and-spaces': 'Rooms and Spaces', 'plan/menus': 'Menus', 'plan/audio-visual': 'Audio Visual',
  'plan/event-funding': 'Event Funding Support', 'plan/virtual-tour': 'Virtual Tour', 'plan/planner-resources': 'Event Planner Resources',
  'plan/exhibitor-resources': 'Exhibitor Resources', 'plan/conventions': 'Conventions and Conferences', 'plan/exhibitions': 'Exhibitions',
  'plan/meetings': 'Meetings and Seminars', 'plan/gala-dinners': 'Functions and Gala Dinners', 'plan/concerts': 'Concerts and Entertainment',
  'plan/christmas-functions': 'Christmas Functions', 'visit/discover-cairns': 'About Cairns',
}
NAV_LABELS = {}  # page id -> nav label, filled by build
MAPS_URL = 'https://www.google.com/maps/search/?api=1&amp;query=Cairns+Convention+Centre'

def header(current_section=None):
    items = []
    for sid, label, groups in NAV:
        if sid == 'contact':
            continue  # Contact is the header button, not a menu item
        cur = ' is-current' if sid == current_section else ''
        if not groups:
            items.append(f'<li class="c-nav__item{cur}"><a class="c-nav__link" href="@{sid}">{label}</a></li>')
            continue
        cols = []
        for gtitle, ids in groups:
            gt = f'<div class="c-nav__col-title">{gtitle}</div>' if gtitle else ''
            lis = ''.join(f'<li><a href="@{pid}">{NAV_MENU_LABELS.get(pid, NAV_LABELS.get(pid, pid))}</a></li>' for pid in ids)
            cols.append(f'<div class="c-nav__col">{gt}<ul>{lis}</ul></div>')
        mega = ' c-nav__sub--mega' if len(groups) > 1 else ''
        items.append(f'<li class="c-nav__item has-sub{cur}"><a class="c-nav__link" href="@{sid}">{label}</a>'
                     f'<button class="c-nav__toggle" aria-expanded="false" aria-label="Show {label} pages">{icon("chev")}</button>'
                     f'<div class="c-nav__sub{mega}">{"".join(cols)}</div></li>')
    icons = (f'<a class="c-icon-btn" href="@search" aria-label="Search">{icon("search")}</a>'
             f'<a class="c-icon-btn" href="@plan/virtual-tour" aria-label="360 virtual tour">{icon("tour360")}</a>'
             f'<a class="c-icon-btn" href="{MAPS_URL}" target="_blank" rel="noopener" aria-label="Find us on Google Maps (opens in a new tab)">{icon("pin")}</a>')
    return (f'<header class="c-header" data-component="header"><div class="l-container c-header__inner">'
            f'<a class="c-header__logo" href="@home"><img src="{{{{root}}}}assets/img/brand/ccc-logo-colour.png" alt="Cairns Convention Centre home" width="600" height="272"></a>'
            f'<button class="c-header__burger" aria-expanded="false" aria-controls="site-nav">{icon("menu")}Menu</button>'
            f'<nav class="c-nav" id="site-nav" aria-label="Main"><ul class="c-nav__list">{"".join(items)}</ul>'
            f'<div class="c-nav__mobile-actions">{btn("Contact", "@contact", "primary")}{btn("Virtual tour", "@plan/virtual-tour", "outline", arrow=False)}</div></nav>'
            f'<div class="c-header__actions"><div class="c-header__icons">{icons}</div>{btn("Contact", "@contact", "teal", size="sm")}</div>'
            f'</div></header>')

def breadcrumb(crumbs):
    """crumbs: list of (label, id). Last item is the current page."""
    lis = []
    for i, (label, pid) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            lis.append(f'<li aria-current="page">{label}</li>')
        else:
            lis.append(f'<li><a href="@{pid}">{label}</a></li>')
    return f'<nav class="c-breadcrumb" data-component="breadcrumb" aria-label="Breadcrumb"><ol class="l-container">{"".join(lis)}</ol></nav>'

SOCIAL_ICONS = {
    'Facebook': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.33-.04-1.56-.14-2.86-.14C11.93 2 10 3.66 10 6.7v2.8H7v4h3V22h4z"/></svg>',
    'Instagram': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
    'LinkedIn': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.94 5a2 2 0 1 1-4-.002 2 2 0 0 1 4 .002zM7 8.48H3V21h4zm6.32 0H9.34V21h3.94v-6.57c0-3.66 4.77-4 4.77 0V21H22v-7.93c0-6.17-7.06-5.94-8.72-2.91z"/></svg>',
    'YouTube': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.54 6.5C22 8.28 22 12 22 12s0 3.72-.46 5.5a2.78 2.78 0 0 1-1.94 2.02C17.9 20 12 20 12 20s-5.89 0-7.6-.48a2.78 2.78 0 0 1-1.94-2.02C2 15.72 2 12 2 12s0-3.72.46-5.5A2.78 2.78 0 0 1 4.4 4.48C6.1 4 12 4 12 4s5.9 0 7.6.48a2.78 2.78 0 0 1 1.94 2.02zM10 15.5l6-3.5-6-3.5z"/></svg>',
}

def footer():
    brand = '{{root}}assets/img/brand/'
    logos1 = (f'<img src="{brand}qld-government-white.png" alt="Queensland Government" width="192" height="240">'
              f'<img class="is-wide" src="{brand}legends-global-white.png" alt="Legends Global" width="856" height="248">')
    logos2 = ''.join(f'<img src="{brand}{f}.png" alt="{a}" height="54">' for f, a in [
        ('aipc-gold', 'AIPC Quality Standards Gold'), ('hidden-disabilities-sunflower', 'Hidden Disabilities Sunflower'),
        ('accessibility', 'Accessible venue'), ('quality-tourism', 'Quality Tourism Accredited Business'),
        ('australian-tourism-awards', 'Australian Tourism Awards 2025 Silver')])
    ack = ('<section class="c-ack c-ack--band" data-component="ack">'
           '<div class="l-container"><div class="c-ack__body"><h2>Acknowledgement of Country</h2>'
           '<p>We acknowledge the Gimuy Walubarra Yidinji and Yirrganydji peoples as the Traditional Custodians of the land on which the Cairns Convention Centre stands. '
           'We pay our respects to Elders past and present, and to the future leaders of these communities. We extend that respect to all First Nations peoples who visit our Centre.</p></div></div></section>')
    col = lambda ids: '<ul class="c-footer__links">' + ''.join(f'<li><a href="@{i}">{l}</a></li>' for l, i in ids) + '</ul>'
    foot = ('<footer class="c-footer" data-component="footer"><div class="l-container"><div class="c-footer__grid">'
            f'<div><a class="c-footer__logo" href="@home"><img src="{brand}ccc-logo-white-on-navy.png" alt="Cairns Convention Centre" width="490" height="224"></a>'
            '<address>Cairns Convention Centre<br>Cnr Wharf &amp; Sheridan Streets<br>Cairns QLD 4870<br><a class="c-footer__phone" href="tel:+61740424200">' + ICONS['phone'] + '(07) 4042 4200</a></address>'
            f'<div class="c-footer__label">Newsletter</div>{btn("Subscribe", "@news-media/newsletters", "primary", arrow=False, size="sm")}'
            f'<div class="c-footer__gov"><span class="c-footer__gov-logos">{logos1}</span><p>Cairns Convention Centre is a Queensland Government initiative proudly managed by Legends Global.</p></div>'
            '</div>'
            + col([('Plan', 'plan'), ('Visit', 'visit'), ('About', 'about'), ("What's On", 'whats-on'), ('Careers', 'about/careers')])
            + '<div>' + col([('News &amp; Media', 'news-media'), ('Accessibility', 'visit/accessibility'), ('Car Parking', 'visit/car-park'), ('Taipans', '#taipans'), ('Contact', 'contact')])
            + f'<div class="c-footer__badges">{logos2}</div></div>'
            + '</div><div class="c-footer__connect"><div class="c-footer__label">Connect with us</div><div class="c-footer__social">'
            + ''.join(f'<a href="#" aria-label="{n}">{SOCIAL_ICONS[n]}</a>' for n in ('Facebook', 'Instagram', 'LinkedIn', 'YouTube')) + '</div></div>'
            + '<div class="c-footer__legal"><span>&copy; 2026 Cairns Convention Centre. All rights reserved. Managed by Legends Global.</span>'
            '<ul><li><a href="#">Privacy policy</a></li><li><a href="#">Sitemap</a></li></ul></div>'
            '</div></footer>')
    return ack + foot

# --------------------------------------------------------------------------
# Heroes
# --------------------------------------------------------------------------
def hero(title, intro=None, img_=None, label=None, btns=None, stats_=None, tall=False, alt=None, full=True, glass=None):
    """full: edge-to-edge photo with the copy aligned to the page container.
    glass: [(number, label)] shown as counting glass tiles at the bottom of the hero (Why Cairns treatment)."""
    stats_html = ''
    if stats_:
        stats_html = '<div class="c-hero__stats">' + _stats_inner(stats_, 'bar') + '</div>'
    cls = ('c-hero--full ' if full else '') + ('c-hero--stats ' if stats_ else '') + ('c-hero--glass ' if glass else '') + ('c-hero--tall' if tall else '')
    content = (f'<div class="c-hero__content"><h1 class="c-hero__title">{t(title)}</h1>'
               f'{("<p class=" + chr(34) + "c-hero__intro" + chr(34) + ">" + t(intro) + "</p>") if intro else ""}'
               f'{buttons(btns)}</div>')
    if full:
        content = f'<div class="l-container">{content}</div>'
    glass_html = ((f'<div class="c-hero__glass"><div class="l-container"><div class="c-hero-layered__stats-grid" style="--cols:{len(glass)}">'
                   + ''.join(f'<div class="c-hero-statement__stat"><b data-count>{t(n)}</b><span>{t(l)}</span></div>' for n, l in glass)
                   + '</div></div></div>') if glass else '')
    inner = (f'<div class="c-hero__card">{img(img_, alt, "c-hero__bg", eager=True) if img_ else ""}'
             f'{content}{glass_html}</div>{stats_html}')
    return section('hero', inner, cls=cls.strip(), variant='stats' if stats_ else None, container=not full)

def hero_home(eyebrow, title, img_, btns):
    eyebrow_html = f'<span class="c-hero-home__eyebrow">{eyebrow}</span>' if eyebrow else ''
    inner = (f'{img(img_, None, "c-hero-home__bg", eager=True)}'
             f'<div class="l-container">{eyebrow_html}<h1 class="c-hero-home__title">{t(title)}</h1>'
             f'{buttons(btns, ("light", "outline-light"))}</div>'
             f'<button class="c-hero-home__play" aria-label="Play the Cairns Convention Centre video">{icon("play")}</button>'
             f'<div class="c-hero-home__controls"><div class="l-container">{icon("pause")}<span>0:00 / 1:20</span><span class="c-hero-home__bar"></span>'
             f'<span style="margin-left:auto;display:flex;gap:18px">{icon("volume")}{icon("cc")}{icon("full")}</span></div></div>')
    return section('hero-home', inner, container=False)

def page_title(title, intro=None, label=None, btns=None, h1=True):
    tag = 'h1' if h1 else 'h2'
    inner = (f'{pill_label(label)}<{tag}>{t(title)}</{tag}>'
             f'{("<p class=" + chr(34) + "c-page-title__intro" + chr(34) + ">" + t(intro) + "</p>") if intro else ""}'
             f'{buttons(btns, ("primary", "outline")) if btns else ""}')
    return section('page-title', inner)

def jump_pills(items, active=0):
    """items: list of labels (anchor made from label) or (label, href)."""
    out = []
    for i, it in enumerate(items):
        lab, href = (it, '#' + slug(it)) if isinstance(it, str) else it
        out.append(f'<a class="c-pill{" is-active" if i == active else ""}" href="{href}">{t(lab)}</a>')
    return section('jump-pills', f'<nav class="c-pills" aria-label="On this page">{"".join(out)}</nav>', label='On this page')

def section_head(title, intro=None, link_=None, label=None, id=None):
    return section('section-head', head(title, intro, link_, label, id=id), id=None)

def video_frame(vtitle, poster, length='2:30', youtube=None):
    """Just the video player (no section/heading), for placing beside text."""
    if youtube:
        return (f'<div class="c-video__frame c-video__frame--yt" data-yt="{attr(youtube)}" data-yt-title="{attr(vtitle)}">{img(poster)}<span class="c-video__title">{t(vtitle)}</span>'
                f'<button class="c-video__play" type="button" aria-label="Play video: {attr(vtitle)}">{icon("play")}</button></div>')
    return (f'<div class="c-video__frame">{img(poster)}<span class="c-video__title">{t(vtitle)}</span>'
            f'<button class="c-video__play" aria-label="Play video: {attr(vtitle)}">{icon("play")}</button>'
            f'<div class="c-video__bar"><span>0:00 / {length}</span><span>Full screen</span></div></div>')

def intro_split(title, body, variant='', label=None, h='h2', media=None):
    """media: optional html (e.g. video_frame(...)) shown beside the heading and text."""
    paras = body if isinstance(body, list) else [body]
    lb = pill_label(label) if label else ''
    if media:
        inner = (f'<div class="c-intro-split__grid c-intro-split__grid--media"><div>{lb}<{h} class="c-intro-split__title">{t(title)}</{h}>'
                 f'<div class="c-intro-split__body">{"".join("<p>" + t(p) + "</p>" for p in paras)}</div></div>'
                 f'<div class="c-intro-split__media c-video">{media}</div></div>')
        return section('intro-split', inner, cls=' '.join('c-intro-split--' + v for v in variant.split()) if variant else '')
    inner = (f'<div class="c-intro-split__grid"><div>{lb}<{h} class="c-intro-split__title">{t(title)}</{h}></div>'
             f'<div class="c-intro-split__body">{"".join("<p>" + t(p) + "</p>" for p in paras)}</div></div>')
    return section('intro-split', inner, cls=' '.join('c-intro-split--' + v for v in variant.split()) if variant else '')

def prose(html_, title=None, cols=False, id=None, aside=None, aside_title='At a glance'):
    tt = f'<h2>{t(title)}</h2>' if title else ''
    if isinstance(html_, list): html_ = ''.join('<p>' + p + '</p>' for p in html_)
    body = f'<div class="c-prose{" c-prose--cols" if cols else ""}">{t(html_)}</div>'
    if aside:
        dl = ''.join(f'<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>' for a, b in aside)
        body = f'<div class="c-prose__grid">{body}<aside class="c-glance"><h3>{t(aside_title)}</h3><dl>{dl}</dl></aside></div>'
    return section('prose', (f'<h2 style="margin-bottom:16px">{t(title)}</h2>' if title else '') + body, id=id)

# --------------------------------------------------------------------------
# Cards
# --------------------------------------------------------------------------
def card(it, variant=''):
    """it: dict(img, alt, badge, label, meta, title, text, link=(label, href), links=[...], chips=[...], href, type, cta)"""
    v = it.get('variant', variant)
    if it.get('help'):
        return (f'<article class="c-card c-card--help"><div class="c-card__body"><h3 class="c-card__title">{t(it["title"])}</h3>'
                f'<p class="c-card__text">{t(it.get("text", ""))}</p>{btn(it["link"][0], it["link"][1], "dark")}</div></article>')
    classes = 'c-card' + ''.join(' c-card--' + x for x in v.split() if x)
    media = ''
    if it.get('img') and 'soft' not in v and 'plain' not in v:
        badge = f'<span class="c-badge">{t(it["badge"])}</span>' if it.get('badge') and 'overlay' not in v else ''
        typ = f'<span class="c-card__type">{it["type"]}</span>' if it.get('type') else ''
        media = f'<div class="c-card__media">{badge}{typ}{img(it["img"], it.get("alt"))}</div>'
    label = pill_label(it.get('label') or (it.get('badge') if 'overlay' in v else None))
    meta = f'<div class="c-card__meta">{t(it["meta"])}</div>' if it.get('meta') else ''
    title = it.get('title', '')
    if 'feature' in v and it.get('link'):
        title_html = f'<h3 class="c-card__title"><a href="{attr(it["link"][1])}">{t(title)}</a>{A}</h3>'
    else:
        title_html = f'<h3 class="c-card__title">{t(title)}</h3>' if title else ''
    text = f'<p class="c-card__text">{t(it["text"])}</p>' if it.get('text') else ''
    chips = ('<div class="c-card__chips">' + ''.join(f'<span class="c-chip">{t(c)}</span>' for c in it['chips']) + '</div>') if it.get('chips') else ''
    if it.get('bullets'): chips += '<ul class="c-bullets">' + ''.join(f'<li>{t(b)}</li>' for b in it['bullets']) + '</ul>'
    if it.get('price'): chips += f'<div class="c-card__price">{t(it["price"])}</div>'
    if it.get('num'): label = f'<span class="c-numbered__n">{it["num"]}</span>' + label
    links = it.get('links') or ([it['link']] if it.get('link') and 'feature' not in v else [])
    foot = ''
    if links or it.get('btn'):
        parts = []
        for l in links:
            parts.append(link(l[0], l[1], arrow=(l[2] if len(l) > 2 else 'arrow')))
        if it.get('btn'): parts.append(btn(it['btn'][0], it['btn'][1], it['btn'][2] if len(it['btn']) > 2 else 'dark', size='sm'))
        foot = f'<div class="c-card__footer">{"".join(parts)}</div>'
    cats = f' data-filter-item data-cats="{attr(it["cats"])}"' if it.get('cats') else ''
    return f'<article class="{classes}"{cats}>{media}<div class="c-card__body">{label}{meta}{title_html}{text}{chips}{foot}</div></article>'

def cards(items, cols=3, title=None, intro=None, link_=None, variant='', label=None, id=None, after='', tinted=False, grid_id=None, before='', keep2=False):
    gid = f' id="{grid_id}"' if grid_id else ''
    k2 = ' l-grid--keep2' if keep2 else ''
    grid = f'<div class="l-grid l-grid--{cols}{k2}"{gid}>' + ''.join(card(it, variant) for it in items) + '</div>'
    return section('cards', head(title, intro, link_, label, id=id) + before + grid + after,
                   cls={'teal': 'is-teal', 'navy': 'is-navy'}.get(tinted, 'is-tinted') if tinted else '', variant=variant or None)

def docs(items, title=None, intro=None, cols=1, id=None, link_=None, tint=False):
    rows = []
    for d in items:
        typ = d.get('type', 'PDF')
        act = d.get('action', 'Download')
        rows.append(f'<a class="c-doc{" c-doc--tint" if tint else ""}" href="{attr(d.get("href", "#"))}"><span class="c-doc__icon">{typ}</span>'
                    f'<span><span class="c-doc__title">{t(d["title"])}</span><br><span class="c-doc__meta">{t(d.get("meta", ""))}</span></span>'
                    f'<span class="c-doc__action c-link-arrow">{act}{A}</span></a>')
    return section('docs', head(title, intro, link_, id=id) + f'<div class="c-docs__list" style="--cols:{cols}">{"".join(rows)}</div>')

def _split_body(title, text=None, label=None, sub=None, bullets_=None, numbered=None, btns=None, chips=None, extra='', h='h2', btn_styles=('primary', 'link')):
    paras = text if isinstance(text, list) else ([text] if text else [])
    b = ''
    if bullets_: b = '<ul class="c-bullets">' + ''.join(f'<li>{t(x)}</li>' for x in bullets_) + '</ul>'
    n = ''
    if numbered:
        n = '<ol class="c-numbered">' + ''.join(
            f'<li><span class="c-numbered__n">{i + 1}</span><div><strong>{t(x[0])}</strong><p>{t(x[1])}</p>{(link(*x[2], cls="c-link-arrow--accent") if len(x) > 2 else "")}</div></li>'
            for i, x in enumerate(numbered)) + '</ol>'
    ch = ('<div class="c-chips-row">' + ''.join(f'<span class="c-chip">{t(c)}</span>' for c in chips) + '</div>') if chips else ''
    return (f'{pill_label(label)}<{h}>{t(title)}</{h}>{("<p class=" + chr(34) + "c-split__sub" + chr(34) + ">" + t(sub) + "</p>") if sub else ""}'
            f'{"".join("<p>" + t(p) + "</p>" for p in paras)}{b}{n}{ch}{extra}{buttons(btns, btn_styles) if btns else ""}')

def split(title, text=None, img_=None, label=None, sub=None, bullets=None, numbered=None, btns=None, reverse=False, tone='', chips=None, alt=None, extra='', id=None, h='h2', pre='', badge=None):
    mods = ' '.join(['c-split--reverse' if reverse else ''] + ['c-split--' + x for x in tone.split() if x]).strip()
    body = pre + _split_body(title, text, label, sub, bullets, numbered, btns, chips, extra, h, ('primary', 'link'))
    bd = f'<span class="c-badge" style="top:auto;bottom:14px">{t(badge)}</span>' if badge else ''
    inner = f'<div class="c-split__card"><div class="c-split__media">{img(img_ or "ph:Photo", alt)}{bd}</div><div class="c-split__body">{body}</div></div>'
    return section('split', inner, cls=mods, id=id, variant=tone or None)

def cta_band(title, text=None, img_=None, label=None, btns=None, reverse=False, chips=None, stats_=None, alt=None, id=None, extra_html=''):
    extra = extra_html
    if stats_:
        extra += '<div class="c-cta-band__stats">' + ''.join(f'<div><strong>{t(a)}</strong><span>{t(b)}</span></div>' for a, b in stats_) + '</div>'
    body = _split_body(title, text, label, None, None, None, None, chips, extra, 'h2')
    if btns: body += buttons(btns, ('primary', 'link-light'))
    media = '' if img_ is False else f'<div class="c-split__media">{img(img_ or "ph:Photo", alt)}</div>'
    inner = f'<div class="c-split__card{" c-split__card--solo" if img_ is False else ""}">{media}<div class="c-split__body">{body}</div></div>'
    return section('cta-band', inner, cls='c-split' + (' c-split--reverse' if reverse else ''), id=id)

def band(title, text=None, btns=None):
    inner = (f'<div class="c-band__inner"><div><h2>{t(title)}</h2>{("<p>" + t(text) + "</p>") if text else ""}</div>'
             f'{buttons(btns, ("primary", "link-light")) if btns else ""}</div>')
    return section('band', inner)

def tip_band(title, text=None, btns=None, tint=False, id=None, checks=None, icon_=None):
    if checks:
        ic = f'<span class="c-round-icon" aria-hidden="true">{icon_}</span>' if icon_ else ''
        inner = (f'<div class="c-tip-band__box c-tip-band__box--checks">{ic}<div><h2>{t(title)}</h2>{("<p>" + t(text) + "</p>") if text else ""}<div style="margin-top:14px">{buttons(btns, ("dark", "link")) if btns else ""}</div></div>'
                 f'<div class="c-tip-band__checks">{checklist(checks)}</div></div>')
        return section('tip-band', inner, cls='c-tip-band--tint' if tint else '', id=id)
    inner = (f'<div class="c-tip-band__box"><div><h2>{t(title)}</h2>{("<p>" + t(text) + "</p>") if text else ""}</div>'
             f'<div class="c-tip-band__actions">{buttons(btns, ("dark", "link")) if btns else ""}</div></div>')
    return section('tip-band', inner, cls='c-tip-band--tint' if tint else '', id=id)

def newsletter(title='Stay up to date', text='Business event news and updates in your inbox.', label='Sign me up'):
    inner = (f'<div class="c-newsletter__box"><div><h2>{t(title)}</h2><p>{t(text)}</p></div>'
             f'{btn(label, "@news-media/newsletters", "dark")}</div>')
    return section('newsletter', inner)

def steps(items, title=None, intro=None, id=None):
    """items: (title, text, meta?)"""
    rows = ''.join(
        f'<li class="c-steps__row"><span class="c-steps__num">{i + 1:02d}</span><h3 class="c-steps__title">{t(it[0])}</h3>'
        f'<div class="c-steps__text"><p>{t(it[1])}</p>{("<div class=" + chr(34) + "c-steps__meta" + chr(34) + ">" + t(it[2]) + "</div>") if len(it) > 2 and it[2] else ""}</div></li>'
        for i, it in enumerate(items))
    return section('steps', head(title, intro, id=id) + f'<ol class="c-steps__list">{rows}</ol>')

def _stats_inner(items, variant='tiles', cols=None):
    cols = cols or len(items)
    cells = ''.join(f'<div class="c-stat"><span class="c-stat__num">{t(n)}</span><span class="c-stat__label">{t(l)}</span></div>' for n, l in items)
    return f'<div class="c-stats c-stats--{variant}"><div class="c-stats__grid" style="--cols:{cols}">{cells}</div></div>'

def stats(items, variant='tiles', cols=None, title=None, intro=None, id=None):
    return section('stats', head(title, intro, id=id) + _stats_inner(items, variant, cols), variant=variant)

def video(vtitle, poster, title=None, intro=None, caption=None, chapters=None, length='2:30', id=None, link_=None, youtube=None):
    if youtube:
        # Real YouTube video: photo cover + play button; site.js swaps in the privacy-enhanced player on click
        frame = (f'<div class="c-video__frame c-video__frame--yt" data-yt="{attr(youtube)}" data-yt-title="{attr(vtitle)}">{img(poster)}<span class="c-video__title">{t(vtitle)}</span>'
                 f'<button class="c-video__play" type="button" aria-label="Play video: {attr(vtitle)}">{icon("play")}</button></div>')
        return section('video', head(title, intro, link_, id=id) + frame)
    ch = ''
    if chapters:
        ch = '<div class="c-pills">' + ''.join(f'<button class="c-pill{" is-active" if i == 0 else ""}" type="button">{t(a)} <small>{b}</small></button>' for i, (a, b) in enumerate(chapters)) + '</div>'
    frame = (f'<div class="c-video__frame">{img(poster)}<span class="c-video__title">{t(vtitle)}</span>'
             f'<button class="c-video__play" aria-label="Play video: {attr(vtitle)}">{icon("play")}</button>'
             f'<div class="c-video__bar"><span>0:00 / {length}</span><span>Full screen</span></div></div>')
    cap = f'<p class="c-note" data-note>{t(caption)}</p>' if caption else ''
    return section('video', head(title, intro, link_, id=id) + frame + cap + ch)

def tour_banner(title, text=None, img_='trinity-lounge', label='360° tour', btn_=('Launch the tour', '@plan/virtual-tour'), play=True, title_above=None, intro_above=None, id=None, compact=False):
    pl = f'<span class="c-video__play" aria-hidden="true">{icon("play")}</span>' if play else ''
    inner = (head(title_above, intro_above, id=id) +
             f'<div class="c-tour-banner__box">{img(img_)}{pl}<div class="c-tour-banner__content"><div>{pill_label(label, "light")}<h2>{t(title)}</h2>'
             f'{("<p>" + t(text) + "</p>") if text else ""}</div>{btn(btn_[0], btn_[1], "primary") if btn_ else ""}</div></div>')
    return section('tour-banner', inner, cls='c-tour-banner--compact' if compact else '')

def quote(text, cite=None, link_=None, tint=False, big=False):
    inner = (f'<figure class="c-quote__box"><span class="c-quote__mark" aria-hidden="true">&ldquo;</span><div><blockquote>{t(text)}</blockquote>'
             f'{("<figcaption>" + t(cite) + "</figcaption>") if cite else ""}{link(*link_) if link_ else ""}</div></figure>')
    return section('quote', inner, cls=' '.join(x for x in ('c-quote--tint' if tint else '', 'c-quote--big' if big else '') if x))

def faq(items, title='Frequently asked questions', intro=None, id=None, white=False, label=None, lines=True):
    rows = ''.join(f'<details><summary>{t(q)}</summary><div class="c-faq__answer"><p>{t(a)}</p></div></details>' for i, (q, a) in enumerate(items))
    return section('faq', head(title, intro, label=label, id=id) + f'<div class="c-faq__list">{rows}</div>', cls=' '.join(x for x in ('c-faq--white' if white else '', 'c-faq--lines' if lines else '') if x))

def _cell(v):
    if v == 'y': return '<span class="c-dot" role="img" aria-label="Available"></span>'
    if v == 'o': return '<span class="c-dot c-dot--open" role="img" aria-label="To confirm"></span>'
    if v == '-': return '<span aria-label="Not available">&ndash;</span>'
    return t(v)

def table(headings, rows, title=None, intro=None, legend=False, id=None, caption=None, left=False):
    th = ''.join(f'<th scope="col">{t(h)}</th>' for h in headings)
    trs = ''.join('<tr>' + ''.join((f'<th scope="row">{t(c)}</th>' if j == 0 else f'<td>{_cell(c)}</td>') for j, c in enumerate(r)) + '</tr>' for r in rows)
    lg = ('<div class="c-table__legend"><span><span class="c-dot"></span>Available</span><span><span class="c-dot c-dot--open"></span>To confirm</span></div>') if legend else ''
    cap = f'<caption class="u-sr">{t(caption or title or "")}</caption>'
    return section('table', head(title, intro, id=id) + f'<div class="c-table__wrap"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>{lg}', cls='c-table--left' if left else '')

def gallery(items, title='Gallery', intro=None, more=None, id=None):
    """items: list of img names (or ph:) / (img, caption). more: (label, href) for the last tile."""
    cells = []
    for i, it in enumerate(items):
        name, cap = (it, None) if isinstance(it, str) else it
        cells.append(f'<figure class="c-gallery__item" style="margin:0">{img(name)}{("<figcaption class=" + chr(34) + "c-gallery__caption" + chr(34) + ">" + t(cap) + "</figcaption>") if cap else ""}</figure>')
    if more: cells.append(f'<a class="c-gallery__item c-gallery__more" href="{more[1]}">{t(more[0])}</a>')
    return section('gallery', head(title, intro, id=id) + f'<div class="c-gallery__grid">{"".join(cells)}</div>')

def tiles(items, title=None, intro=None, active=None, cols=7, id=None):
    out = ''.join(f'<a class="c-tile{" is-active" if label == active else ""}" href="{href}">{img(im)}<span>{t(label)}</span></a>' for label, im, href in items)
    return section('tiles', head(title, intro, id=id) + f'<div class="c-tiles__row" style="--cols:{cols}">{out}</div>')

def logos(names, title=None, intro=None, cols=5, id=None, link_=None):
    out = ''.join(f'<div class="c-logo">{t(n)}</div>' for n in names)
    return section('logos', head(title, intro, link_, id=id) + f'<div class="c-logos__grid" style="--cols:{cols}">{out}</div>')

def list_feature(rows, card_html, title=None, intro=None, id=None, label=None, editorial=False):
    """rows: list of (title, href) or (title, href, text)."""
    lis = ''
    for i, r in enumerate(rows):
        txt = f'<span class="c-rowlist__text">{t(r[2])}</span>' if len(r) > 2 else ''
        lis += f'<li><a href="{r[1]}"><span class="c-rowlist__n">{i + 1:02d}</span><span>{t(r[0])}</span>{A if editorial else icon("right")}{txt}</a></li>'
    hd = head_split(title, intro, label, id) if editorial else head(title, intro, id=id)
    return section('list-feature', hd + f'<div class="c-list-feature__grid"><ol class="c-rowlist">{lis}</ol>{card_html}</div>', cls='c-list-feature--editorial' if editorial else '', variant='editorial' if editorial else None)

def feature_card(title, text=None, label=None, stats_=None, btn_=None, img_=None):
    st = ''
    if stats_:
        st = '<div class="c-cta-band__stats">' + ''.join(f'<div><strong>{t(a)}</strong><span>{t(b)}</span></div>' for a, b in stats_) + '</div>'
    if img_:
        kick = f'<span class="c-feature-card__kicker">{t(label)}</span>' if label else ''
        return (f'<div class="c-feature-card c-feature-card--photo"><div class="c-feature-card__media">{img(img_)}</div><div class="c-feature-card__body">{kick}<h3>{t(title)}</h3>'
                f'{("<p>" + t(text) + "</p>") if text else ""}{st}{btn(btn_[0], btn_[1], "light", size="sm") if btn_ else ""}</div></div>')
    return (f'<div class="c-feature-card">{pill_label(label)}<h3>{t(title)}</h3>{("<p>" + t(text) + "</p>") if text else ""}{st}'
            f'{btn(btn_[0], btn_[1], "light", size="sm") if btn_ else ""}</div>')

def bento(items, feature, title='News &amp; Media', link_=('View all news', '@news-media'), note_=None):
    f = feature
    feat = (f'<article class="c-card c-card--navy"><div class="c-card__media">{pill_label(f.get("badge"), "light").replace("c-pill-label", "c-badge c-pill-label") if False else ("<span class=" + chr(34) + "c-badge" + chr(34) + ">" + t(f["badge"]) + "</span>")}{img(f["img"])}'
            f'</div>'
            f'<div class="c-card__body"><h3 class="c-card__title">{t(f["title"])}</h3>'
            f'{("<p class=" + chr(34) + "c-card__caption" + chr(34) + ">" + t(f["credit"]) + "</p>") if f.get("credit") else ""}{("<p class=" + chr(34) + "c-card__text" + chr(34) + ">" + t(f["text"]) + "</p>") if f.get("text") else ""}{btn(f["link"][0], f["link"][1], "light")}</div></article>')
    grid = '<div class="c-bento__grid">' + ''.join(card(it) for it in items) + feat + '</div>'
    return section('bento', head(title, None, link_) + grid + (f'<p class="c-note" data-note>{t(note_)}</p>' if note_ else ''))

# --------------------------------------------------------------------------
# Events
# --------------------------------------------------------------------------
def calendar(month='January 2027', start_offset=3, days=31, events=(), status=None, prev_days=(28, 29, 30, 31)):
    dows = ''.join(f'<span class="c-calendar__dow">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'])
    cells = ''.join(f'<span class="c-calendar__day is-out">{d}</span>' for d in prev_days[:start_offset + 1])
    cells += ''.join(f'<span class="c-calendar__day{" has-event" if d in events else ""}">{d}</span>' for d in range(1, days + 1))
    st = f'<div class="c-calendar__status">{t(status)}</div>' if status else ''
    return (f'<div class="c-calendar"><div class="c-calendar__head"><h3>{month}</h3><div class="c-calendar__nav"><span>{icon("left")}</span><span class="is-next">{icon("right")}</span></div></div>'
            f'<div class="c-calendar__grid">{dows}{cells}</div>{st}</div>')

def whats_on_home(events_):
    rows = ''.join(f'<a class="c-event-row" href="{e.get("href", "@whats-on/event-show")}"' + (f' data-filter-item data-cats="{attr(e["cats"])}"' if e.get('cats') else '') + f'><span class="c-event-row__img">{img(e["img"])}</span><span><span class="c-event-row__date">{t(e["date"])}</span><br>'
                   f'<span class="c-event-row__title">{t(e["title"])}</span><br>{link(e.get("cta", "Get tickets"), "#") .replace("<a ", "<span ").replace("</a>", "</span>").replace(" href=" + chr(34) + "#" + chr(34), "")}</span></a>' for e in events_)
    pills = [('all', 'All events'), ('concerts', 'Concerts'), ('live', 'Live Events'), ('family', 'Kids and Family'),
             ('conferences', 'Conferences and Conventions'), ('exhibitions', 'Exhibitions'), ('nbl', 'NBL')]
    pill_html = ''.join(f'<button class="c-pill" aria-pressed="{"true" if v == "all" else "false"}" data-value="{v}" type="button">{l}</button>' for v, l in pills)
    inner = (f'<div class="c-section-head"><div><h2>What\'s On</h2></div></div>'
             f'<div class="c-whats-on-home__top"><div class="c-pills" data-filter="home-events">{pill_html}</div></div>'
             f'<div class="c-whats-on-home__grid"><div class="c-whats-on-home__cal">{calendar(status="No events in January &middot; Next: February")}</div>'
             f'<h3 class="c-whats-on-home__eyebrow">Coming up next</h3>'
             f'<div class="c-whats-on-home__list" id="home-events">{rows}'
             f'<p class="c-whats-on-home__empty" data-filter-empty hidden>No events in this category yet. Check back soon or view all events.</p></div>'
             f'<div class="c-whats-on-home__signup"><span class="c-round-icon">{icon("mail")}</span><div class="c-whats-on-home__signup-text"><strong>Never miss a show</strong>Get What\'s On updates in your inbox</div>'
             f'{btn("Subscribe", "@news-media/newsletters", "primary", arrow=False)}</div>'
             f'<div class="c-whats-on-home__more">{link("View all events", "@whats-on")}</div></div>'
             f'<p class="c-note" data-note>Illustrative layout: dates are placeholders until the event calendar is confirmed.</p>')
    return section('whats-on-home', inner)

def event_card(e):
    cats = f' data-filter-item data-cats="{attr(e.get("cats", ""))}"'
    day, mon = e.get('badge', ('', ''))
    badge = f'<span class="c-date-badge"><strong>{day}</strong>{mon}</span>' if day else ''
    feat = '<span class="c-event-card__flag">Featured</span>' if e.get('featured') else ''
    tags = ''.join(f'<span class="c-chip{" c-chip--accent" if tg == "New" else ""}">{t(tg)}</span>' for tg in e.get('tags', []))
    cta = btn(e.get('cta', 'Buy tickets'), e.get('href', '#'), 'primary', arrow=False, size='sm') if e.get('cta', 'Buy tickets') == 'Buy tickets' else btn(e['cta'], e.get('href', '@whats-on/event-conference'), 'outline', arrow=False, size='sm')
    return (f'<article class="c-event-card"{cats}><div class="c-event-card__poster">{badge}{feat}{img(e["img"])}</div><div class="c-event-card__body">'
            f'<div class="c-card__chips">{tags}</div><h3 class="c-event-card__title"><a href="{attr(e.get("detail", e.get("href", "#")))}">{t(e["title"])}</a></h3>'
            f'<span class="c-event-card__venue">{t(e["date"])}</span><div class="c-event-card__actions">{cta}</div></div></article>')

def events(items, filters, cal_html='', title='Upcoming events', id='event-list', more='Load more events'):
    pills = ''.join(f'<button class="c-pill" type="button" data-value="{v}" aria-pressed="{"true" if i == 0 else "false"}">{t(l)}</button>' for i, (l, v) in enumerate(filters))
    views = (f'<div class="c-toolbar__views" data-views="{id}" role="group" aria-label="View">'
             f'<button type="button" data-view="grid" aria-pressed="true">Grid</button>'
             f'<button type="button" data-view="list" aria-pressed="false">List</button>'
             f'<button type="button" data-view="calendar" aria-pressed="false">Calendar</button></div>')
    srch = f'<label class="c-search">{icon("search")}<span class="u-sr">Search events</span><input type="search" placeholder="Search events"></label>'
    toolbar = f'<div class="c-toolbar"><div class="c-toolbar__filters c-pills" data-filter="{id}-grid">{pills}</div>{srch}</div>'
    head_ = f'<div class="c-section-head" style="align-items:center"><div><h2>{t(title)} <small class="c-count">{len(items)} events</small></h2></div>{views}</div>'
    grid = f'<div data-view-panel="cards"><div class="l-grid l-grid--4 c-events__grid" id="{id}-grid">' + ''.join(event_card(e) for e in items) + '</div>'
    if more:
        grid += f'<div style="text-align:center;margin-top:28px">{btn(more, "#", "outline", arrow=False, size="lg")}</div>'
    else:  # scroll to load: whats-on.js reveals more cards as this marker scrolls into view
        grid += f'<div class="c-events__more" data-load-more="{id}-grid" aria-live="polite"></div>'
    grid += '</div>'
    cal = f'<div data-view-panel="calendar" hidden>{cal_html}</div>'
    return section('events', toolbar + head_ + f'<div class="c-events" id="{id}" data-view="grid">{grid}{cal}</div>')

# --------------------------------------------------------------------------
# Enquiry and forms
# --------------------------------------------------------------------------
ENQ_LINKS = [('Explore planning resources', '@plan/planner-resources'), ('Take the virtual tour', '@plan/virtual-tour'), ('Find funding support', '@plan/event-funding')]

def enquiry(links=None, title='Bring your<br>event to Cairns.', text="Tell us about your event and we'll be in touch to assist you with your enquiry.", uid='enq', bg='esplanade-lagoon-sunset'):
    links = links or ENQ_LINKS
    ll = '<ul class="c-linklist c-linklist--light">' + ''.join(f'<li><a href="{h}">{t(l)}{A}</a></li>' for l, h in links) + '</ul>'
    form = (f'<form class="c-form-card" data-demo aria-labelledby="{uid}-title"><h3 id="{uid}-title">Start your enquiry</h3>'
            f'<div class="c-field"><label for="{uid}-type">Event type <span aria-hidden="true">*</span></label><select id="{uid}-type" required><option value="" disabled selected>Select an event type</option><option>Conventions and conferences</option><option>Exhibitions</option><option>Meetings and seminars</option><option>Functions and gala dinners</option><option>Concerts and entertainment</option><option>Christmas functions</option><option>Something else</option></select></div>'
            f'<button class="c-btn c-btn--dark c-btn--block c-btn--lg" type="submit" style="margin-top:14px">Enquire now{A}</button></form>')
    inner = (f'{img(bg, "", "c-enquiry__bg")}'
             f'<div class="l-container"><div class="c-enquiry__grid"><div><h2 class="c-enquiry__title">{title}</h2>'
             f'<p class="c-enquiry__text">{t(text)}</p>{ll}</div>{form}</div>'
             '</div>')
    return section('enquiry', inner, container=False)

def form(fields_html, aside_html='', title=None, intro=None, steps_=None, submit='Send enquiry', id=None, aside_first=False):
    st = ''
    if steps_:
        st = '<div class="c-form-steps">' + ''.join(f'<span class="{"is-active" if i == 0 else ""}">{i + 1}. {t(s)}</span>' for i, s in enumerate(steps_)) + '</div>'
    f = (f'<form class="c-form-card" data-demo>{st}{fields_html}<button class="c-btn c-btn--primary c-btn--lg" type="submit">{submit}{A}</button>'
         f'<p class="c-form-card__fine" style="text-align:left">By sending this form you agree to our <a href="#">privacy policy</a>. <span class="tbc">[Confirm where submissions go: CRM or sales inbox.]</span></p></form>')
    if aside_first:
        return section('form', head(title, intro, id=id) + f'<div class="c-form-layout c-form-layout--aside-first"><div class="c-form-layout__aside">{aside_html}</div>{f}</div>')
    return section('form', head(title, intro, id=id) + f'<div class="c-form-layout">{f}<aside class="c-form-layout__aside">{aside_html}</aside></div>')

def field(label, kind='text', opts=None, ph='', fid=None, req=False):
    fid = fid or 'f-' + slug(label)
    star = ' <span aria-hidden="true">*</span>' if req else ''
    r = ' required' if req else ''
    if kind == 'select':
        o = ''.join(f'<option>{escape(x)}</option>' for x in (opts or []))
        ctl = f'<select id="{fid}"{r}>{o}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea id="{fid}" placeholder="{attr(ph)}"{r}></textarea>'
    elif kind == 'check':
        return f'<label class="c-field c-field--check"><input type="checkbox" id="{fid}"> <span>{t(label)}</span></label>'
    else:
        ctl = f'<input id="{fid}" type="{kind}" placeholder="{attr(ph)}"{r}>'
    return f'<div class="c-field"><label for="{fid}">{t(label)}{star}</label>{ctl}</div>'

def row(*fields): return '<div class="c-field__row">' + ''.join(fields) + '</div>'

def choices(label, opts, name):
    o = ''.join(f'<label class="c-choice"><input type="radio" name="{name}"{" checked" if i == 0 else ""}> {t(x)}</label>' for i, x in enumerate(opts))
    return f'<fieldset class="c-field" style="border:0;padding:0;margin:0 0 4px"><legend>{t(label)}</legend><div class="c-choice-grid">{o}</div></fieldset>'

def contact_box(title, lines, navy=False, link_=None):
    ps = ''.join(f'<p>{t(l)}</p>' for l in lines)
    return f'<div class="c-contact-box{" c-contact-box--navy" if navy else ""}"><h3>{t(title)}</h3>{ps}{link(*link_, cls="c-link-arrow--light" if navy else "") if link_ else ""}</div>'

# --------------------------------------------------------------------------
# Maps and room tools
# --------------------------------------------------------------------------
def map_(image, pins=(), popup=None, filters=None, legend=None, title=None, intro=None, hint=None, id=None, contain=False, filter_id='map'):
    """pins: (x%, y%, label, accent?) popup: dict(x, y, label, title, sub, rows, link)."""
    ps = ''.join(f'<button class="c-map__pin{" c-map__pin--accent" if (len(p) > 3 and p[3]) else ""}" style="left:{p[0]}%;top:{p[1]}%" type="button"><span>{t(p[2])}</span></button>' for p in pins)
    pop = ''
    if popup:
        rows_ = ''.join(f'<dt>{t(a)}</dt><dd>{t(b)}</dd>' for a, b in popup.get('rows', []))
        pos = f'left:{popup["x"]}%;top:{popup["y"]}%' if 'x' in popup else 'right:18px;bottom:18px'
        pop = (f'<div class="c-map__popup" style="{pos}">{pill_label(popup.get("label"))}<h3>{t(popup["title"])}</h3>'
               f'{("<div class=" + chr(34) + "c-card__meta" + chr(34) + ">" + t(popup["sub"]) + "</div>") if popup.get("sub") else ""}'
               f'{("<p style=" + chr(34) + "margin:6px 0 0" + chr(34) + ">" + t(popup["text"]) + "</p>") if popup.get("text") else ""}'
               f'{("<dl>" + rows_ + "</dl>") if rows_ else ""}{link(*popup["link"]) if popup.get("link") else ""}</div>')
    top = ''
    if filters or hint:
        fp = ''
        if filters:
            fp = '<div class="c-pills">' + ''.join(f'<button class="c-pill" type="button" aria-pressed="{"true" if i == 0 else "false"}">{t(f)}</button>' for i, f in enumerate(filters)) + '</div>'
        top = f'<div class="c-map__top">{fp}<span class="c-map__hint">{t(hint or "")}</span></div>'
    lg = ''
    if legend:
        lg = '<ol class="c-map__legend" style="list-style:none;padding:0;--cols:' + str(min(4, len(legend))) + '">' + ''.join(
            f'<li><span class="c-numbered__n">{i + 1}</span><div><strong>{t(a)}</strong>{t(b)}</div></li>' for i, (a, b) in enumerate(legend)) + '</ol>'
    frame = f'<div class="c-map__frame{" c-map__frame--contain" if contain else ""}">{img(image)}{ps}{pop}</div>'
    return section('map', head(title, intro, id=id) + top + frame + lg)

LAYOUT_ORDER = ['Theatre', 'Classroom', 'Banquet', 'Cabaret', 'Cocktail', 'Boardroom', 'Booths (3 x 2m)']

def seating_svg(layout):
    """Simple seating diagrams per layout (stand-ins for real floor plans)."""
    s = []
    teal, navy, tint = '#0077C8', '#003B5C', '#C9DDEB'
    W, H = 420, 210
    L = layout.lower()
    if L.startswith('theatre'):
        for r in range(8):
            for c in range(22):
                if c in (10, 11): continue
                s.append(f'<rect x="{18 + c * 18}" y="{14 + r * 23}" width="12" height="11" rx="3" fill="{teal}"/>')
    elif L.startswith('classroom'):
        for r in range(6):
            for side in (0, 1):
                x0 = 20 + side * 205
                s.append(f'<rect x="{x0}" y="{14 + r * 32}" width="175" height="9" rx="2" fill="{tint}"/>')
                for c in range(7): s.append(f'<circle cx="{x0 + 13 + c * 25}" cy="{30 + r * 32}" r="5" fill="{teal}"/>')
    elif L.startswith('banquet') or L.startswith('cabaret'):
        cab = L.startswith('cabaret')
        for r in range(3):
            for c in range(6):
                cx, cy = 45 + c * 66, 38 + r * 66
                s.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{tint}" stroke="{navy}" stroke-width="1.5"/>')
                n = 10
                for k in range(n):
                    import math
                    a = 2 * math.pi * k / n
                    if cab and math.sin(a) < -0.3: continue
                    s.append(f'<circle cx="{cx + 22 * math.cos(a):.1f}" cy="{cy + 22 * math.sin(a):.1f}" r="4" fill="{teal}"/>')
    elif L.startswith('cocktail'):
        import random
        rnd = random.Random(4)
        for k in range(26):
            x, y = 30 + rnd.random() * 360, 20 + rnd.random() * 170
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{tint}" stroke="{navy}" stroke-width="1.5"/>')
            for j in range(3): s.append(f'<circle cx="{x + 12 * (j - 1):.0f}" cy="{y + 14:.0f}" r="3.5" fill="{teal}"/>')
    elif L.startswith('boardroom'):
        s.append(f'<rect x="110" y="70" width="200" height="70" rx="10" fill="{tint}" stroke="{navy}" stroke-width="1.5"/>')
        for c in range(6):
            s.append(f'<circle cx="{130 + c * 32}" cy="58" r="6" fill="{teal}"/><circle cx="{130 + c * 32}" cy="152" r="6" fill="{teal}"/>')
        s.append(f'<circle cx="96" cy="105" r="6" fill="{teal}"/><circle cx="324" cy="105" r="6" fill="{teal}"/>')
    else:  # booths
        for r in range(4):
            for c in range(8):
                s.append(f'<rect x="{20 + c * 48}" y="{14 + r * 48}" width="40" height="28" rx="3" fill="{tint}" stroke="{navy}" stroke-width="1.2"/>')
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{layout} layout diagram">{"".join(s)}</svg>'

def capacity(rooms, area, title='Layouts and capacities', intro='Choose a layout to see how many guests fit.', default='Banquet', id='capacities'):
    """rooms: dict(name -> dict(layout -> number)). Shows the first room."""
    names = list(rooms)
    first = rooms[names[0]]
    uid = slug(names[0])
    sub = '<div class="c-pills" role="presentation">' + ''.join(f'<span class="c-pill{" is-active" if i == 0 else ""}">{t(n)}</span>' for i, n in enumerate(names)) + '</div>' if len(names) > 1 else ''
    layouts = [l for l in LAYOUT_ORDER if l in first and first[l] not in ('-', None)]
    dflt = default if default in layouts else layouts[0]
    tabs, panels = '', ''
    for l in layouts:
        pid = f'cap-{uid}-{slug(l)}'
        sel = l == dflt
        tabs += f'<button role="tab" id="tab-{pid}" aria-controls="{pid}" aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}" type="button">{l}<strong>{first[l]}</strong></button>'
        panels += (f'<div role="tabpanel" id="{pid}" aria-labelledby="tab-{pid}"{"" if sel else " hidden"}><div class="c-capacity__plan"><span class="c-capacity__front">Front of room</span>{seating_svg(l)}</div>'
                   f'<div class="c-capacity__result"><div><strong>{first[l]}</strong>guests, {l.lower()} style</div><div class="c-capacity__area"><small>Area</small>{t(area)}</div></div></div>')
    inner = head(title, intro, id=id) + sub + (f'<div class="c-capacity__box" data-tabs><div><div class="c-capacity__label">Layout</div>'
                                              f'<div class="c-capacity__layouts" role="tablist" aria-label="Layouts">{tabs}</div></div><div>{panels}</div></div>')
    return section('capacity', inner)

def room_browser(rooms, active, title='Browse by space', intro='Choose a space to see its capacities, layouts and floorplan.', id='browse'):
    tabs, panels = '', ''
    for r in rooms:
        pid = 'room-' + slug(r['name'])
        sel = r['name'] == active
        tabs += f'<button class="c-pill" role="tab" id="tab-{pid}" aria-controls="{pid}" aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}" type="button">{t(r["name"])}</button>'
        specs = ''.join(f'<div><dt>{a}</dt><dd>{t(b)}</dd></div>' for a, b in r.get('specs', []))
        caps = ''.join(f'<li><span>{a}</span><strong>{t(b)}</strong></li>' for a, b in r.get('caps', []))
        fit = f'<span class="c-pill-label">{t(r["fit"])}</span>' if r.get('fit') else ''
        panels += (f'<div class="c-room-panel" role="tabpanel" id="{pid}" aria-labelledby="tab-{pid}"{"" if sel else " hidden"}>'
                   f'<div class="c-room-panel__media">{img(r["img"])}<button class="c-carousel-btn c-carousel-btn--prev" type="button" aria-label="Previous photo">{icon("left")}</button>'
                   f'<button class="c-carousel-btn c-carousel-btn--next" type="button" aria-label="Next photo">{icon("right")}</button><div class="c-carousel-dots"><span></span><span></span><span></span><span></span></div></div>'
                   f'<div class="c-room-panel__body"><div class="c-room-panel__head"><h3>{t(r["name"])}</h3>{fit}</div>'
                   f'<div class="c-room-panel__cap">{t(r["cap"])} <small>guests</small></div><p style="font-size:15px">{t(r["text"])}</p>'
                   f'<dl class="c-specs">{specs}</dl><ul class="c-caplist">{caps}</ul><p class="c-note" data-note style="margin-top:8px">Maximum capacity by layout. Final numbers depend on staging and AV.</p>'
                   f'{buttons([("Add to enquiry", "@contact/sales-enquiry"), ("View space", r.get("href", "#"), "link")])}</div></div>')
    inner = head(title, intro, id=id) + f'<div data-tabs><div class="c-pills" role="tablist" aria-label="Spaces">{tabs}</div>{panels}</div>'
    return section('room-browser', inner)

def finder(rooms, title='Find your space', intro="Tell us about your event and we'll suggest spaces that fit.", id='find-your-space', guests=320, tinted=True, after=''):
    """rooms: list of dict(name, img, href, banquet, theatre, cocktail, classroom, boardroom)."""
    layouts = ['banquet', 'cocktail', 'theatre', 'classroom', 'boardroom']
    lp = ''.join(f'<button class="c-pill" type="button" data-layout="{l}" aria-pressed="{"true" if l == "banquet" else "false"}">{l.capitalize()}</button>' for l in layouts)
    rs = ''.join(f'<div class="c-finder__room" data-room {" ".join(f"data-{l}={chr(34)}{r.get(l, 0)}{chr(34)}" for l in layouts)}>{img(r["img"])}'
                 f'<div><strong>{t(r["name"])}</strong><span data-cap>Up to {r.get("banquet", 0)} banquet</span><div class="c-finder__bar"><i></i></div>{link("View space", r.get("href", "#"))}</div>'
                 f'<span class="c-finder__fit">Good fit</span></div>' for r in rooms)
    inner = head(title, intro, id=id) + (
        f'<div class="c-finder c-finder__box" data-finder><div class="c-finder__form"><h3>Your event</h3>'
        f'{field("Event type", "select", ["Gala dinner", "Conference", "Exhibition", "Meeting", "Cocktail function", "Concert"], fid="finder-type")}'
        f'<div class="c-finder__guests"><label class="c-capacity__label" for="finder-guests">Delegates / guests</label><output for="finder-guests">{guests}</output></div>'
        f'<input id="finder-guests" type="range" min="10" max="2500" step="10" value="{guests}">'
        f'<div class="c-finder__scale"><span>10</span><span>2,500</span></div><div class="c-capacity__label">Layout</div><div class="c-pills">{lp}</div></div>'
        f'<div class="c-finder__results"><h3 data-finder-label>Suggested for {guests} guests &middot; banquet</h3>{rs}</div></div>'
        f'{after}<p class="c-note" data-note>Capacities are placeholders to confirm. In Elementor this needs a small custom script or a filter plugin.</p>')
    return section('finder', inner, cls='is-tinted' if tinted else '')

def _panels_row(items):
    return ''.join(f'<a class="c-panel" href="{it["href"]}">{img(it["img"])}<span class="c-panel__label">{t(it["label"])}</span>'
                 f'<div class="c-panel__body"><h3>{t(it["title"])}</h3>{("<p>" + t(it["text"]) + "</p>") if it.get("text") else ""}<span class="c-link-arrow">{t(it.get("cta", "Explore"))}{A}</span></div></a>' for it in items)

def panels(items, title=None, intro=None, after=None, id=None):
    ps = _panels_row(items)
    aft = f'<div class="c-also" style="justify-content:space-between">{after}</div>' if after else ''
    return section('panels', head(title, intro, id=id) + f'<div class="c-panels__row">{ps}</div>{aft}')

def prevnext(prev, nxt):
    p = f'<a href="{prev[1]}"><span><small>{prev[2] if len(prev) > 2 else "Previous"}</small><strong>{t(prev[0])}</strong></span>{icon("left")}</a>' if prev else '<span></span>'
    n = f'<a href="{nxt[1]}"><span><small>{nxt[2] if len(nxt) > 2 else "Next"}</small><strong>{t(nxt[0])}</strong></span>{A}</a>' if nxt else ''
    return section('prevnext', f'<div class="c-prevnext__grid">{p}{n}</div>').replace('<svg', '<svg width="20" height="20"')

def timeline(items, title=None, intro=None, id=None, horizontal=False):
    """items: (when, title, text, current?)"""
    lis = ''.join(f'<li class="c-timeline__item{" is-current" if len(it) > 3 and it[3] else ""}"><span class="c-timeline__dot"></span><span class="c-timeline__when">{t(it[0])}</span>'
                  f'<div class="c-timeline__card"><h3>{t(it[1])}</h3><p>{t(it[2])}</p></div></li>' for it in items)
    return section('timeline', head(title, intro, id=id) + f'<ol class="c-timeline__list">{lis}</ol>', cls='c-timeline--h' if horizontal else '', variant='horizontal' if horizontal else None)

def not_found(links_):
    pills = ''.join(f'<a class="c-pill" href="{h}">{t(l)}</a>' for l, h in links_)
    inner = (f'<div class="c-not-found__box"><div class="c-not-found__code" aria-hidden="true">404</div><h1>We can\'t find that page.</h1>'
             f'<p class="c-page-title__intro" style="margin-inline:auto">It may have moved when we updated the site. Try a search, or start with one of these.</p>'
             f'<form class="c-search" role="search" data-demo>{icon("search")}<label class="u-sr" for="nf-q">Search the site</label><input id="nf-q" type="search" placeholder="Search the site"></form>'
             f'<nav class="c-pills" aria-label="Popular pages">{pills}</nav>'
             f'<div class="c-btn-row" style="justify-content:center;margin-top:26px">{btn("Back to home", "@home", "dark")}{btn("Contact us", "@contact", "outline", arrow=False)}</div></div>')
    return section('not-found', inner)

def checklist(items):
    return '<ul class="c-checklist">' + ''.join(f'<li>{icon("check")}<span>{t(x)}</span></li>' for x in items) + '</ul>'

def also(label, items):
    return f'<p class="c-also"><strong>{t(label)}</strong>' + ''.join(f'<span>{t(x)}</span>' for x in items) + '</p>'

# --------------------------------------------------------------------------
# Page helper
# --------------------------------------------------------------------------
SECTION_NAMES = {'plan': 'Plan', 'visit': 'Visit', 'whats-on': "What's On", 'about': 'About', 'news-media': 'News &amp; Media', 'contact': 'Contact'}

def _hero_jumps(body):
    """A jump_pills bar straight after a hero moves into the bottom of the hero, styled like the Plan page's on-this-page links."""
    import re as _re
    out, i = [], 0
    while i < len(body):
        cur = body[i]
        nxt = body[i + 1] if i + 1 < len(body) else ''
        if (isinstance(cur, str) and isinstance(nxt, str) and cur.startswith('<section class="c-hero') and '<div class="c-hero__card' in cur
                and 'data-component="jump-pills"' in nxt):
            links = ''.join(f'<a href="{h}">{lab}</a>' for h, lab in _re.findall(r'<a class="c-pill[^"]*" href="([^"]*)">(.*?)</a>', nxt))
            nav_ = f'<nav class="c-hero-layered__jump c-hero__jump" aria-label="On this page"><div class="l-container">{links}</div></nav>'
            k = cur.index('<div class="c-hero__card'); k = cur.index('>', k) + 1
            cur = cur[:k] + nav_ + cur[k:]
            cur = cur.replace('<section class="c-hero', '<section class="c-hero c-hero--jump', 1)
            out.append(cur); i += 2; continue
        out.append(cur); i += 1
    return out

def page(id, title, path, section, mockup, body, crumbs='auto', nav=None, **kw):
    body = _hero_jumps(body)
    if crumbs == 'auto':
        crumbs = [('Home', 'home')]
        if section in SECTION_NAMES and id != section:
            crumbs.append((SECTION_NAMES[section], section))
        crumbs.append((nav or title, id))
    d = dict(id=id, title=title, path=path, section=section, mockup=mockup, body=body, crumbs=crumbs, nav=nav or title)
    d.update(kw)
    return d


def photo_band(title, text, img_, label=None, link_=None, alt=None):
    inner = (f'{img(img_, alt, "c-photo-band__bg")}<div class="l-container c-photo-band__inner"><div>{pill_label(label, "light")}<h2>{t(title)}</h2></div>'
             f'<div><p>{t(text)}</p>{link(*link_, cls="c-link-arrow--light") if link_ else ""}</div></div>')
    return section('photo-band', inner, container=False)

def flight_map(stat_items, title=None, intro=None, popup=None, filters=('All routes', 'Domestic', 'International'), hint='Tap a destination for flight times', id=None, image='ph:Route map'):
    st = ''.join(f'<div class="c-stat"><span class="c-stat__num">{t(n)}</span><span class="c-stat__label">{t(l)}</span></div>' for n, l in stat_items)
    fp = '<div class="c-pills">' + ''.join(f'<button class="c-pill" type="button" aria-pressed="{"true" if i == 0 else "false"}">{t(f)}</button>' for i, f in enumerate(filters)) + '</div>'
    pop = ''
    if popup:
        pop = f'<div class="c-map__popup" style="left:8%;top:30%"><h3>{t(popup[0])}</h3><div class="c-card__meta">{t(popup[1])}</div><p style="margin:4px 0 0;font-size:12.5px">{t(popup[2])}</p></div>'
    inner = head(title, intro, id=id) + (f'<div class="c-flight"><div class="c-stats c-stats--tiles c-flight__stats">{st}</div>'
             f'<div class="c-map__frame c-flight__map"><div class="c-map__top" style="padding:14px 16px 0">{fp}<span class="c-map__hint">{t(hint)}</span></div>'
             f'<div class="c-flight__canvas">{img(image)}{pop}</div></div></div>')
    return section('flight-map', inner)

def vr_viewer(img_, room, rows, caption=None, levels=('L2', 'L1', 'G'), modes=('Walk', 'Dollhouse', 'Floorplan'), sub='Up to 500 guests', layouts=('Banquet', 'Cocktail', 'Theatre')):
    lv = ''.join(f'<span class="{"is-active" if i == 0 else ""}">{l}</span>' for i, l in enumerate(levels))
    md = ''.join(f'<span class="{"is-active" if i == 0 else ""}">{m}</span>' for i, m in enumerate(modes))
    lp = ''.join(f'<span class="c-pill{" is-active" if i == 0 else ""}">{l}</span>' for i, l in enumerate(layouts))
    rw = ''.join(f'<dt>{t(a)}</dt><dd>{t(b)}</dd>' for a, b in rows)
    inner = (f'<div class="c-vr"><div class="c-vr__frame">{img(img_, eager=True)}<span class="c-vr__room">{t(room)}</span>'
             f'<div class="c-vr__tools"><button class="c-pill" type="button">Full screen</button><button class="c-pill" type="button">Share</button></div>'
             f'<div class="c-vr__levels" aria-label="Levels">{lv}</div><div class="c-vr__modes">{md}</div>'
             f'<div class="c-map__popup c-vr__card"><h3>{t(room)}</h3><div class="c-card__meta">{t(sub)}</div><div class="c-pills" style="margin-top:8px;gap:6px">{lp}</div><dl>{rw}</dl>{link("View space", "@plan/rooms/trinity-rooms")}</div>'
             f'</div>{("<p class=" + chr(34) + "c-note" + chr(34) + " data-note>" + t(caption) + "</p>") if caption else ""}</div>')
    return section('vr-viewer', inner)

COMPONENTS['sustainability-journey'] = ('Sustainability journey chapter', 'Custom HTML section (Elementor HTML widget or custom container) with its own CSS and JS',
                                         'One chapter of the experiential sustainability page: hero, sun, rain, food, waste or legacy. Scroll-driven motion; respects reduced motion.')
COMPONENTS['av-channels'] = ('AV channel section', 'Custom HTML section (Elementor HTML widget or custom container) with its own CSS and JS',
                              'One section of the experiential AV page: hero, the five channels (screen, camera, sound, light, stream), services, FAQs or contact. Scroll-driven motion; respects reduced motion.')
COMPONENTS['about-journey'] = ('About us section', 'Custom HTML section (Elementor HTML widget or custom container) with its own CSS and JS',
                                'One section of the experiential About us page: fly-in hero, facts, team, community, reconciliation, ownership, more about the Centre or brochure. Scroll-driven motion; respects reduced motion.')
COMPONENTS['tour-embed'] = ('360 tour embed', 'Container: Heading + Text, then an HTML widget (iframe, rounded frame), then 2 columns of Heading + Text + Button',
                             'The venue\'s live 360-degree tour embedded in a rounded frame, with two short planning notes underneath.')

def tour_embed(title, intro, src, notes=(), btns=None, frame_title='Virtual tour', label=None, id='tour',
               cover=None, cover_title='Step inside the Centre', cover_btn='Start the 360&deg; tour'):
    """src: iframe URL of the 360 tour. notes: [(title, text)] shown in columns under the frame."""
    ns = ''.join(f'<div><h3>{t(a)}</h3><p>{t(b)}</p></div>' for a, b in notes)
    inner = (head(title, intro, label=label)
             + f'<div class="c-tour-embed__frame">'
               f'<iframe {"data-src" if cover else "src"}="{attr(src)}" title="{attr(frame_title)}" loading="lazy" allowfullscreen '
               f'allow="xr-spatial-tracking *; accelerometer *; magnetometer *; gyroscope *; fullscreen *"></iframe>'
               + (f'<div class="c-tour-embed__cover">{img(cover, "")}<div class="c-tour-embed__cover-body"><span class="c-tour-embed__badge">360&deg;</span>'
                  f'<h3>{t(cover_title)}</h3><button type="button" class="c-btn c-btn--primary c-tour-embed__start">{t(cover_btn)}{A}</button>'
                  f'<noscript><a class="c-btn c-btn--primary" href="{attr(src)}">Open the tour</a></noscript></div></div>' if cover else '')
               + '</div>'
             + (f'<div class="c-tour-embed__notes">{ns}' + (f'<div class="c-tour-embed__cta">{buttons(btns, ("primary", "outline"))}</div>' if btns else '') + '</div>' if ns or btns else ''))
    return section('tour-embed', inner, id=id)

COMPONENTS['produce-atlas'] = ('Local produce map', 'Container: Heading + Text, then 2 columns: an HTML widget (illustrated SVG map with food-icon pins) and a panel listing the produce for the selected place', 'An illustrated map of Tropical North Queensland with food-icon pins. Select a place to see what grows, is caught or is made there, with a dashed line back to the Centre.')
def _pa_icon(cat, cls=''):
    from produce_data import ICONS
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[cat]}</svg>')

def produce_atlas(title, intro, label=None, id='the-map'):
    from produce_data import LAND, ISLAND, ROADS, CATS, PLACES, VIEW
    vx, vy, vw, vh = VIEW
    hx, hy = PLACES[0][1], PLACES[0][2]
    pins, arts = '', ''
    for i, (name, x, y, about, items) in enumerate(PLACES):
        home = i == 0
        cats = [c for _, c, _ in items]
        main = max(dict.fromkeys(cats), key=cats.count)  # most common type, first wins a tie
        n = len(items)
        pins += (f'<button type="button" class="c-produce-atlas__pin{" is-home" if home else ""}{" is-active" if home else ""}{" is-left" if (x - vx) / vw > .58 else ""}" '
                 f'data-i="{i}" data-x="{x}" data-y="{y}" style="left:{(x - vx) / vw * 100:.2f}%;top:{(y - vy) / vh * 100:.2f}%;--c:{CATS[main][1]}" '
                 f'aria-label="{attr(name)}: {n} local product{"s" if n != 1 else ""}" aria-pressed="{"true" if home else "false"}">'
                 f'<span class="c-produce-atlas__dot">{_pa_icon(main)}<b>{n}</b></span><span class="c-produce-atlas__name">{t(name)}{" &middot; the Centre" if home else ""}</span></button>')
        lis = ''.join(f'<li style="--c:{CATS[c][1]}"><span class="c-produce-atlas__icon">{_pa_icon(c)}</span><div><b>{t(nm)}</b><span class="c-produce-atlas__cat">{t(CATS[c][0])}</span><p>{t(tx)}</p></div></li>'
                      for nm, c, tx in items)
        arts += (f'<article class="c-produce-atlas__place" data-i="{i}"{"" if home else " hidden"}>'
                 f'<p class="c-produce-atlas__kicker">{"Home of the Centre" if home else f"{n} local product" + ("s" if n != 1 else "")}</p>'
                 f'<h3>{t(name)}</h3>{f"<p class=c-produce-atlas__about>{t(about)}</p>" if about else ""}<ul>{lis}</ul></article>')
    legend = ''.join(f'<li style="--c:{c}"><span class="c-produce-atlas__icon">{_pa_icon(k)}</span>{t(l)}</li>' for k, (l, c) in CATS.items())
    tree = lambda x, y, s=1: (f'<g class="c-produce-atlas__tree" transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-14" r="12"/><circle cx="-9" cy="-6" r="9"/>'
                              f'<circle cx="9" cy="-6" r="9"/><rect x="-2" y="0" width="4" height="10" rx="2"/></g>')
    wave = lambda x, y: f'<path class="c-produce-atlas__wave" d="M{x},{y} q8,-8 16,0 t16,0 t16,0"/>'
    fish = lambda x, y, f=1: (f'<g class="c-produce-atlas__fish" transform="translate({x} {y}) scale({f} 1)"><path d="M-14,0 C-6,-10 8,-10 14,0 C8,10 -6,10 -14,0 Z"/>'
                              f'<path d="M14,0 L24,-8 L24,8 Z"/><circle cx="-6" cy="-2" r="2" class="c-produce-atlas__eye"/></g>')
    deco = (''.join(tree(x, y, sc) for x, y, sc in ((150, 330, 1.1), (250, 470, .9), (140, 640, 1), (300, 780, .9), (220, 970, 1.1), (520, 960, .9), (95, 820, .8), (230, 230, .8)))
            + ''.join(wave(x, y) for x, y in ((600, 170), (700, 300), (560, 360), (740, 560), (690, 700), (760, 860), (730, 980)))
            + fish(640, 250) + fish(720, 640, -1) + fish(700, 790))
    svg = (f'<svg viewBox="{vx} {vy} {vw} {vh}" aria-hidden="true" focusable="false" preserveAspectRatio="none">'
           f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" class="c-produce-atlas__sea"/>'
           f'<path d="{LAND}" class="c-produce-atlas__land"/><path d="{ISLAND}" class="c-produce-atlas__land"/>'
           + ''.join(f'<path d="{d}" class="c-produce-atlas__road"/>' for d in ROADS)
           + deco
           + f'<text x="690" y="470" class="c-produce-atlas__sea-label">Coral Sea</text>'
           f'<text x="100" y="905" class="c-produce-atlas__region-label">Atherton Tablelands</text>'
           f'<line class="c-produce-atlas__route" x1="{hx}" y1="{hy}" x2="{hx}" y2="{hy}"/></svg>')
    inner = (head(title, intro, label=label)
             + f'<div class="c-produce-atlas__grid"><div class="c-produce-atlas__side-map"><div class="c-produce-atlas__map" style="aspect-ratio:{vw} / {vh}">{svg}{pins}</div>'
             + f'<ul class="c-produce-atlas__legend">{legend}</ul></div>'
             + f'<div class="c-produce-atlas__panel" aria-live="polite"><div class="c-produce-atlas__nav">'
             + f'<button type="button" class="c-produce-atlas__step" data-step="-1" aria-label="Previous place">{A}</button>'
             + '<select class="c-produce-atlas__select" aria-label="Choose a place">' + ''.join(f'<option value="{i}">{t(pl[0])}</option>' for i, pl in enumerate(PLACES)) + '</select>'
             + f'<button type="button" class="c-produce-atlas__step" data-step="1" aria-label="Next place">{A}</button></div>{arts}</div></div>')
    return section('produce-atlas', inner, id=id)

def btn_row(items, styles=('dark', 'link', 'link')):
    return section('section-head', buttons(items, styles), cls='c-btnrow-section')


def step_cards(items, title=None, intro=None, id=None, cols=4):
    """items: (title, text). Numbered cards in a row."""
    cs = ''.join(f'<li class="c-card c-card--plain"><div class="c-card__body"><div class="c-step-card__head"><span class="c-numbered__n c-numbered__n--navy">{i + 1}</span><h3 class="c-card__title">{t(a)}</h3></div><p class="c-card__text">{t(b)}</p></div></li>'
                 for i, (a, b) in enumerate(items))
    return section('steps', head(title, intro, id=id) + f'<ol class="l-grid l-grid--{cols}" style="list-style:none;padding:0;margin:0">{cs}</ol>', variant='cards')

def season_chart(rows, title='What is in season', intro=None, now=10, note_=None, id=None):
    """rows: (label, colour, [(start, end, peak?)...]) months 0-11."""
    months = 'JFMAMJJASOND'
    head_ = ''.join(f'<span>{m}</span>' for m in months)
    out = ''
    for label, col, spans in rows:
        bars = ''.join(f'<i style="left:{a / 12 * 100:.2f}%;width:{(b - a + 1) / 12 * 100:.2f}%;background:{col};opacity:{1 if pk else .35}"></i>' for a, b, pk in spans)
        out += f'<div class="c-season__row"><span class="c-season__label"><b style="background:{col}"></b>{t(label)}</span><div class="c-season__track">{bars}</div></div>'
    nowcol = f'<span class="c-season__now" style="left:calc(var(--lab) + (100% - var(--lab)) * {now / 12:.4f});width:calc((100% - var(--lab)) / 12)"><em>Now</em></span>'
    inner = head(title, intro, id=id) + (f'<div class="c-season"><div class="c-season__months"><span></span><div>{head_}</div></div>{out}{nowcol}'
                                        f'<p class="c-note" data-note>{t(note_ or "")}</p></div>')
    return section('season-chart', inner)

def checker(title, text, selects, btn_=('See what may apply', '#')):
    fs = ''.join(f'<div class="c-field"><label for="chk-{slug(a)}">{t(a)}</label><select id="chk-{slug(a)}">' + ''.join(f'<option>{escape(o)}</option>' for o in opts) + '</select></div>' for a, opts in selects)
    inner = (f'<div class="c-checker__box"><div><h2>{t(title)}</h2><p>{t(text)}</p></div>'
             f'<form class="c-checker__form" data-demo><div class="c-checker__fields">{fs}</div><button class="c-btn c-btn--dark" type="submit">{t(btn_[0])}{A}</button></form></div>')
    return section('checker', inner)

def producer_map(producers, cats, title='Explore our producers', intro=None, id=None):
    """Stylised distance-ring map with numbered pins and a producer list panel."""
    pins = ''.join(f'<span class="c-pmap__pin" style="left:{x}%;top:{y}%;background:{cats[c]}">{i + 1}</span>' for i, (name, region, c, x, y, km) in enumerate(producers))
    rings = ''.join(f'<circle cx="62" cy="48" r="{r}" fill="none" stroke="#003B5C" stroke-opacity=".45" stroke-dasharray="2 1.6" stroke-width=".35"/><text x="62" y="{48 - r + 3}" font-size="2.6" text-anchor="middle" fill="#003B5C">[{(i + 1) * 50} km]</text>' for i, r in enumerate((14, 27, 40)))
    svg = (f'<svg class="c-pmap__svg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><rect width="100" height="100" fill="#EEF5E6"/>'
           f'<path d="M66 0 C 64 20, 70 40, 64 55 S 72 85, 80 100 L100 100 L100 0Z" fill="#CFE8F5"/><circle cx="24" cy="57" r="13" fill="#DCEFD0"/>{rings}</svg>')
    legend = '<div class="c-pmap__legend"><strong>Categories</strong>' + ''.join(f'<span><b style="background:{v}"></b>{t(k)}</span>' for k, v in cats.items()) + '</div>'
    centre = '<span class="c-pmap__centre" style="left:62%;top:48%">&#9733; Cairns Convention Centre</span>'
    tip = f'<div class="c-map__popup" style="left:24%;top:52%;width:190px;padding:10px 12px"><strong style="color:#003B5C">[Producer name]</strong><br><span style="font-size:12px">Atherton Tablelands &middot; Coffee &amp; tea</span><br><span class="c-card__meta">[48 km] from the Centre</span></div>'
    filters = '<div class="c-pills" style="gap:6px">' + ''.join(f'<button class="c-pill" type="button" aria-pressed="{"true" if i == 0 else "false"}">{t(c)}</button>' for i, c in enumerate(['All'] + list(cats))) + '</div>'
    rows = ''
    for i, (name, region, c, x, y, km) in enumerate(producers[:4]):
        sel = ' is-selected' if i == 0 else ''
        extra = ('<div class="c-pmap__detail"><div class="c-ph" style="min-height:64px;width:72px;border-radius:10px">[Photo]</div><div><small>What we use</small><strong>[Ingredient]</strong><small>On our menu</small><strong>[Dish name, menu]</strong></div></div>' + link('View producer', '#')) if i == 0 else ''
        rows += f'<div class="c-pmap__item{sel}"><span class="c-pmap__num" style="background:{cats[c]}">{i + 1}</span><div><strong>{t(name)}</strong><span>{t(region)} &middot; {t(c)}</span>{extra}</div><span class="c-card__meta">{t(km)}</span></div>'
    panel = (f'<div class="c-pmap__panel"><div class="c-pmap__panel-head"><h3>{len(producers)} producers</h3>{link("Reset", "#")}</div>'
             f'<label class="c-search">{icon("search")}<span class="u-sr">Search producers</span><input type="search" placeholder="Search producers or ingredients"></label>{filters}'
             f'<div class="c-pmap__toggle"><span class="c-switch is-on"></span> In season now <span style="margin-left:auto;color:var(--e-global-color-muted)">Nearest first</span></div>{rows}</div>')
    inner = head(title, intro, id=id) + f'<div class="c-pmap"><div class="c-pmap__map">{svg}{pins}{centre}{tip}{legend}<span class="c-pmap__miles"><span class="c-switch is-on"></span> Show food miles</span></div>{panel}</div>'
    return section('map', inner, variant='producers')


def deflist(rows):
    return '<dl class="c-deflist">' + ''.join(f'<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>' for a, b in rows) + '</dl>'

def climate_chart(title='Cairns through the year', intro=None, tmax=(32, 31, 31, 29, 28, 26, 26, 27, 28, 30, 31, 32), tmin=(24, 24, 23, 22, 20, 18, 17, 17, 18, 20, 22, 23),
                  rain=(390, 438, 420, 200, 90, 45, 33, 27, 35, 45, 90, 180), sel=6, facts=None, id=None):
    W, H, L, R, T, B = 760, 230, 20, 20, 34, 30
    n = 12; cw = (W - L - R) / n
    def ty(v): return T + (34 - v) / 20 * (H - T - B)
    bars = ''.join(f'<rect x="{L + i * cw + cw * .3:.1f}" y="{H - B - r / 450 * (H - T - B) * .55:.1f}" width="{cw * .4:.1f}" height="{r / 450 * (H - T - B) * .55:.1f}" rx="3" fill="#1A9BD7"/>' for i, r in enumerate(rain))
    hl = f'<rect x="{L + sel * cw + 4:.1f}" y="{T - 22}" width="{cw - 8:.1f}" height="{H - T - B + 26}" rx="8" fill="rgba(255,255,255,.12)"/>'
    pmax = ' '.join(f'{L + i * cw + cw / 2:.1f},{ty(v):.1f}' for i, v in enumerate(tmax))
    pmin = ' '.join(f'{L + i * cw + cw / 2:.1f},{ty(v):.1f}' for i, v in enumerate(tmin))
    dots = ''.join(f'<circle cx="{L + i * cw + cw / 2:.1f}" cy="{ty(v):.1f}" r="3.5" fill="#FC4C02" stroke="#fff" stroke-width="1.5"/><text x="{L + i * cw + cw / 2:.1f}" y="{ty(v) - 9:.1f}" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">{v}°</text>' for i, v in enumerate(tmax))
    months = ''.join(f'<text x="{L + i * cw + cw / 2:.1f}" y="{H - 10}" fill="{"#fff" if i == sel else "#AFC3E6"}" font-size="11" font-weight="{"700" if i == sel else "500"}" text-anchor="middle">{m}</text>' for i, m in enumerate(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']))
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Average monthly temperature and rainfall in Cairns">{hl}{bars}'
           f'<polyline points="{pmin}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2"/><polyline points="{pmax}" fill="none" stroke="#FC4C02" stroke-width="2.5"/>{dots}{months}</svg>')
    seasons = '<div class="c-climate__seasons"><span style="flex:3">Wet season</span><span class="is-dry" style="flex:8">Dry season</span><span style="flex:1">Wet</span></div>'
    legend = '<div class="c-climate__legend"><span><b style="background:#FC4C02"></b>Daily max</span><span><b style="background:#fff"></b>Daily min</span><span><b style="background:#1A9BD7"></b>Rainfall</span></div>'
    foot = f'<div class="c-climate__foot"><span><strong>JULY</strong> &nbsp; Max {tmax[sel]}°C &middot; Min {tmin[sel]}°C &middot; Rainfall {rain[sel]} mm &middot; Dry season</span><span>Select a month</span></div>'
    fx = _stats_inner(facts, 'plain') if facts else ''
    inner = head(title, intro, id=id) + f'<div class="c-climate"><div class="c-climate__top"><strong>Temperature and rainfall by month</strong>{legend}</div>{seasons}{svg}{foot}</div>{fx}'
    return section('climate-chart', inner)


def alert(title, text):
    inner = f'<div class="c-alert__box"><span class="c-alert__icon" aria-hidden="true">!</span><div><h2>{t(title)}</h2><p>{t(text)}</p></div></div>'
    return section('alert', inner)


# ==========================================================================
# Experiential Plan components (added Dec 2026)
# hero-layered, type-picker, tall-cards, parallax-band, chapter-bar
# Motion lives in assets/js/site.js block 7 and is switched off under
# prefers-reduced-motion. Every component renders complete, readable
# content with no JavaScript.
# ==========================================================================
COMPONENTS.update({
  'hero-layered':  ('Layered hero', 'Container (background image, Motion Effects > Scrolling > Vertical) + Image widgets (absolute, Motion Effects at different speeds) + Heading + Buttons + numbered jump pills',
                    'Big display H1 with an aqua second line, three floating photos that drift at different speeds, numbered chapter pills. Floating photos hide on mobile.'),
  'type-picker':   ('Event-type picker', 'Container (2 columns): Accordion or Icon List on the left, sticky Container (Sticky: top, offset 120) with stacked Images on the right. Small custom JS swaps the image',
                    'Scrolling through the list highlights each type and swaps the photo. Click also works. Mobile: photo on top, every item open.'),
  'tall-cards':    ('Tall parallax cards', 'Loop Grid or 3 Containers (background image + overlay), Motion Effects > Vertical on the image',
                    'Three tall photo cards, level, with an aqua kicker, large title, text and link at the bottom. Stacks on mobile.'),
  'parallax-band': ('Parallax photo band', 'Full-width Container (background image, Motion Effects > Scrolling > Vertical) + Heading + Text + tag chips + Button',
                    'Full-bleed band with a slow-moving photo, statement heading, chips and one white button.'),
  'chapter-bar':   ('Chapter bar', 'Floating Container (Sticky: bottom) with Buttons linking to Menu Anchors, or a small custom JS widget',
                    'Appears after the hero, highlights the chapter you are in, hides near the footer. Numbers only on mobile.'),
})

def _num_label(n, text, light=False):
    return pill_label(f'{n} &middot; {text}', 'light' if light else '')

def hero_layered(title, accent, intro, img_, floaties, label, btns, jumps, stats_=None):
    """title + accent: H1 lines (accent shows in aqua). floaties: 3 photo names. jumps: [(label, '#anchor')] (optional).
    stats_: [(number, label)] shown as glass tiles at the bottom of the hero, like the Why Cairns hero."""
    fl = ''.join(f'<div class="c-hero-layered__float c-hero-layered__float--{i + 1}" data-speed="{s}">{img(n, "")}</div>'
                 for i, (n, s) in enumerate(zip(floaties, (0.35, 0.6, 0.85))))
    pills = ''.join(f'<a href="{attr(h)}">{t(l)}</a>' for l, h in jumps)
    inner = (f'{img(img_, None, "c-hero-layered__bg", eager=True)}<div class="c-hero-layered__shade"></div>{fl}'
             f'<div class="l-container c-hero-layered__copy">{pill_label(label)}'
             f'<h1 class="c-hero-layered__title">{t(title)}<br><em>{t(accent)}</em></h1>'
             f'<p class="c-hero-layered__intro">{t(intro)}</p>{buttons(btns)}</div>'
             + (f'<nav class="c-hero-layered__jump" aria-label="On this page"><div class="l-container">{pills}</div></nav>' if jumps else '')
             + (f'<div class="c-hero-layered__stats"><div class="l-container"><div class="c-hero-layered__stats-grid">'
                + ''.join(f'<div class="c-hero-statement__stat"><b data-count>{t(n)}</b><span>{t(l)}</span></div>' for n, l in stats_)
                + '</div></div></div>' if stats_ else ''))
    return section('hero-layered', inner, container=False)

def type_picker(items, title, intro, help_, label=None, id=None):
    """items: dict(img, title, text, tags=[...], link=(label, href)). help_: (title, text, (label, href))."""
    rows, pics = [], []
    for i, it in enumerate(items):
        on = ' is-active' if i == 0 else ''
        tags = ''.join(f'<span>{t(x)}</span>' for x in it.get('tags', []))
        rows.append(f'<div class="c-type-picker__item{on}" data-index="{i}"><span class="c-type-picker__num">{i + 1:02d}</span>'
                    f'<h3 class="c-type-picker__title">{t(it["title"])}</h3><div class="c-type-picker__more"><p>{t(it["text"])}</p>'
                    f'<div class="c-type-picker__tags">{tags}</div>{link(*it["link"])}</div></div>')
        pics.append(img(it['img'], '', ('is-active' if i == 0 else ''), eager=(i == 0)))
    h = help_
    helpcard = (f'<div class="c-type-picker__help"><div><h4>{t(h[0])}</h4><p>{t(h[1])}</p></div>{btn(h[2][0], h[2][1], "dark")}</div>')
    inner = (head(title, intro, label=label) +
             f'<div class="c-type-picker__grid"><div><div class="c-type-picker__list">{"".join(rows)}</div>{helpcard}</div>'
             f'<div class="c-type-picker__visual">{"".join(pics)}<span class="c-type-picker__cap">{t(items[0]["title"])}</span></div></div>')
    return section('type-picker', inner, id=id)

def tall_cards(items, title, intro, label=None, id=None, after=''):
    """items: dict(img, kicker, title, text, link=(label, href)). Best with 3."""
    cards_ = ''.join(f'<article class="c-tall-cards__card">{img(it["img"], "")}<div class="c-tall-cards__body">'
                     f'<span class="c-tall-cards__kicker">{t(it["kicker"])}</span><h3>{t(it["title"])}</h3><p>{t(it["text"])}</p>'
                     f'{link(it["link"][0], it["link"][1], "c-link-arrow--light")}</div></article>' for it in items)
    return section('tall-cards', head(title, intro, label=label) + f'<div class="c-tall-cards__grid">{cards_}</div>' + after, id=id)

def parallax_band(title, text, img_, chips=None, btn_=None, label=None, id=None, aside=''):
    ch = ('<div class="c-parallax-band__chips">' + ''.join(f'<span>{t(c)}</span>' for c in chips) + '</div>') if chips else ''
    b = btn(btn_[0], btn_[1], 'light') if btn_ else ''
    inner = (f'<div class="c-parallax-band__bg">{img(img_, "")}</div>'
             f'<div class="l-container c-parallax-band__copy{" c-parallax-band__copy--split" if aside else ""}">'
             + (f'<div>' if aside else '') + f'{pill_label(label, "light")}<h2>{t(title)}</h2>'
             f'<p class="c-parallax-band__lead">{t(text)}</p>{ch}{b}' + (f'</div>{aside}' if aside else '') + '</div>')
    return section('parallax-band', inner, container=False, id=id)

def chapter_bar(chapters, end='.c-enquiry'):
    """chapters: [(short label, '#anchor')]. Hides once the `end` selector scrolls into view."""
    a = ''.join(f'<a href="{attr(h)}"><b>{i + 1:02d}</b><span>{t(l)}</span></a>' for i, (l, h) in enumerate(chapters))
    return f'<nav class="c-chapter-bar" data-component="chapter-bar" data-end="{attr(end)}" aria-label="Page chapters">{a}</nav>'


# Blue "Ready to start planning your event?" card. Append to _build/ccc.py.
COMPONENTS['ready-card'] = ('Ready-to-plan card', 'Container (navy background, radius 30) with Heading + Text Editor + 2 Buttons; save as a global widget',
                            'Navy call-to-action card that closes the event-types section. Heading and copy left, buttons right; stacks on mobile.')

def ready_card(title='Ready to start planning your event?', text='Tell us about your event and our team will help you shape it, from the first idea to the final session.',
               btns=(('Start your enquiry', '@contact/sales-enquiry'), ('Talk to our team', '@contact', 'outline-light'))):
    return (f'<div class="c-ready-card" data-component="ready-card"><div class="c-ready-card__copy"><h3>{t(title)}</h3><p>{t(text)}</p></div>'
            f'{buttons(list(btns))}</div>')


def head_split(title, intro=None, label=None, id=None):
    """Large heading left, intro right (Plan page editorial sections)."""
    lb = pill_label(label) if label else ''
    hid = f' id="{id}"' if id else ''
    ii = f'<p>{t(intro)}</p>' if intro else ''
    return f'<div class="c-section-head c-section-head--split"><div>{lb}<h2{hid}>{t(title)}</h2></div>{ii}</div>'

def events_under_one_roof(items, title='Conferences to concerts, under one roof.',
                          intro='Event, conference, exhibition and meeting spaces for up to 5,000 guests.',
                          stats_=(('35', 'individual event spaces'), ('4&ndash;5,000', 'guests, from small meetings to large plenaries'), ('3', 'levels with spacious, light-filled foyers')),
                          id=None, label=None, after=''):
    """Big split heading + ruled stats + tall expanding panels (reuses panels/stats). `after` sits inside the same container."""
    hd = head_split(title, intro, label, id)
    return section('panels', hd + (_stats_inner(list(stats_), 'ruled') if stats_ else '') + f'<div class="c-panels__row">{_panels_row(items)}</div>' + after,
                   cls='c-panels--roof', variant='roof')


# Resource tiles (Plan page): grouped icon tiles, whole tile clickable
ICONS.update({
    'megaphone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/></svg>',
  'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
  'users': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14a6.5 6.5 0 0 1 3.5 6"/></svg>',
  'funding': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15 9.2c-.6-1-1.7-1.5-3-1.5-1.8 0-3 .9-3 2.2 0 3 6 1.6 6 4.4 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3.1-1.6M12 6v1.7M12 16.5V18"/></svg>',
  'access': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4.5" r="1.8"/><path d="M5 8.5l7 1.2 7-1.2M12 9.7V14m0 0-3.5 6.5M12 14l3.5 6.5"/></svg>',
  'leaf': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-4 6-6.5 9.5-8.5"/></svg>',
})
COMPONENTS['resource-tiles'] = ('Resource tiles', 'Container with grouped Icon Box widgets (whole box linked); feature tiles on navy',
                                'Grouped icon tiles: a small group heading, then linked tiles with icon, title, text and arrow link. Feature tiles are navy.')

def resource_tiles(groups, title, intro=None, label=None, id=None):
    """groups: list of (group_title, cols, items); item: dict(icon, title, text, link=(label, href), feature=bool)."""
    out = ''
    for gt, cols, items in groups:
        tiles = ''.join(
            f'<a class="c-rtile{" c-rtile--feature" if it.get("feature") else ""}" href="{it["link"][1]}"><span class="c-rtile__icon">{ICONS[it["icon"]]}</span>'
            f'<h4>{t(it["title"])}</h4><p>{t(it["text"])}</p><span class="c-link-arrow">{t(it["link"][0])}{A}</span></a>' for it in items)
        out += f'<div class="c-resource-tiles__group"><h3>{t(gt)}</h3><div class="c-resource-tiles__grid" style="--cols:{cols}">{tiles}</div></div>'
    return section('resource-tiles', head(title, intro, label=label, id=id) + out)


# ==========================================================================
# Experiential Why Cairns components (Dec 2026)
# hero-statement, reasons, split-reveal, experience-bento, compact-map
# Motion: assets/js/site.js block 9. All content renders without JS and
# every effect is off under prefers-reduced-motion.
# ==========================================================================
COMPONENTS.update({
  'hero-statement':   ('Statement hero', 'Container (background image, Motion Effects > Vertical) + centred Heading + Text + Buttons + 4 Counter widgets in glass Containers',
                       'Centred two-line H1 with an aqua second line over a slow-moving aerial, with a glass stat strip that counts up.'),
  'reasons':          ('Reasons with counter', 'Container (2 columns): left column Sticky (top, offset 130) with a big number; right column 4 Containers (Image + Heading + Text + badge). Small JS updates the number',
                       'Four reasons. A large 01 to 04 counter and progress bar stay in view and tick over as each reason card lifts into focus.'),
  'split-reveal':     ('Split reveal', 'Two half-width Containers with background images inside a full-width Container; Motion Effects > Horizontal on each half; centred glass Container with Heading, Counters and Button',
                       'Rainforest and Reef photos sit together, then part as you scroll to reveal a glass card with the destination story and stats. Stacks on mobile.'),
  'experience-bento': ('Experience bento', 'Grid Container (3 columns, 2 rows) of background-image Containers with Motion Effects > Vertical; chips row below',
                       'Large and small photo tiles whose photos drift inside their frames, with an "Also on the doorstep" chip row.'),
  'compact-map':      ('Compact city map', 'HTML widget (image, hotspots, popup card and script). Data per place lives in data- attributes so it can come from a CPT later',
                       'Aerial map of central Cairns. Click a place: the map zooms in, a dashed route runs from the Centre and a card shows the photo and travel time. Category filters. Mobile: card shows under the map.'),
})

def hero_statement(title, accent, intro, img_, label, btns, stats_):
    st = ''.join(f'<div class="c-hero-statement__stat"><b data-count>{t(n)}</b><span>{t(s)}</span></div>' for n, s in stats_)
    inner = (f'<div class="c-hero-statement__bg">{img(img_, None, eager=True)}</div><div class="c-hero-statement__shade"></div>'
             f'<div class="l-container c-hero-statement__copy">{pill_label(label, "light")}<h1>{t(title)}<br><em>{t(accent)}</em></h1>'
             f'<p>{t(intro)}</p>{buttons(btns)}</div>'
             f'<div class="l-container c-hero-statement__stats">{st}</div>')
    return section('hero-statement', inner, container=False)

def reasons(items, title, intro=None, label=None, id=None):
    """items: (img, title, text, proof)."""
    rows = ''.join(f'<article class="c-reasons__item{" is-active" if i == 0 else ""}">{img(im, "")}<div><h3>{t(a)}</h3><p>{t(b)}</p>'
                   + (f'<span class="c-reasons__proof">{t(pr)}</span>' if pr else '') + '</div></article>' for i, (im, a, b, pr) in enumerate(items))
    n = len(items)
    words = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}.get(n, str(n))
    counter = (f'<div class="c-reasons__counter" aria-hidden="true"><div class="c-reasons__big"><span>0</span><em>1</em></div>'
               f'<div class="c-reasons__of">of {words} reasons</div><div class="c-reasons__bar"><i style="width:{100 / n:.0f}%"></i></div></div>')
    return section('reasons', head(title, intro, label=label) + f'<div class="c-reasons__grid">{counter}<div class="c-reasons__list">{rows}</div></div>', id=id)

def split_reveal(left, right, title, text, stats_, btn_, label=None, id=None):
    """left/right: (img, caption)."""
    halves = ''.join(f'<div class="c-split-reveal__half c-split-reveal__half--{side}">{img(im, "")}<span>{t(cap)}</span></div>'
                     for side, (im, cap) in (('l', left), ('r', right)))
    st = ''.join(f'<div><b data-count>{t(n)}</b><span>{t(s)}</span></div>' for n, s in stats_)
    card = (f'<div class="c-split-reveal__card">{pill_label(label, "light")}<h2>{t(title)}</h2><p>{t(text)}</p>'
            f'<div class="c-split-reveal__stats">{st}</div>{btn(btn_[0], btn_[1], "light") if btn_ else ""}</div>')
    return section('split-reveal', halves + card, container=False, id=id)

def experience_bento(items, title, intro=None, also_label=None, also_items=None, link_=None, label=None, id=None):
    """items: (img, badge, title[, href]). First two are the large tiles; extra items fill rows of three."""
    def tile(i, it):
        im, b, a = it[:3]; href = it[3] if len(it) > 3 else None
        tag, at = ('a', f' href="{attr(href)}"') if href else ('div', '')
        return (f'<{tag} class="c-experience-bento__tile c-experience-bento__tile--{i + 1}"{at}>{img(im, "")}'
                f'<div>{("<span>" + t(b) + "</span>") if b else ""}<h3>{t(a)}</h3></div></{tag}>')
    tiles = ''.join(tile(i, it) for i, it in enumerate(items))
    also = ''
    if also_items or link_:
        also = (f'<div class="c-experience-bento__also">' + (f'<b>{t(also_label)}</b>' if also_label else '') + ''.join(f'<span>{t(x)}</span>' for x in (also_items or []))
                + (btn(*link_) if link_ else '') + '</div>')
    return section('experience-bento', head(title, intro, label=label) + f'<div class="c-experience-bento__grid">{tiles}</div>{also}', id=id)

def compact_map(image, centre, places, cats, legend, title, intro=None, label=None, id='compact-city', alt=''):
    """places: (name, category, label_x, label_y, place_x, place_y, photo or 'ph', travel, blurb); coords in % of the map.
    centre: (x, y) of the Convention Centre pin."""
    cx, cy = centre
    hs = ''.join(f'<button type="button" class="c-compact-map__poi" data-i="{i}" data-cat="{attr(c)}" data-x="{px}" data-y="{py}" '
                 f'data-name="{attr(n)}" data-time="{attr(tr)}" data-text="{attr(b)}" aria-label="{attr(n)}" style="left:{lx}%;top:{ly}%;width:{(w[0] if w else max(8, len(n) * .85)):.1f}%"></button>'
                 f'<span class="c-compact-map__dot" style="left:{px}%;top:{py}%"></span>' for i, (n, c, lx, ly, px, py, ph, tr, b, *w) in enumerate(places))
    pre = '<div class="c-compact-map__pre" hidden>' + ''.join(img(p[6], '') if p[6] != 'ph' else '<img alt="">' for p in places) + '</div>'
    chips = ''.join(f'<button type="button" class="{"is-active" if k == 0 else ""}" data-filter="{attr(x)}">{t(x)}</button>' for k, x in enumerate(cats))
    route = (f'<svg class="c-compact-map__route" viewBox="0 0 100 56.25" preserveAspectRatio="none" aria-hidden="true">'
             f'<path d="M{cx},{cy * .5625} L{cx},{cy * .5625}" vector-effect="non-scaling-stroke"/></svg>')
    card = ('<div class="c-compact-map__card" aria-live="polite"><button type="button" class="c-compact-map__close" aria-label="Close">&times;</button>'
            '<div class="c-compact-map__photo"></div><div class="c-compact-map__body"><span class="c-compact-map__cat"></span><h3></h3>'
            '<div class="c-compact-map__time"><b></b><span>from Cairns Convention Centre</span></div><p></p></div></div>')
    leg = ''.join(f'<div><b>{t(a)}</b><span>{t(b)}</span></div>' for a, b in legend)
    inner = (head(title, intro, label=label) +
             f'<div class="c-compact-map__map"><div class="c-compact-map__zoom" data-cx="{cx}" data-cy="{cy}">{img(image, alt, "c-compact-map__img")}{route}{hs}'
             f'<span class="c-compact-map__centre" style="left:{cx}%;top:{cy}%"><i></i></span></div>'
             f'<div class="c-compact-map__hint">Click a place to explore</div>{card}<button type="button" class="c-compact-map__reset">Back to full map</button>{pre}</div>'
             f'<div class="c-compact-map__legend">{leg}</div>')
    return section('compact-map', inner, id=id)


# Planner support, quote and FAQ. SKIP this file if _build/ccc.py already has `def planner_support` (the Plan kit adds it).
COMPONENTS['planner-support'] = ('Planner support, quote and FAQ', 'Container: 2 teal Icon Box cards + Testimonial/Blockquote + Accordion (FAQ schema on)',
                                 'Two support cards, a large centred client quote and a planner FAQ. Outputs FAQPage structured data.')

def planner_support(cards_, quote_, faqs, title, label=None, faq_title='FAQs', id=None):
    """cards_: [(title, meta, text, (label, href))]. quote_: (text, cite). faqs: [(q, a)]."""
    import json, re as _re
    cs = ''.join(f'<div class="c-support__card"><h3>{t(a)}</h3><div class="c-support__meta">{t(m)}</div><p>{t(x)}</p>{link(*l)}</div>' for a, m, x, l in cards_)
    q = f'<figure class="c-support__quote"><blockquote>&ldquo;{t(quote_[0])}&rdquo;</blockquote><figcaption>{t(quote_[1])}</figcaption></figure>' if quote_ else ''
    rows = ''.join(f'<details><summary>{t(a)}</summary><p>{t(b)}</p></details>' for i, (a, b) in enumerate(faqs))
    plain = lambda s: _re.sub(r'<[^>]+>', '', s).replace('&amp;', '&').replace('&rsquo;', "'")
    # structured data only for confirmed answers (anything still in [brackets] is left out)
    qa = [{'@type': 'Question', 'name': plain(a), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(b)}} for a, b in faqs if '[' not in b]
    ld = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qa})}</script>' if qa else ''
    inner = (head(title, label=label) + (f'<div class="c-support__grid">{cs}</div>' if cs else '') + f'{q}'
             f'<div class="c-support__faq"><h3>{t(faq_title)}</h3>{rows}</div>{ld}')
    return section('planner-support', inner, id=id)


# Why Cairns, round 2: flight routes, cuisine feature, more to discover, event support
COMPONENTS['cuisine-feature'] = ('Cuisine feature', 'Grid container: large background image with heading and button, chef inset image, two stacked images',
                                 'Large food photo with heading and menu button, chef portrait inset, and two supporting dish photos.')
COMPONENTS['more-to-discover'] = ('More to discover', 'Container: Text Editor column + Grid of 4 image boxes with captions',
                                  'Investment story: text column beside a 2 x 2 grid of captioned photos.')
COMPONENTS['event-support'] = ('Event support', 'Container: Heading + Icon List + video Image Box, then 2 Icon Box cards',
                               'What the Centre does to help promote an event, a destination video tile, and funding and planning support cards.')

def cuisine_feature(main_img, title, btn_, side_imgs, chef=None, intro=None, label=None, id=None):
    """chef: (img, name, role)."""
    ch = (f'<figure class="c-cuisine__chef">{img(chef[0])}<figcaption><b>{t(chef[1])}</b><span>{t(chef[2])}</span></figcaption></figure>') if chef else ''
    side = ''.join(f'<div class="c-cuisine__side">{img(s)}</div>' for s in side_imgs)
    inner = (head(None, None) +
             f'<div class="c-cuisine__grid"><div class="c-cuisine__main">{img(main_img)}<div class="c-cuisine__copy">{pill_label(label, "light")}'
             f'<h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2>{("<p>" + t(intro) + "</p>") if intro else ""}{btn(btn_[0], btn_[1], "light")}</div>{ch}</div>'
             f'<div class="c-cuisine__stack">{side}</div></div>')
    return section('cuisine-feature', inner)

def more_to_discover(title, paras, items, label=None, id=None):
    """items: (img, caption)."""
    ps = ''.join(f'<p>{t(p)}</p>' for p in paras)
    tiles = ''.join(f'<figure class="c-discover__tile">{img(i)}<figcaption>{t(cap)}</figcaption></figure>' for i, cap in items)
    inner = (f'<div class="c-discover__grid"><div class="c-discover__text">{pill_label(label)}'
             f'<h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2>{ps}</div><div class="c-discover__tiles">{tiles}</div></div>')
    return section('more-to-discover', inner)

def event_support(title, lead, items, video, cards_, label=None, id=None, cards_title=None, tile=None):
    """tile: (title, text, (link label, href)) shown beside the video instead of the items list; the heading then runs full width above."""
    """video: (img, label, href). cards_: [(icon, title, meta, text, (label, href))]."""
    lis = ''.join(f'<li>{t(x)}</li>' for x in items)
    vid = (f'<a class="c-event-support__video" href="{video[2]}">{img(video[0])}<span class="c-event-support__play">{ICONS["play"]}</span>'
           f'<span class="c-event-support__vlabel">{t(video[1])}</span></a>')
    cs = ''.join(f'<a class="c-rtile c-rtile--feature" href="{l[1]}"><span class="c-rtile__icon">{ICONS[ic]}</span><h4>{t(a)}</h4>'
                 f'<div class="c-event-support__meta">{t(m)}</div><p>{t(x)}</p><span class="c-link-arrow">{t(l[0])}{A}</span></a>' for ic, a, m, x, l in cards_)
    ct = f'<h3 class="c-event-support__ctitle">{t(cards_title)}</h3>' if cards_title else ''
    h = f'{pill_label(label)}<h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2><p class="c-event-support__lead">{t(lead)}</p>'
    if tile:
        tl = (f'<div class="c-event-support__tile"><h3>{t(tile[0])}</h3><p>{t(tile[1])}</p>'
              + (f'<p class="c-event-support__tlink">{link(*tile[2])}</p>' if len(tile) > 2 else '') + '</div>')
        top = f'<div class="c-event-support__grid c-event-support__grid--tile"><div class="c-event-support__side"><div>{h}</div>{tl}</div>{vid}</div>'
    else:
        top = f'<div class="c-event-support__grid"><div>{h}<ul class="c-event-support__list">{lis}</ul></div>{vid}</div>'
    inner = top + f'{ct}<div class="c-event-support__cards">{cs}</div>'
    return section('event-support', inner)

def impact_cards(items):
    """Glass cards for a parallax band aside. items: (kicker, title, text)."""
    return '<div class="c-impact-cards">' + ''.join(f'<div class="c-impact-cards__card"><span>{t(k)}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>' for k, a, b in items) + '</div>'


# Flight globe: motion in assets/js/site.js block 9. Without JS the static
# route map shows instead, and the route list is always real content.
COMPONENTS['flight-globe'] = ('Flight globe', 'HTML widget (canvas globe + script) + Heading + Text + filter Buttons + Icon List; 3 Icon Box columns; Counter widgets',
                              'Interactive globe of routes from Cairns, filtered All / Domestic / International, with connection regions and airport stats.')

def flight_globe(home, routes, regions, stats_, title, intro=None, label=None, id=None, footnote=None, fallback='flight-route-map',
                 filters=(('all', 'All'), ('dom', 'Domestic'), ('intl', 'International'))):
    """home: (lat, lon). routes: dict(name, lat, lon, type 'dom' | 'intl' | 'conn', time, meta, via=<name of hub route>).
    regions: (title, from_time, text). Connections ('conn') are drawn on the globe but not listed."""
    import json
    hub = {r['name']: i for i, r in enumerate(routes)}
    plain = lambda s: re.sub(r'<[^>]+>', '', s or '').replace('&amp;', '&')
    data = {'home': list(home), 'routes': [dict(n=plain(r['name']), lat=r['lat'], lon=r['lon'], type=r['type'],
            time='' if '[' in r.get('time', '') else plain(r.get('time', '')), via=hub.get(r.get('via'), -1), side=r.get('side', '')) for r in routes]}
    fs = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if i == 0 else "false"}">{t(l)}</button>' for i, (k, l) in enumerate(filters))
    def row(i, r):
        meta = ' &middot; '.join(x for x in (r.get('time'), r.get('meta')) if x)
        return (f'<li data-type="{r["type"]}"><button type="button" data-route="{i}"><span class="c-flight-globe__name">{t(r["name"])}</span>'
                f'<span class="c-flight-globe__meta">{t(meta)}</span></button></li>')
    li = ''.join(row(i, r) for i, r in enumerate(routes) if r['type'] != 'conn')
    rg = ''.join(f'<div class="c-flight-globe__region"><h3>{t(a)}</h3><div class="c-flight-globe__from"><small>From*</small><strong>{t(tm)}</strong></div>'
                 f'<p>{t(x)}</p></div>' for a, tm, x in regions)
    fn = f'<p class="c-flight-globe__footnote">{t(footnote)}</p>' if footnote else ''
    inner = (f'<div class="c-flight-globe__head">{pill_label(label, "light")}<h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2>'
             f'{("<p>" + t(intro) + "</p>") if intro else ""}</div>'
             f'<div class="c-flight-globe__grid"><div class="c-flight-globe__stage" data-land="{{{{root}}}}assets/js/globe-land.json">'
             f'<canvas aria-hidden="true"></canvas>{img(fallback, cls="c-flight-globe__fallback")}<span class="c-flight-globe__hint">Drag to spin the globe</span></div>'
             f'<div class="c-flight-globe__panel"><div class="c-flight-globe__filters" role="group" aria-label="Show routes">{fs}</div>'
             f'<ul class="c-flight-globe__list">{li}</ul></div></div>'
             f'<div class="c-flight-globe__regions">{rg}</div>{fn}' + _stats_inner(list(stats_), 'ruled') +
             f'<script type="application/json" class="c-flight-globe__data">{json.dumps(data, separators=(",", ":"))}</script>')
    return section('flight-globe', inner)


# Experiential Burii band (Dec 2026). Append to _build/ccc.py.
COMPONENTS['burii-band'] = ('Burii band (experiential)', 'Full-width Container (dark background, background image with Motion Effects > Vertical) + Heading + Text + chips + Buttons; 3 Image widgets with Motion Effects at different speeds; the cinders are a small canvas script in an HTML widget',
                            'Firelit Burii band: the fire-table photo moves slowly behind the copy, glowing cinders (the same canvas animation as the Burii page) drift up from a warm glow and three dish photos float at different speeds. Photos stack in a row on mobile; nothing moves with reduced motion.')

def burii_band(title, text, img_, dishes, chips=None, btns=None, label=None, id=None):
    """dishes: 3 photo names that float on the right (decorative)."""
    ch = ('<div class="c-burii-band__chips">' + ''.join(f'<span>{t(c)}</span>' for c in chips) + '</div>') if chips else ''
    fl = ''.join(f'<div class="c-burii-band__dish c-burii-band__dish--{i + 1}" data-speed="{sp}">{img(d, "")}</div>'
                 for i, (d, sp) in enumerate(zip(dishes, (0.12, 0.22, 0.32))))
    inner = (f'<div class="c-burii-band__bg">{img(img_, "")}</div><div class="c-burii-band__glow" aria-hidden="true"></div><div class="c-burii-band__embers" data-count="70" aria-hidden="true"></div>'
             f'<div class="l-container c-burii-band__inner"><div class="c-burii-band__copy">'
             + (f'<span class="c-burii-band__label">{t(label)}</span>' if label else '') + f'<h2>{t(title)}</h2><p>{t(text)}</p>{ch}'
             f'{buttons(btns, ("primary", "link-light")) if btns else ""}</div><div class="c-burii-band__dishes" aria-hidden="true">{fl}</div></div>')
    return section('burii-band', inner, container=False, id=id)


# --- Give back: scroll-driven turtle, reef and rainforest (Dec 2026) -------
COMPONENTS['give-back'] = ('Give back (turtle, reef, rainforest)', 'Full-width Container: a sky strip (HTML widget with the land SVG) above an ocean Container (Heading + Text + Buttons, and an HTML widget with the path SVG and script)',
                           'Land-and-sea cross-section. A sea turtle swims up as you scroll, the reef comes back to colour as it arrives, and a rainforest tree grows on the shore at the end. Reduced motion shows the finished scene.')

_TURTLE = ('<g class="c-give-back__turtle"><ellipse class="c-give-back__shadow" cx="6" cy="10" rx="30" ry="36"/>'
           '<path class="c-give-back__fl c-give-back__fl--l" d="M-14 -10 C-36 -22 -58 -12 -66 6 C-50 2 -32 0 -15 2 Z"/>'
           '<path class="c-give-back__fl c-give-back__fl--r" d="M14 -10 C36 -22 58 -12 66 6 C50 2 32 0 15 2 Z"/>'
           '<path class="c-give-back__bf c-give-back__bf--l" d="M-12 16 C-24 20 -30 32 -26 40 C-18 34 -10 28 -6 22 Z"/>'
           '<path class="c-give-back__bf c-give-back__bf--r" d="M12 16 C24 20 30 32 26 40 C18 34 10 28 6 22 Z"/>'
           '<ellipse cx="0" cy="-33" rx="9" ry="11" fill="#6FB892"/><circle cx="-4" cy="-37" r="1.8" fill="#041434"/><circle cx="4" cy="-37" r="1.8" fill="#041434"/>'
           '<ellipse cx="0" cy="2" rx="22" ry="28" fill="#2F6F57" stroke="#CFE9D9" stroke-width="2"/>'
           '<path d="M0 -20 L9 -12 L9 0 L0 8 L-9 0 L-9 -12 Z M0 8 L8 16 L0 24 L-8 16 Z M9 -12 L19 -8 M9 0 L20 6 M-9 -12 L-19 -8 M-9 0 L-20 6 M8 16 L15 20 M-8 16 L-15 20" '
           'fill="#4F9A76" stroke="#CFE9D9" stroke-width="1.4" stroke-linejoin="round"/></g>')

# Coral reef patch (sits on a sandy rise around the reef stop). Each piece grows and colours in turn.
_REEF = ('<g class="c-give-back__reef" transform="translate(400 460) scale(1.3) translate(-400 -460)">'
         '<path d="M300 470 C320 430 360 418 400 420 C440 418 470 432 490 470 Z" fill="#0E5D86" opacity=".55"/>'
         '<path d="M318 470 C336 446 370 438 400 440 C432 438 458 448 474 470 Z" fill="#E9D8A6" opacity=".35"/>'
         '<g class="c-give-back__coral" style="--d:0s"><path d="M338 444 v-26 M338 430 l-10 -12 M338 426 l9 -14 M328 418 l-4 -8 M347 412 l4 -8" stroke="#FF7A59" stroke-width="5" stroke-linecap="round" fill="none"/></g>'
         '<g class="c-give-back__coral" style="--d:.12s"><circle cx="372" cy="430" r="15" fill="#F4A259"/><path d="M360 428 q6 -8 12 0 t12 0 M362 436 q5 -6 10 0 t10 0" stroke="#C9692C" stroke-width="2" fill="none"/></g>'
         '<g class="c-give-back__coral" style="--d:.24s"><path d="M404 438 C396 410 384 398 392 384 C404 396 404 412 410 420 C414 402 420 390 432 386 C432 402 422 418 418 438 Z" fill="#B65FCF"/></g>'
         '<g class="c-give-back__coral" style="--d:.36s"><path d="M446 442 C446 420 436 404 442 396 M446 424 C454 414 462 410 466 400 M446 432 C438 424 430 424 428 414" stroke="#FFB4C6" stroke-width="6" stroke-linecap="round" fill="none"/></g>'
         '<g class="c-give-back__coral" style="--d:.48s"><ellipse cx="420" cy="446" rx="12" ry="7" fill="#58C4B4"/><ellipse cx="356" cy="452" rx="9" ry="5" fill="#FF7A59"/><ellipse cx="462" cy="452" rx="8" ry="5" fill="#F4A259"/></g>'
         '<g class="c-give-back__fish"><path d="M0 0 c6 -6 14 -6 18 0 c-4 6 -12 6 -18 0 z M18 0 l6 -5 v10 z" fill="#FFD166"/></g>'
         '</g>')

def _tree(x, y, s, cls=''):
    return (f'<g class="c-give-back__tree {cls}" transform="translate({x} {y}) scale({s})"><g class="c-give-back__grow">'
            '<path d="M-5 0 C-4 -24 -6 -46 -2 -66 L4 -66 C6 -46 5 -24 6 0 Z" fill="#7A5230"/>'
            '<path d="M0 -40 C-10 -48 -20 -50 -26 -58 M2 -50 C12 -58 20 -60 26 -70" stroke="#7A5230" stroke-width="4" stroke-linecap="round" fill="none"/>'
            '<circle cx="-24" cy="-72" r="22" fill="#2F8F57"/><circle cx="24" cy="-80" r="24" fill="#2F8F57"/><circle cx="0" cy="-96" r="30" fill="#3FA66A"/>'
            '<circle cx="-12" cy="-104" r="16" fill="#57BF7E"/><circle cx="16" cy="-94" r="12" fill="#57BF7E"/></g></g>')

def give_back(title, text, stops, label=None, btns=None, id=None, light=False):
    """stops: 3 x (title, text): sea (turtle care), reef, land (rainforest).
    One scene SVG (viewBox 640 x 760): land and sky above y=190, sea below. On desktop the band pins
    while you scroll: the turtle swims up past the reef to the shore, then the rainforest grows."""
    path = 'M20 540 C80 520 100 450 150 430 C220 400 320 420 400 380 C470 345 470 170 530 100 C555 70 575 40 592 18'
    pts = [(150, 430), (400, 380)]
    marks = ''.join(f'<g class="c-give-back__mark" data-stop="{i + 1}" transform="translate({x} {y})"><circle r="22" class="c-give-back__halo"/><circle r="9"/></g>' for i, (x, y) in enumerate(pts))
    def card(i, extra=''):
        a, b = stops[i]
        return f'<div class="c-give-back__stop c-give-back__stop--{i + 1}{extra}" data-stop="{i + 1}"><b>{i + 1:02d}</b><h3>{t(a)}</h3><p>{t(b)}</p></div>'
    bubbles = ''.join(f'<i style="left:{l}%;animation-delay:{d}s;--s:{s}px"></i>' for l, d, s in
                      ((8, 0, 10), (22, 2.4, 6), (47, 1.1, 8), (63, 3.2, 12), (78, .6, 7), (91, 2, 9), (35, 4, 5),
                       (14, 5.2, 7), (55, 4.6, 6), (70, 1.8, 9), (85, 5.8, 5), (40, 2.9, 11)))
    land = ('<g class="c-give-back__landg">'
            '<path d="M410 190 C440 176 470 150 520 142 C600 132 700 130 1400 128 L1400 192 L410 192 Z" fill="#E7D7A4"/>'
            '<path d="M450 192 C480 170 505 152 540 146 C620 136 720 134 1400 132 L1400 192 Z" fill="#3E8E5A"/>'
            '<path d="M600 140 C640 120 700 112 760 122 C820 110 900 110 1400 116 L1400 150 L600 150 Z" fill="#2F6F4B"/>'
            '<g fill="#2F6F4B"><circle cx="800" cy="106" r="20"/><circle cx="836" cy="98" r="26"/><circle cx="880" cy="104" r="22"/><circle cx="930" cy="100" r="26"/><circle cx="990" cy="106" r="22"/></g>'
            + _tree(566, 146, 1.15, 'c-give-back__tree--main') + _tree(626, 140, .7) + _tree(512, 152, .5) + _tree(690, 133, .8) + _tree(752, 130, .6) +
            '<g class="c-give-back__sprout"><path d="M478 166 v-12 M478 158 c-6 -6 -10 -4 -12 -8 M478 156 c6 -6 10 -6 12 -10" stroke="#3FA66A" stroke-width="3" stroke-linecap="round" fill="none"/></g>'
            '<path class="c-give-back__waterline" d="M-1400 190 H1400"/></g>')
    sea = (f'<g transform="translate(0 190)">{_REEF}<path class="c-give-back__trail" d="{path}"/><path class="c-give-back__swum" d="{path}"/>{marks}'
           f'<g class="c-give-back__mover" transform="translate(295 400) rotate(70) scale(1.35)">{_TURTLE}</g></g>')
    scene = f'<svg class="c-give-back__svg" viewBox="0 0 640 760" aria-hidden="true">{land}{sea}</svg>'
    inner = (f'<div class="c-give-back__pin"><span class="c-give-back__sun"></span><span class="c-give-back__cloud"></span><span class="c-give-back__cloud c-give-back__cloud--2"></span>'
             f'<div class="c-give-back__water"><div class="c-give-back__rays"></div><div class="c-give-back__bubbles">{bubbles}</div></div>'
             f'<div class="l-container c-give-back__inner">'
             f'<div class="c-give-back__scene">{scene}{card(0)}{card(1)}{card(2, " c-give-back__stop--land")}</div>'
             f'<div class="c-give-back__copy">{pill_label(label, None if light else "light")}<h2>{t(title)}</h2>'
             f'<p class="c-give-back__lead">{t(text)}</p>{buttons(btns, ("primary", "link" if light else "link-light"))}</div>'
             f'<div class="c-give-back__list">{card(0)}{card(1)}{card(2)}</div>'
             f'</div></div>')
    return section('give-back', inner, cls='c-give-back--light' if light else '', container=False, id=id)


# Shared copy for the turtle, reef and rainforest give-back story (Why Cairns photo cards, Community engagement animation)
GIVE_BACK_TITLE = 'Moments your delegates will remember.'
GIVE_BACK_TEXT = ('Cairns gives delegates real ways to engage with the region, from protecting sea turtles to replanting reef and rainforest. '
                  'Meaningful experiences that stay with them long after the event.')
GIVE_BACK_STOPS = [('Turtle Rehabilitation Centre', 'The Cairns Convention Centre is a supporter of the Cairns Turtle Rehabilitation Centre (CTRC) and funds the rehabilitation of a turtle every year.'),
                   ('Reef restoration', 'Help restore the Great Barrier Reef, contributing to coral recovery, reef monitoring and science-led conservation.'),
                   ('Ecosystem regeneration', 'Connect your delegates to nature and leave a lasting legacy through Business Events Cairns&rsquo; program, in partnership with Reforest.')]

COMPONENTS['impact-cards'] = ('Impact photo cards', 'Container: Heading + Text, then a 3-column grid of Image + Heading + Text, then Buttons',
                              'A calm white section with three photo cards: turtle care, reef restoration and rainforest regeneration.')

def impact_cards(title, text, items, btns=None, label=None, id=None):
    """items: (img, title, text). Simple photo cards on white; the animated version is give_back()."""
    cards_ = ''.join(f'<article class="c-impact-cards__card"><div class="c-impact-cards__img">{img(im)}</div><h3>{t(a)}</h3><p>{t(b)}</p></article>' for im, a, b in items)
    inner = (head(title, text, label=label) + f'<div class="c-impact-cards__grid">{cards_}</div>'
             + (f'<div class="c-impact-cards__cta">{buttons(btns, ("primary", "outline"))}</div>' if btns else ''))
    return section('impact-cards', inner, id=id)

COMPONENTS['venue-hero'] = ('Venue hero', 'Full-width Container (background image, min height ~80vh, bottom gradient) + Heading + Text bottom left, outline Button box bottom right',
                            'Full-bleed photo of the Centre with the heading and copy along the bottom and a boxed link on the right.')

def venue_hero(title, text, img_, btn_=None, label=None, id=None, aside=''):
    """btn_: (label, href) shown as an outlined box. aside: html overlaid on the right (e.g. rooms_overlay)."""
    cta = f'<a class="c-venue-hero__cta" href="{btn_[1]}">{t(btn_[0])}{A}</a>' if btn_ else ''
    inner = (f'<div class="c-venue-hero__bg">{img(img_)}</div><div class="l-container c-venue-hero__inner{" c-venue-hero__inner--aside" if aside else ""}">'
             f'<div class="c-venue-hero__copy">{pill_label(label, "light")}<h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2><p>{t(text)}</p>'
             f'{cta if aside else ""}</div>{"" if aside else cta}{aside}</div>')
    return section('venue-hero', inner, container=False)

def rooms_overlay(rooms, active, title='Rooms and spaces', intro=None, all_link=None, id=None):
    """Compact glass room browser for a hero overlay. Uses the shared [data-tabs] script (site.js block 2)."""
    tabs = panels = ''
    for r in rooms:
        pid = 'ov-room-' + slug(r['name']); sel = r['name'] == active
        tabs += (f'<button role="tab" id="tab-{pid}" aria-controls="{pid}" aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}" '
                 f'type="button">{t(r["name"])}</button>')
        caps = ''.join(f'<li><span>{a}</span><strong>{t(b)}</strong></li>' for a, b in r.get('caps', []))
        panels += (f'<div class="c-rooms-overlay__panel" role="tabpanel" id="{pid}" aria-labelledby="tab-{pid}"{"" if sel else " hidden"}>'
                   f'<div class="c-rooms-overlay__media">{img(r["img"])}</div><div class="c-rooms-overlay__row"><h4>{t(r["name"])}</h4>'
                   f'<span>{t(r["cap"])} guests</span></div><ul class="c-rooms-overlay__caps">{caps}</ul>{link("View space", r.get("href", "#"))}</div>')
    ft = f'<div class="c-rooms-overlay__all">{link(*all_link)}</div>' if all_link else ''
    return (f'<div class="c-rooms-overlay"{(" id=" + chr(34) + id + chr(34)) if id else ""}><h3>{t(title)}</h3>{("<p>" + t(intro) + "</p>") if intro else ""}'
            f'<div data-tabs><div class="c-rooms-overlay__tabs" role="tablist" aria-label="Spaces">{tabs}</div>{panels}</div>{ft}</div>')


COMPONENTS['blue-tile'] = ('Blue tile', 'Container (blue background, rounded) + Heading + Text + text link',
                           'A single blue tile with a heading, one line of copy and a link.')

def blue_tile(title, text, link_, id=None, img_=None):
    media = f'<div class="c-blue-tile__media">{img(img_)}</div>' if img_ else ''
    inner = (f'<div class="c-blue-tile__box{" c-blue-tile__box--img" if img_ else ""}"><div class="c-blue-tile__copy"><h2{(" id=" + chr(34) + id + chr(34)) if id else ""}>{t(title)}</h2><p>{t(text)}</p>'
             + f'<p class="c-blue-tile__cta">{link(*link_)}</p></div>' + media + '</div>')
    return section('blue-tile', inner)


# ==========================================================================
# Experiential Rooms and spaces components (Dec 2026)
# building-tour, space-finder, space-rail, vr-portal, download-cards
# Motion and interaction: assets/js/site.js block 11. Content renders
# without JS; motion is off under prefers-reduced-motion.
# ==========================================================================
import json as _json
COMPONENTS.update({
  'building-tour':  ('Building tour (3D model)', 'Container (2 columns): left Loop Grid / list of Rooms CPT titles; right Container Sticky (top 110) with the model Image, hotspot pins and a card. Small JS (block 11) zooms and fills the card',
                     'List of spaces beside a sticky 3D model. Scrolling the list (or clicking a space or pin) zooms the model to that space, lights its pin and fills a card with photo, capacities and link. Mobile: model and card above the list, no zoom.'),
  'space-finder':   ('Space finder (slider)', 'Container: navy panel with a range slider (HTML widget), layout buttons and a CTA; results as a Loop Grid of Rooms CPT with capacity fields in data- attributes',
                     'Guest slider (10 to 2,500+) and layout buttons. Spaces that fit move up and light up with a capacity bar and your number marked; the rest fade back. Passes the number to the enquiry form.'),
  'space-rail':     ('Space rail', 'Loop Carousel of Rooms CPT (photo, name, capacity), staggered heights, arrows and a progress bar',
                     'A drag/swipe row of every space with staggered cards, arrows and a progress line.'),
  'vr-portal':      ('VR portal', 'Full-width dark Container, circular masked Image with Motion Effects > Scale on scroll, centred Heading, Text and Button',
                     'A circular window into the 360 tour that opens out to fill the screen as you scroll, then launches the tour.'),
  'download-cards': ('Download cards', 'Container with 3 Icon Box widgets linking to files (Media Library PDFs)',
                     'Three bordered download cards with a PDF badge, title and description.'),
})

def building_tour(spaces, model, title, intro=None, label=None, id='explore-the-building', hint='Scroll or tap a space'):
    """spaces: dict(name, img, cap, rows=[(layout, value)], text, href) plus either x/y (pin position, % of the model image)
    or areas: [[(x, y), ...], ...] clickable shapes in % of the model image; the pin then sits in the middle of the largest shape."""
    def _centroid(p):
        a = cx = cy = 0
        for k in range(len(p)):
            (x1, y1), (x2, y2) = p[k], p[(k + 1) % len(p)]; c = x1 * y2 - x2 * y1; a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
        return abs(a / 2), cx / (3 * a), cy / (3 * a)
    for s in spaces:
        if s.get('areas') and 'x' not in s:
            _, x, y = max(_centroid(p) for p in s['areas'])
            s['x'], s['y'] = round(x, 1), round(y, 1)
    items = ''.join(f'<button type="button" class="c-building-tour__item{" is-active" if i == 0 else ""}" data-i="{i}" data-cap="{attr(t(s["cap"]))}" '
                    f'data-text="{attr(s["text"])}" data-href="{attr(s.get("href", "#"))}" data-rows="{attr(_json.dumps([[k, t(v)] for k, v in s["rows"]]))}">'
                    f'<span class="c-building-tour__num">{i + 1:02d}</span><span><b>{t(s["name"])}</b><small>{t(s["cap"])}</small></span></button>' for i, s in enumerate(spaces))
    pins = ''.join(f'<span class="c-building-tour__pin{" is-active" if i == 0 else ""}" data-i="{i}" style="left:{s["x"]}%;top:{s["y"]}%"><i>{t(s["name"])}</i></span>' for i, s in enumerate(spaces))
    shapes = ''.join(f'<polygon class="c-building-tour__area{" is-active" if i == 0 else ""}" data-i="{i}" points="{" ".join(f"{x},{y}" for x, y in p)}"><title>{t(s["name"])}</title></polygon>'
                     for i, s in enumerate(spaces) for p in s.get('areas', []))
    areas = f'<svg class="c-building-tour__areas" viewBox="0 0 100 100" preserveAspectRatio="none">{shapes}</svg>' if shapes else ''
    pre = '<div class="c-building-tour__pre" hidden>' + ''.join(img(s['img'], '') for s in spaces) + '</div>'
    s0 = spaces[0]
    card = (f'<div class="c-building-tour__card">{img(s0["img"], "")}<div class="c-building-tour__card-body"><b class="c-building-tour__cap">{t(s0["cap"])}</b>'
            f'<h3>{t(s0["name"])}</h3><p>{t(s0["text"])}</p><div class="c-building-tour__caps">'
            + ''.join(f'<div><strong>{t(v)}</strong><span>{t(k)}</span></div>' for k, v in s0['rows']) +
            f'</div>{link("View space", s0.get("href", "#"))}</div></div>')
    stage = (f'<div class="c-building-tour__stage"><div class="c-building-tour__model">{img(model, "3D model of Cairns Convention Centre")}{areas}{pins}</div>'
             f'{card}{pre}<span class="c-building-tour__hint">{t(hint)}</span></div>')
    inner = head(title, intro, label=label) + f'<div class="c-building-tour__grid"><div class="c-building-tour__list">{items}</div>{stage}</div>'
    return section('building-tour', inner, id=id)

FINDER_LAYOUTS = ['banquet', 'theatre', 'cocktail', 'classroom', 'boardroom']

def space_finder(rooms, title='Find your space', intro='Slide to your numbers and choose a layout. Spaces that fit light up.', guests=320, layout='banquet',
                 cta=('Enquire for these dates', '@contact/sales-enquiry'), label=None, id='find-your-space'):
    """rooms: dict(name, img, href, banquet, theatre, cocktail, classroom, boardroom). 0 = layout not offered."""
    lb = ''.join(f'<button type="button" data-layout="{l}" aria-pressed="{"true" if l == layout else "false"}">{l.capitalize()}</button>' for l in FINDER_LAYOUTS)
    mx = max(r.get(layout, 0) for r in rooms) * 1.08 or 1
    rows = ''
    for r in rooms:
        c = r.get(layout, 0); ok = c >= guests
        rows += (f'<div class="c-space-finder__room{"" if ok else " is-out"}" ' + ' '.join(f'data-{l}="{r.get(l, 0)}"' for l in FINDER_LAYOUTS) + '>'
                 f'{img(r["img"], "")}<div><h3>{t(r["name"])}</h3><div class="c-space-finder__bar"><b style="width:{c / mx * 100:.0f}%"></b><i style="left:{guests / mx * 100:.0f}%"></i></div>'
                 f'<div class="c-space-finder__meta">{c:,} {layout}</div></div>'
                 f'<span class="c-space-finder__tag">{"Fits " + str(guests) if ok else "Too small"}</span>{link("View", r.get("href", "#"))}</div>')
    n = sum(1 for r in rooms if r.get(layout, 0) >= guests)
    panel = (f'<div class="c-space-finder__panel"><label for="sf-range">Guests</label><div class="c-space-finder__big"><output for="sf-range">{guests}</output><span>people</span></div>'
             f'<div class="c-space-finder__range"><b></b><i></i><input id="sf-range" type="range" min="0" max="1000" value="628" aria-label="Number of guests"></div>'
             f'<div class="c-space-finder__scale"><span>10</span><span>2,500+</span></div><span class="c-space-finder__lab">Layout</span><div class="c-space-finder__layouts">{lb}</div>'
             f'<div class="c-space-finder__count"><b>{n} spaces</b> fit {guests} guests at {layout}.</div>{btn(cta[0], cta[1])}'
             f'<p class="c-space-finder__note">Capacities indicative <span class="tbc">[to confirm]</span></p></div>')
    inner = head(title, intro, label=label) + f'<div class="c-space-finder__grid" data-guests="{guests}">{panel}<div class="c-space-finder__results">{rows}</div></div>'
    return section('space-finder', inner, id=id)

def space_rail(rooms, title, intro=None, label=None, id='all-spaces'):
    """rooms: dict(name, img, cap, href)."""
    cards_ = ''.join(f'<a class="c-space-rail__card" href="{attr(r.get("href", "#"))}">{img(r["img"], "")}<div><h3>{t(r["name"])}</h3><span>{t(r["cap"])}</span></div></a>' for r in rooms)
    nav = (f'<div class="c-space-rail__nav"><button type="button" class="c-space-rail__prev" aria-label="Previous spaces">{A}</button>'
           f'<button type="button" class="c-space-rail__next" aria-label="Next spaces">{A}</button></div>')
    hd = head(title, intro, label=label)
    inner = (f'<div class="l-container"><div class="c-space-rail__head">{hd}{nav}</div></div>'
             f'<div class="c-space-rail__track" tabindex="0" aria-label="{attr(title)}">{cards_}</div><div class="l-container"><div class="c-space-rail__progress"><b></b></div></div>')
    return section('space-rail', inner, container=False, id=id)

def vr_portal(title, text, img_, label, btn_, id='virtual-tour'):
    inner = (f'<div class="c-vr-portal__window">{img(img_, "")}</div><div class="c-vr-portal__ring" aria-hidden="true"></div>'
             f'<div class="c-vr-portal__copy"><span class="c-vr-portal__play" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z"/></svg></span>'
             f'{pill_label(label, "light")}<h2>{t(title)}</h2><p>{t(text)}</p>{btn(btn_[0], btn_[1])}</div>')
    return section('vr-portal', inner, container=False, id=id)

def download_cards(items, title, intro=None, label=None, id='floorplans-and-capacities'):
    """items: (title, text, href, badge)."""
    cs = ''.join(f'<a class="c-download-cards__card" href="{attr(h)}"><span class="c-download-cards__badge">{t(b)}</span><div><h3>{t(a)}</h3><p>{t(x)}</p></div></a>' for a, x, h, b in items)
    return section('download-cards', head(title, intro, label=label) + f'<div class="c-download-cards__grid">{cs}</div>', id=id)


# ==========================================================================
# Experiential Menus components (Dec 2026)
# hero-immersive, intro-points, provenance, chef-statement, drift-gallery
# The page also uses existing panels, parallax-band (Plan kit), burii-band
# (Burii kit), faq, tip-band and enquiry. Motion: site.js block 12.
# ==========================================================================
COMPONENTS.update({
  'hero-immersive': ('Immersive photo hero', 'Full-height Container with background image (Motion Effects > Vertical, slow), navy gradient overlay, eyebrow, H1, intro and a CSS scroll cue',
                     'Full-bleed food photography with slow parallax under a navy wash; headline bottom-left and an animated scroll cue.'),
  'intro-points':   ('Intro with three points', 'Container (2 columns: Heading / Text) + 3 columns with an orange top border, bold title and text',
                     'Confident intro line beside a lead paragraph, then three provenance points with orange top rules.'),
  'provenance':     ('Provenance (photo proof)', 'Container (2 columns): Heading, Text, Button / Image with caption; 3 sand tiles below',
                     'Sourcing story beside a real photo of the chef in the growing rows (with caption), then three tiles.'),
  'chef-statement': ('Chef statement', 'Teal Container (2 columns): 4:5 portrait Image / eyebrow, very large Heading with one word in orange, Text and quote',
                     'Big typographic moment: "Simple. Fresh. Local." beside the Executive Chef portrait.'),
  'drift-gallery':  ('Drifting gallery', 'Two image rows (Image Carousel or HTML widget) moved horizontally in opposite directions on scroll',
                     'Two rows of food photography that drift in opposite directions as you scroll. Swipeable on mobile, still with reduced motion.'),
})

def hero_immersive(title, intro, img_, label=None, cue='Scroll'):
    inner = (f'<div class="c-hero-immersive__bg">{img(img_, None, eager=True)}</div><div class="c-hero-immersive__shade"></div>'
             f'<div class="l-container c-hero-immersive__copy">{(chr(60) + "span class=" + chr(34) + "c-hero-immersive__label" + chr(34) + ">" + t(label) + "</span>") if label else ""}<h1>{t(title)}</h1><p>{t(intro)}</p></div>'
             + (f'<span class="c-hero-immersive__cue" aria-hidden="true"><i></i>{t(cue)}</span>' if cue else ''))
    return section('hero-immersive', inner, container=False)

def intro_points(title, text, points, label=None, id=None):
    """points: [(title, text)] or [(title, text, icon)]; icon is an ICONS key, or 'pa:<cat>' for a produce-map food icon."""
    def ic(k):
        if not k: return ''
        svg = _pa_icon(k[3:]) if k.startswith('pa:') else ICONS[k]
        return f'<span class="c-intro-points__icon">{svg}</span>'
    pts = ''.join(f'<div>{ic(p[2] if len(p) > 2 else None)}<b>{t(p[0])}</b>{t(p[1])}</div>' for p in points)
    inner = (f'<div class="c-intro-points__top"><div>{pill_label(label) if label else ""}<h2>{t(title)}</h2></div><p class="c-intro-points__lead">{t(text)}</p></div>'
             f'<div class="c-intro-points__grid">{pts}</div>')
    return section('intro-points', inner, id=id)

def provenance(title, text, btn_, img_, caption, tiles, label=None, id=None):
    """tiles: [(title, text)]."""
    tl = ''.join(f'<div class="c-provenance__tile"><b>{t(a)}</b>{t(b)}</div>' for a, b in tiles)
    inner = (f'<div class="c-provenance__grid"><div>{pill_label(label) if label else ""}<h2>{t(title)}</h2>{"".join(f'<p class="c-provenance__lead">{t(x)}</p>' for x in (text if isinstance(text, list) else [text]))}'
             f'{btn(btn_[0], btn_[1]) if btn_ else ""}</div><figure class="c-provenance__photo">{img(img_)}{f"<figcaption>{t(caption)}</figcaption>" if caption else ""}</figure></div>'
             + (f'<div class="c-provenance__tiles">{tl}</div>' if tl else ''))
    return section('provenance', inner, id=id)

def chef_statement(words, text, quote, img_, label=None, id=None, title=None):
    """words: e.g. ['Simple.', 'Fresh.', 'Local.']; the middle word shows in orange.
    title: optional heading; the words then show as a sub-heading under it."""
    h = ' '.join(f'<span>{t(w)}</span>' if i == 1 else t(w) for i, w in enumerate(words))
    head = f'<h2>{t(title)}</h2><p class="c-chef-statement__sub">{h}</p>' if title else f'<h2>{h}</h2>'
    inner = (f'<div class="c-chef-statement__grid"><div class="c-chef-statement__photo">{img(img_)}</div>'
             f'<div>{pill_label(label) if label else ""}{head}<p class="c-chef-statement__lead">{t(text)}</p>'
             f'{f"<blockquote>{t(quote)}</blockquote>" if quote else ""}</div></div>')
    return section('chef-statement', inner, id=id)

def drift_gallery(row_a, row_b, title, label=None, id=None):
    ra = ''.join(img(p, '') for p in row_a); rb = ''.join(img(p, '') for p in row_b)
    head = f'<div class="l-container c-drift-gallery__head">{pill_label(label) if label else ""}<h2>{t(title)}</h2></div>' if title else ''
    inner = (f'{head}'
             f'<div class="c-drift-gallery__row c-drift-gallery__row--a">{ra}</div><div class="c-drift-gallery__row c-drift-gallery__row--b">{rb}</div>')
    return section('drift-gallery', inner, container=False, id=id)
