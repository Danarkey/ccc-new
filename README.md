# Cairns Convention Centre website build

A working HTML/CSS build of the approved Cairns Convention Centre website mockups, organised as reusable components so it can be rebuilt in WordPress with Elementor. This is not the live site.

- Site: https://danarkey.github.io/ccc-new/
- Canvas (viewer): https://danarkey.github.io/ccc-new/viewer/

The site is the `docs/` folder, published with GitHub Pages from the `main` branch. Push to `main` and the preview updates in a minute or two.

- `docs/index.html` and the section folders: the 52 pages, with real text, working navigation and mobile layouts.
- `docs/canvas.html`: every page side by side by section, with the mockups, component outlines, tokens and Elementor notes. Not linked from the site's navigation. `docs/viewer/` redirects to it.
- `docs/components.html`: the component library (style guide).
- `docs/mockups/`: the approved PNG mockups at full size.
- `docs/_build/`: the generator. See `docs/README.md` for how to change copy and rebuild.

Every page is marked `noindex, nofollow`, so it stays out of search results. Anyone with the link can still open it.

## Run it locally

```
cd docs
python3 -m http.server 8000
```

Then open http://localhost:8000 for the site or http://localhost:8000/canvas.html for the canvas.
