# Aviral Vishesh Goel — personal site

This one-page site is generated with Python's standard library. Run `python3 build.py` to refresh `dist/`. The top navigation jumps to sections on the homepage.

## Updating content

- **Research:** edit `content/projects.json`. Each object creates an expandable project on the homepage. Keep each `slug` unique.
- **Blog:** copy `content/posts/_template.md` to a new Markdown file, fill its title, date, summary, and body, then rebuild. Posts expand inline on the homepage. Filenames beginning with `_` are not published.
- **Notes & presentations:** replace or add PDFs and ZIP files in `assets/notes/`, and update `MATERIALS` in `simple_layout.py` for their homepage labels.
- **CV:** replace `assets/Aviral_Vishesh_Goel_CV.pdf` with your latest PDF and rebuild.
- **Other copy:** update the page text in `simple_layout.py`; colors and layout live in `assets/style.css`.

The published site currently uses a private audience. The CV contains the phone number supplied in the source PDF; check it before making the site public.
