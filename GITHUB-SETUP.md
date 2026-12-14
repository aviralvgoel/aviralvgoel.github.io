# One-time GitHub Pages setup

Extract these files into your existing local clone of `aviralvgoel.github.io`, preserving the `assets/` and `content/` folders. Review `git diff` before committing; extracting may overwrite customized files with the current one-page Site version.

1. Open the repo on GitHub and select Settings → Pages → Build and deployment → Source: **GitHub Actions**.
2. In the local repo run `python3 build.py`, then `git status` and `git diff --stat`.
3. Run `git add -A`, `git commit -m "Use one-page portfolio with automatic Pages deployment"`, and `git push origin main`.
4. Check the Actions tab for the `Publish website` run. Open https://aviralvgoel.github.io/ when it succeeds.

GitHub Actions builds and publishes `dist/` on every push to main. You edit source files only: `simple_layout.py` for homepage text and nav, `content/projects.json` for research, `content/posts/*.md` for blog, `assets/notes/` and the `MATERIALS` list for separate downloads, `assets/style.css` for appearance, and `assets/Aviral_Vishesh_Goel_CV.pdf` for CV. `dist/` is ignored and should not be edited or committed.

If an older version of your repo tracks `dist/`, run `git rm -r --cached --ignore-unmatch dist` once to stop tracking generated files. Older root `index.html`, `blog/`, `research/`, and `cv/` are no longer used by the Pages workflow; review local changes before deleting those old generated copies.

The included CV can contain personal contact information. Review it before publishing the public repository.
