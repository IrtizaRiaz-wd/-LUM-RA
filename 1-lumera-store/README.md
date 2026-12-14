# LUMÉRA - static skincare e-commerce demo

A frontend-only demonstration store (HTML, CSS, vanilla JS, Bootstrap 5.3 grid). Checkout, accounts and payments are simulated.

## Run locally
Open `index.html`, or serve the folder: `python3 -m http.server 8000`.

## Change the production domain
The domain `https://lumera.example` appears in `build_pages.py`, `build_*.py`, `js/products.js`, `sitemap.xml` and `robots.txt`.
1. Replace it in all of those files (search and replace).
2. Run: `python3 build_index.py && python3 build_shop.py && python3 build_content.py && python3 build_stage4.py`
3. Run `python3 audit.py` and confirm `ISSUES: none`.

## Edit SEO titles and descriptions
Edit the strings in the matching `build_*.py` file, then rebuild as above. Do not edit generated HTML by hand, or the next build overwrites it.

## Edit products
Edit `js/products.js` and add a matching image in `images/products/`. Then run `python3 build_assets.py` (placeholder art) and `python3 minify.py`.

## Build after editing CSS or JS
`python3 minify.py` regenerates `css/style.min.css` and the `js/*.min.js` files. Pages load only the minified files.

## Deploy
Works on GitHub Pages, Netlify and Cloudflare Pages: publish the folder root. `_headers` (Netlify/Cloudflare) sets caching and security headers; GitHub Pages ignores it and cannot set custom headers.

## Hosting-level items (HTML cannot do these)
- Choose one of www or non-www and 301-redirect the other in your host/DNS (Netlify and Cloudflare support this; GitHub Pages does it via custom-domain settings).
- HTTPS and compression are provided by the host.
- Directory listing is not exposed on these static hosts.

## Test
- Sitemap: open `/sitemap.xml`, then submit it in Google Search Console.
- Structured data: Google Rich Results Test and validator.schema.org.
- SEO score: paste the deployed URL into rankmath.com/tools/seo-analyzer, fix each warning, redeploy, retest.
