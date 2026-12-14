# Aviral Vishesh Goel — personal site

A one-page portfolio built with Python's standard library. [View the website](https://aviralvgoel.github.io/).

## Edit

- Homepage text and navigation: `simple_layout.py`
- Research projects: `content/projects.json`
- Notes and presentations: add files to `assets/notes/` and labels to `MATERIALS` in `simple_layout.py`
- Photo and CV: replace `assets/aviral-portrait.webp` or `assets/Aviral_Vishesh_Goel_CV.pdf`
- Appearance: `assets/style.css`

Run `python3 build.py` to generate `dist/`, then `python3 -m http.server 8000 --directory dist` to preview at `http://localhost:8000/`. GitHub Actions builds and publishes `dist/` on each push to `main`. Edit source files rather than generated output.
