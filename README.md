# Gear Bench

Static review site by Will 3D Prints It. Plain HTML/CSS, no JavaScript, no trackers.
Live address (once published): https://gearbench06.github.io/

## Publish on GitHub Pages (user site)

1. On GitHub, signed in as GearBench06, create a **public** repo named exactly `GearBench06.github.io`.
2. Upload everything in this folder to the repo root (drag-and-drop in the web UI works, or `git push`).
   The site files are already built; `.nojekyll` is included so GitHub serves them as-is.
3. Repo Settings > Pages > Build and deployment: Source "Deploy from a branch", branch `main`, folder `/ (root)`.
4. Wait a minute or two, then open https://gearbench06.github.io/

## Before applying to Amazon Associates

- Fill in the contact email (search for `gearbench06@gmail.com` in `src/pages/privacy.html`, then rebuild).
- Have Will read the posts and the About page.

## After Associates approval: swap in the real tag

All Amazon links are built from one constant. Every link is a plain `amazon.com/dp/ASIN?tag=...` link with `rel="sponsored noopener"`.

1. Edit `AMAZON_TAG = "WILLTAG-20"` in `build.py` to Will's real tag.
2. Run `python3 build.py` (needs `pip install markdown`).
3. Commit and push the changed files.

## Editing

- Posts: `src/posts/*.md` (front matter: title, category, order, description, date, updated, then `---`, then markdown).
- Amazon link syntax in a post: `[link text](amz:ASIN)`.
- Static pages: `src/pages/*.html`. Styles: `assets/style.css`.
- `build.py` regenerates all pages, `sitemap.xml`, `robots.txt` and `data/amazon-links.json` (a list of ASINs per post, handy for price/dead-link checks).
- Preview locally: `python3 -m http.server 8000` in this folder.

## Rules baked into the content

- Every page footer and the top of every post carry: "As an Amazon Associate I earn from qualifying purchases."
- No Amazon product images, no shortened or hidden links.
- Posts are research guides. First-person "I tested it" reviews go only on gear Will actually owns, with his own words and photos.

## Images and photos
- Hero/card images are generic, unbranded illustrations in `assets/img/` (12 images, full 1280px + 512px thumbs, webp). Mapping is the `IMAGES` dict in `build.py`. Never use Amazon or manufacturer product photos.
- Hands-on review photo slot: add `photos: file.jpg|alt text ; file2.jpg|alt text` to the post's front matter and drop the files in `assets/img/photos/`. Nothing renders when the line is absent.
