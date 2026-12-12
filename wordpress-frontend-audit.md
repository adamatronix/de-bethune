# De Bethune — WordPress frontend audit

What the public theme loads in the browser. This sits beside the WordPress backend audit. The backend audit covers content types and plugins. This one covers the scripts and motion on the public pages.

Site: [debethune.ch](https://www.debethune.ch/). Theme `debethune`, asset version 1.3.43. Checked 10 December 2026 from the rendered HTML of every page in the Yoast page sitemap, plus the journal, press, collection, and product templates, search, and a sample of taxonomy URLs.

## What every page loads

These files are on every template that was opened. jQuery is WordPress core. The rest ship in the theme, except the consent scripts.

| Script | Role |
| --- | --- |
| jQuery 3.7.1 and jquery-migrate 3.4.1 | WordPress core. `/wp/wp-includes/js/jquery/` |
| `dist/blocks/runtime.js` | Webpack runtime for the theme bundles |
| `dist/vendor/lenis.js` | Smooth scrolling |
| `dist/vendor/gsap.js` | Scroll-triggered fade-ins |
| `dist/vendor/swiper.js` | Sliders |
| `dist/vendor/glightbox.js` | Image lightbox |
| `dist/vendor/choices.js` | Custom select menus, including filters |
| `dist/js/script.js` | Wires Lenis, GSAP, Swiper, GLightbox, and Choices together |
| `dist/js/wai-aria.js` | Theme accessibility helpers |
| Axeptio `frontend/axeptio.js` | Cookie banner |
| WP Consent API | The consent signal Axeptio writes for other scripts |

Stylesheets that travel with them: `dist/css/style.css`, `dist/vendor/glightbox.css`, `dist/vendor/swiper.css`, `dist/vendor/choices.css`, and the Axeptio stylesheet.

Nothing in this set is a page builder. There is no AOS, Locomotive Scroll, Barba, or Three.js.

## Motion

Smooth scrolling is Lenis. `script.js` constructs it with `smooth: true` and a duration of 1.2 seconds.

The fade-ins are GSAP with ScrollTrigger, not a separate animation plugin. When a heading, paragraph, list, button, details block, quote citation, newsletter block, or anything with `.has-animation` or `.animation-fade-in-text` enters the viewport, the script adds the class `on`. The fade itself is CSS on that class. Headings and paragraphs in the first section of the page are excluded, so the top of the page does not wait to appear.

Swiper is loaded globally. A page only runs a slider when its own block script is also present.

## What each template adds

The global set above is omitted here. Only the extra script or block is listed. “Block” is the theme block class found in the HTML (`wp-block-acf-…`).

| Page | Extra script or block |
| --- | --- |
| Home | Blocks `latest-collection`, `image-gallery`, `collection-slider` |
| Warranty, Terms, Legal notice | Nothing beyond the global set |
| Privacy policy | Template `template-parts/tpl-text.php`. Nothing beyond the global set. A WP Rocket beacon script is also present |
| Chores | Blocks `our-story`, `latest-collection`, `image-gallery`, `image-slider`. Gravity Forms newsletter form |
| Aesthetic philosophy, Technical innovations, Maestri’Art | Block `dynamic-content` |
| Collections overview | Nothing beyond the global set. The page is a thin shell around a theme template |
| Heritage | Block `heritage` |
| Historical catalog | Block `historical-pieces` |
| Retailers | Block `lounges-map`, and the Google Maps JavaScript API. The map script tag is printed twice |
| Dream Watch 5 | Block `dream-slider` |
| Our vision | Blocks `our-story`, `awards`, `values-slider` |
| Contact | Gravity Forms, both forms, including the reCAPTCHA script |
| Journal archive | `js/archive-news.js` |
| Journal article | Nothing beyond the global set. Sample: `/journal/db28gs-yellow-submarine-a-divers-watch-in-the-colors-of-fire/` |
| Press archive | `js/archive-news.js` and `js/archive-press.js` |
| Press kit | `js/single-press.js`. Sample: `/press/cempasuchil-ii/` |
| Press type and press year archives | `js/archive-news.js` |
| Collection archive | `js/archive-news.js`, `js/collection_single.js`, and block `image-slider`. Sample: `/collections/db-eight/` |
| Watch product page | `js/single-watch.js`, blocks `image-slider` and `similar-watches`. Sample: `/collections/db25/db25-digitale/`, body class `single-watch` |
| Search | Body class `search-results`. The watch block scripts `image-slider` and `similar-watches` are enqueued. Those blocks are not in the results HTML |

A WP Rocket beacon (`wpr-beacon.min.js`) also appears on Privacy, the sample journal article, the sample press kit, and a press-type archive. It is Rocket’s own script, not theme motion.

## Forms in the browser

Contact (`/contact/`) renders both Gravity Forms: form 1, the contact form, with reCAPTCHA, and form 2, the newsletter. Chores (`/chores/`) also renders form 2, the newsletter, and does not load reCAPTCHA. The homepage, the sample watch, retailers, and press do not render a form.

The form scripts are Gravity Forms’ own: `gravityforms.min.js`, `utils.min.js`, `vendor-theme.min.js`, and `scripts-theme.min.js`.

## URLs that do not keep their own frontend

These were opened because they are in a Yoast sitemap. The response that came back was a different template.

- Watch sitemap entries under `/collections/uncategorized/…` follow a redirect and render the Heritage page (page ID 4148), not a product page. The live product template is `single-watch`, checked separately on DB25 Digitale.
- Facet archives for diameter, thickness, watch type, year, function, material, and movement render the homepage (page ID 14). The filters visitors actually use are on the collection template, not on these taxonomy URLs.
- `/journal/collaboration/` is a 404.

## Rebuild note

The motion and the interaction live in the theme. Lenis, GSAP, Swiper, GLightbox, and Choices do not come across with the content. A new frontend that wants the same feel has to rebuild smooth scrolling, the fade-in on scroll, the sliders, the lightbox, and the filter selects. The block scripts are per template: a product page, a press kit, the retailers map, and Our Vision each add their own file on top of that shared set.
