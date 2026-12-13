# Aviral Vishesh Goel — personal website

A small static portfolio with research projects, blog posts, and a CV. It builds with Python's standard library, without package installation.

## Run locally

```sh
python3 build.py
python3 -m http.server 8000 --directory dist
```

Open `http://localhost:8000`.

## Update content

- **Research:** edit `content/projects.json`. Each object creates a detail page and a card on the research index. Keep each `slug` unique.
- **Blog:** copy `content/posts/_template.md` to a new Markdown file, add the title, date, summary, and body, then rebuild. Files beginning with `_` are not published.
- **CV:** replace `assets/Aviral_Vishesh_Goel_CV.pdf` with the latest PDF and rebuild.
- **Page copy and layout:** edit `simple_layout.py` and `assets/style.css`.

`dist/` contains the generated website. Run `python3 build.py` after every source change.

## Privacy

The CV includes a phone number. Review its contents before making this repository or a deployment public.

The original ChatGPT Site has its own deployment configuration. This repository is a portable copy of the website source and generated files.
