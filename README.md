# portfolio

My portfolio site: https://kuldeepsingh666.github.io/portfolio/

Plain HTML, CSS and a little JavaScript. There is nothing to install or build.

## Publish on GitHub Pages

1. Push these files to the top level of the `main` branch.
2. In the repository, open Settings, then Pages.
3. Under "Build and deployment", choose "Deploy from a branch", then `main` and `/ (root)`, and save.

The site is usually live within a few minutes.

If the site moves to another address, change the `github.io` links in the top part of `index.html` and in `404.html`.

## Update it

- **CV:** replace `Kuldeep_Singh_CV.pdf`, keeping the file name. Then replace `cv-page.webp` with a new picture of the page.
- **Text and projects:** edit `index.html`. To add a repository, copy one `<li>` under "More code on GitHub".
- **Colours:** edit the list at the top of `style.css`.
- **After changing `style.css`, `reader.js` or `cv-page.webp`:** raise the number after `?v=` in its link in `index.html`. Browsers keep old files for a while, and the new number makes them load the new one.

`main.py` and `.devcontainer/` are from an earlier Streamlit version. The site doesn't use them.

Fonts are Atkinson Hyperlegible Next and Nanum Pen Script, both under the SIL Open Font License (see `fonts/`).
