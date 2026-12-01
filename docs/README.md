# Cairns Convention Centre: local website build

A working HTML/CSS version of the approved mockups, built from reusable components so it can be rebuilt in WordPress with Elementor. It follows `PLAN.md` in the pack.

## Open it

**Online:** https://danarkey.github.io/ccc-new/ is the site. The canvas is at https://danarkey.github.io/ccc-new/viewer/ (or `canvas.html`). It isn't linked from the site's navigation.

**Locally:** double-click `Open website canvas.command`. It starts a small local server from this folder and opens the canvas in your browser. Leave the Terminal window open while you look; close it when you're done.

(The first time, macOS may say the file is from an unidentified developer. Right-click it, choose **Open**, then **Open** again.)

**Without the server:** double-click `canvas.html` or `index.html`. Everything works except the full-size mockup swap in the canvas, which then uses the smaller copies.

The full-size mockup PNGs live in `mockups/` inside this folder.

## What's here

| File or folder | What it is |
|---|---|
| `canvas.html` | The website canvas: every page side by side by section, like the A3 exports, but live. Compare against the mockups, outline components and see what each one becomes in Elementor. `viewer/` is a short link to it. |
| `mockups/` | The approved PNG mockups at full size, used by the canvas's Mockups, Side by side and Overlay views. |
| `index.html` and the section folders (`plan/`, `visit/`, `whats-on/`, `about/`, `news-media/`, `contact/`) | The 52 pages, with real text, working navigation and mobile layouts. |
| `components.html` | The component library (style guide). Sign-off point before pages are rebuilt. |
| `COMPONENTS.md` | Every component, its CSS class, the Elementor element it becomes and how many pages use it. |
| `assets/css/tokens.css` | All colours, fonts, sizes, spacing and radii, named like Elementor's globals. |
| `assets/css/components.css` | One block per component, all values from the tokens. |
| `assets/js/site.js` | The only script: mobile menu, tabs, filters, view toggle and the space finder. Accordions use plain HTML. |
| `assets/img/photos/` | The pack photos, renamed and resized to 1600px. Working images only. |
| `assets/img/brand/` | Logo and partner logos cropped from the mockups as stand-ins. **Swap these for the supplied logo files.** |
| `_build/` | The generator. Page copy lives in `pages_*.py`, components in `ccc.py`. |

## The canvas

- **Site map:** all pages grouped by section. Drag or scroll to pan, Ctrl/Cmd + scroll (or pinch) to zoom, double-click a page to zoom in. Pages load live once you zoom in.
- **Desktop / 1086 / Tablet / Mobile:** the width each page is shown at. 1086 is the mockups' own width.
- **Build / Mockups / Side by side / Overlay:** what to show. Overlay lays the mockup over the build at 50% so differences stand out; tick *Difference* for a stricter check.
- **Components:** outlines every section. Click a page, then an outline, to see its Elementor equivalent and where else it's used.
- **Components tab:** each component on its own, with usage counts. **Tokens tab:** colours, type and spacing plus an Elementor set-up checklist.
- Links can be shared: the address bar keeps the page, width and view.

## Content rules followed

- Copy typed from the mockups. Anything in **[square brackets]** is placeholder copy and shows with an orange tint on the page.
- One H1 per page, headings in order, alt text on every image, keyboard focus states, mobile layouts at Elementor's breakpoints (1024px and 767px).
- The grey "Concept only" lines are the designer notes from the mockups. They carry `data-note` so they're easy to strip.

## Changing things

Edit the copy in `_build/pages_*.py` or a component in `_build/ccc.py`, then run:

```
python3 _build/build.py
```

Thumbnails and component positions for the canvas come from an optional step (needs Python Playwright and the local server running on port 8765):

```
python3 -m http.server 8765 &
python3 _build/measure.py
python3 _build/build.py
```

If you edit the HTML files directly instead, the canvas still shows your changes when you zoom in (live pages); only the zoomed-out thumbnails will be out of date.

## Still to confirm (from PLAN.md section 8)

Colour scheme and font sign-off, logo files, who builds the WordPress site and the Elementor Pro licence, the event data source, where forms and the newsletter go, the VR tour / produce map / capacity tools, final photos and alt text, and the documents behind each resource tile.
