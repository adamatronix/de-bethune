# De Bethune presentation context

Handoff for continuing the client deck. Written 12 December 2026 from the working session on the Figma file. The partner (Branding Records) presents this to De Bethune. Adam is on the agency side.

Source notes already in this folder:

- `tech-roadmap.md` — locked recommendation, 9 December 2026. Sanity + Next.js. Costs, phases, forms.
- `wordpress-backend-audit.md` — what is installed and how content is stored.
- `wordpress-frontend-audit.md` — scripts, motion, templates. It does not yet include the video file sizes or the meta-description census from this session.

Do not regenerate the WordPress audit PDF unless asked. The PDF is slightly stale on the chores sentence (newsletter also sits on `/chores/`, page 357).

## How to work

Document only what was seen or confirmed. Do not invent hosts, feeds, or content. Meeting slides stay high-level: findings and decisions, not an editor tour. Do not implement Figma frames as application code. Do not switch the recommendation to Strapi. Do not commit git unless asked.

New Figma text is Inter. ABC Oracle, ABC Oracle Book, and ABC Oracle Variable Book are on the human-made slides but will not load through the Figma plugin. Tell the user they can select the new text and set Oracle. Do not change characters on an existing Oracle text node unless the font is switched to Inter first. Removing a text node does not require loading its font.

Figma file: `ANvBh46IxS2htUU7bCLGYF`, “De Bethune — Working File”, page “🏝 Sandbox_v1” (`1:7`). Slide size 1920×1080. Vertical step 1169. Column step 2220.

Call `create_session` before file tools and pass the returned `sessionId`. `use_figma` must follow the figma-use skill. `createShapeWithText` and `createConnector` are not available. Diagram boxes are frames plus text. Elbows are vectors. Cloning a node inside a frame parents the clone to the original parent; `appendChild` it onto the target immediately. Do not remove a node and its descendants from the same array. Do not edit the HASL architecture frame `14:4484`. Do not edit the current WordPress diagram `106:1470`; it is the reference.

## Locked recommendation

Sanity for content. Next.js for the site. Vercel is the implied app host. WordPress is the migration source, then retired. It is not the headless backend.

English (`en-GB`) only for v1. French press PDFs stay as files on the English press kit. Do not stand up a French locale. Do not import 178 language-less watches or 49 language-less press kits unless a spot check shows they are unique. Do not import unpublished French pages on that same basis.

Do not claim the move is cheaper. Rebuild cost dwarfs monthly platform fees. The hosting invoice is unknown. Public list prices checked 9 December 2026, USD unless noted, exclude tax: Sanity Growth $15 per editor seat per month. Vercel Pro $20 per month for one deploying seat. A small team is about $50–80 per month inside quotas. Droppable WordPress plugin licenses are roughly $25 per month. Growth includes two datasets, so a private dataset for enquiries fits. A further dataset is $999 per month. Do not add one.

Phases in `tech-roadmap.md`: model, migrate, build, replace the edges, cut over.

## What the live site is

https://www.debethune.ch/. One WordPress site, not Multisite. WordPress 7.1.5, PHP 8.4. Core and wp-admin in `/wp/`. Theme `debethune`, asset version 1.3.43. Public locale en-GB only. Polylang Pro is active. The public switcher is EN only. `/fr/` 301s to the English homepage. `html lang` is en-GB. Hreflang lists en-GB twice.

No React, Vue, or Next on the current site. Every page loads jQuery 3.7.1 and jquery-migrate (WordPress core), the theme webpack runtime, Lenis (`smooth: true`, duration 1.2), GSAP and ScrollTrigger, Swiper, GLightbox, Choices.js, `dist/js/script.js`, `dist/js/wai-aria.js`, Axeptio, and the WP Consent API. No AOS, Locomotive, Barba, or Three.js. No shop and no WooCommerce. Header account and cart icons are unused theme markup unless someone is actually signing in.

A watch is one Watch post. Three stores:

1. Taxonomies for filters: `model-collection`, `watch_type`, `function`, `material`, `movement`, `diameter`, `thickness`, `watch_year`.
2. A Gutenberg Details accordion for the spec sheet the visitor reads.
3. Theme blocks `acf/image-slider` and `acf/similar-watches`.

Collection filters are checkboxes (`diameter[]` and so on) that filter cards in place. `collection_single.js` has no `pushState` or `location.href`. `/collections/db25/` stays the URL. WordPress also publishes taxonomy archive URLs. Those are in the sitemap and 301 to the homepage. They are not the filter UI.

On all 38 live product pages, where both a diameter or thickness number and a matching filter term exist, they do not conflict. The “they can disagree” sentence was removed from the spec-sheet slide because no conflicting number was found. What remains true: specs are typed into the page body. Lugs and crystal have no filter. Example, DB25 Digitale (`/collections/db25/db25-digitale/`, post 12707): accordion says Material “Polished Grade 5 titanium”, Diameter “42 mm”, Thickness “11.9 mm”, Lugs “Integrated, openworked”, Crystal “Sapphire (1,800 Vickers), double anti-reflective coating”. Filter classes include `diameter-42mm`, `thickness-11-9mm`, `material-titanium`.

Counts, live English:

- 224 watches in the Yoast watch sitemap. 38 return HTTP 200 as product pages. 173 respond 302 to `/historical-catalog/`. 13 respond 302 to `/heritage/`.
- 178 published watches with no Polylang language are not live product pages.
- 71 press kits. 49 language-less press kits are not live.
- 28 shop locations. 23 awards. About 100 history moments, printed twice on Our Vision (EN then FR). 22 dynamic-content snippets, each used once. 16 English pages.

## SEO census

`sitemap_index.xml`. `robots.txt` is only `User-agent: *` plus the sitemap. About 601 URLs. More than half are not the page advertised.

Facet sitemaps (diameter 33, thickness 23, watch_type 3, watch_year 48, function 35, material 18, movement 7 = 167) 301 to the homepage. Examples: `/diameter/102mm/`, `/material/acier-trempe/`, `/movement/remontage-manuel/`.

Journal categories `/journal/collaboration/`, corporate, events, and watches are 404 and noindex, but they are in the category sitemap. Author archives are indexed and have no meta description: `/author/developer/`, `/author/l-jakob/`, `/author/t-poupaert/`, `/author/c-tarit/`. Do not list staff names on slides beyond “developer”. `/chores/` is indexable, title “Chores - De Bethune”, no meta description, no H1.

Collection sitemap: 39 of 40 return 200. The 404 is `/collections/db28xp/`. Press sitemap 72/72 return 200. Posts 61/61 return 200.

37 of 38 live watch pages have a title and a canonical and no meta description. Only DIGITALE has a meta description (“An invitation to a moment of reverie… Moon River”). Starry Varius `og:description` is scraped spec text: “Functions Hours, Minutes Specifications”. Yoast free. `yoast_head_json` is not on the public REST. Lighthouse is decent. Do not claim the site is slow. Do not add a performance-improvements slide to the current-site set.

## Video and media

All self-hosted MP4 from `www.debethune.ch/wp-content/uploads`. Server Apache. `accept-ranges: bytes`. `cache-control: public, max-age=10368000`. No YouTube, Vimeo, or Mux player. “Youtube” and “mux” string hits were filename and hex false positives.

- Homepage, autoplay muted loop: `DeBethune_DB25_DIGITALE_short_1920x1080px_HD.mp4`, 26,235,816 bytes, 1920×1080.
- Our Vision, autoplay muted loop with controls: `de_bethune__2026-720p.mp4`, 188,908,031 bytes. Filename says 720p. One file, no smaller rendition.
- Chores: `de_bethune_intro.mp4`, about 6.8 MB, autoplay, the same file printed twice.
- Maestri’Art, autoplay: `De-Bethune-Kind-of-Two_RS-H264-Youtube-4K-1.mp4`, about 9.9 MB. YouTube is only in the filename.

Contact, retailers, dream-watch-5, a sample product page, journal, and press had no mp4. Homepage image and video hosts are `www.debethune.ch` (62) and googletagmanager (1). No Imagify CDN, RocketCDN, or Cloudflare hostname in the HTML.

The older Video slide in the technical column only names the homepage and Our Vision, not Chores or Maestri’Art.

## Analytics, consent, forms

No separate GA plugin. The page loads GTM container `GTM-W84KP5GF`. The container JS includes GA4 measurement ID `G-SHFDG79RSQ`. No UA- and no AW- ID. Axeptio gates GTM. Consent default in the page source denies analytics and ad storage until a choice.

Gravity Forms. Form 1, contact, on `/contact/` (page 10), with reCAPTCHA. Form 2, newsletter, on `/contact/` and `/chores/` (page 357). Chores has no reCAPTCHA. Mailchimp add-on 5.7.2 is installed. Which form owns a feed was never opened. Do not treat Mailchimp as confirmed. Contact subjects include “Book an appointment”, which is a subject, not a calendar. Mail goes out through Simple SMTP. Who each subject notifies is unread.

`tech-roadmap.md` still says a Sanity document for a submission is an optional private-dataset copy, not the pipeline. The deck has since moved past that. On 12 December the user said the contact form should be stored in Sanity, and the proposed diagram’s line into Content now says “Contact form”. The email notification is a separate SMTP provider. If the roadmap and the slide disagree, the slide is the later presentation decision. Update the roadmap only if asked. A public dataset must not expose enquiries. The roadmap’s privacy notes (private dataset, server-only token, deletion, the privacy-policy sentence) still apply.

Mailchimp’s newsletter product cannot send the contact form. Contact mail needs Mailchimp Transactional, the separate paid add-on formerly called Mandrill (rebranded fall 2025), which does provide SMTP at `smtp.mandrillapp.com`. The diagram does not assume they buy it. The contact-email box says “SMTP provider” with no vendor named. Mailchimp stays the newsletter line.

## AEO on the current site

Nothing is built for answer engines. `llms.txt`, `llms-full.txt`, and `/.well-known/llms.txt` 404, and that 404 is noindex. `robots.txt` does not name GPTBot, ChatGPT-User, OAI-SearchBot, Google-Extended, ClaudeBot, or PerplexityBot, and does not block them.

Yoast schema is WebPage, WebSite (description empty), BreadcrumbList, ImageObject, SearchAction. Watch pages are WebPage, not Product. No FAQPage. Spec accordion text is in the initial HTML. Technical Innovations lists titles, but the explanation is behind `js-trigger-content` / `dynamic_content` AJAX (“Open Content”).

Copy: distinctive facts exist in a few sentences. Most lines are brand voice an answer engine cannot quote for a taste question. Homepage H1 is “DB25 Digitale”. Homepage description is generic tradition, innovation, and elegance. The DB28 homepage paragraph does say patented floating lugs. Dream Watch 5 explains the domed deltoid, shapes, materials, and platinum (“sculpted”). The word “sculptural” was not found on the homepage, Our Vision, or Technical Innovations.

A prompt check, already on the AI-search card slide: three of four services recommended De Bethune as an alternative to MB&F. ChatGPT cited Dream Watch 5 and the homepage. Gemini recommended them and cited Christie’s and other third parties. Claude cited floating lugs and the homepage. Perplexity omitted them and named Urwerk and Greubel Forsey. On a second prompt, none of the four recommended them. Claude mentioned them in passing.

Semrush is the measurement tool for the later AEO section. It is not part of the runtime stack. The official plugin, Semrush Connector, is WordPress only (`wordpress.org/plugins/semrush-contentshake/`). It does not install on Next.js. Site Audit crawls the public site, including AI-search checks. AI Visibility tracks mentions and citations. There is no Semrush product named Semver. Semantic versioning also does not belong on the diagram.

## Proposed stack, as drawn

Editors sign in to Sanity Studio. Visitors reach Next.js. Both meet at Sanity in the centre.

Right column, solid lines: Content (chip “Contact form”), Images (chip “Sanity CDN”), Mux Video (chip “Streaming provider”).

Dashed externals: Axeptio (Consent), Google Tag Manager (Tags), Google Maps (Retailers map), reCAPTCHA (Spam check), Mailchimp (Newsletter), SMTP provider (Contact email).

WordPress is not a runtime box. The section header says it stays up until the content has moved.

Front end, decided in this session and now on the Front end slide:

- Next.js, for the public site.
- react-spring, for motion on the page.
- Tailwind CSS, for layout and styling.
- Keen Slider, for the sliders.

Do not name Lenis, GSAP, Swiper, GLightbox, or Choices as the new stack. Those are the current theme.

Sanity slide, between the diagram and the front end:

- Hosted. Sanity hosts Studio and the content. The public site stays on Next.js.
- Studio. Editors publish watches, press, and pages here. The screen follows the content type.
- Preview. An editor can open the new page before it is published, and before WordPress is switched off.
- English. The first release is English. A French locale can come later.
- AI. AI Assist can draft, rewrite, and translate in Studio. A person reviews the result. The English launch does not depend on it.

AI Assist is a Growth-plan Studio plugin. Agent Actions are the programmatic version and are documented as experimental. Do not put image generation, GROQ, Portable Text, credit prices, or AI Assist as a launch requirement on the client slides.

## Deck structure

Two layers exist in the file. The original audit is the upper deck, roughly y=3664–8722, columns at x=10920, 13140, 15360, 17580, 19800. A lower “final presentation” set starts around y=22652. Work for the partner’s client meeting continues in that lower set. Do not redraw the upper audit slides unless asked.

Lower set, rows aligned at y=22652, then +1169 each slide.

| Column x | Header | Slides under it |
| --- | --- | --- |
| 11895 | Dark divider `142:141`, clone of `106:1689`. No words saying “new set” on the art. | Beside the current-site header only. |
| 13985 | Current site `144:151` | Current site `140:141`, Content `140:174`, SEO `140:202`, AEO `140:230` |
| 16205 | Proposed stack `146:151` | The stack `146:155`, Sanity `159:151`, Front end `156:151` |
| 18425 | What changes `162:151` | The watch `162:155`, The visit `162:172`, Pictures and film `162:189`, Search `162:206`, Answers `162:223` |
| 20645 | AEO `162:240` | What we measure `162:244`, Semrush `162:261` |

Current-site header brief: “How the public site works today: the build, the content, SEO, and what an answer engine is missing.”

Proposed-stack header brief: “Next.js for the site. Sanity for the content. English for the first release. WordPress stays up until the content has moved.”

What-changes header brief: “What the new site changes for a visitor: the watch, the pages, pictures and film, search, and the lines an answer engine can quote.”

AEO header brief: “How answer-engine visibility is checked. Semrush crawls the live site, once now and again after launch.”

### What changes, card copy

The watch:

- One document. A watch is one entry, such as DB25 Digitale.
- The spec. Material, diameter, thickness, and the rest are fields. The page reads those fields.
- The filters. The collection filters read the same fields, so the spec and the filter stay in step.
- What ships. The live English watches ship. 178 other entries stay out until they are checked.
- The story. The story on the page stays rich text. The product page reads the document.

The visit:

- Collections. A collection is a family of watches. The filters stay on that page.
- Retailers. Lounges and stockists stay one map of places to visit.
- Press. Press kits remain documents. The zip download is part of the site.
- Journal. Articles are set in the new layout.
- History. One English entry per moment. The timeline is printed once.

Pictures and film:

- Images. Watch images are served from Sanity's CDN.
- Film. Films are hosted on Mux and streamed to the page.
- Homepage. The homepage film is one 26 MB file today. Mux streams it.
- Our Vision. Our Vision is one 189 MB file today. Mux streams it.
- The master. The full file stays the master. The visitor receives a stream.

Do not describe the current site as slow. Lighthouse is already decent. This slide is the delivery change.

Search:

- Sitemap. The sitemap lists only pages that exist.
- Descriptions. Each watch has a description. 37 of 38 live watches have none today.
- Filter addresses. 167 filter addresses that redirect home come out. Filters stay on the collection page.
- Out of the index. Author archives and Chores come out of the index.
- Missing page. The collection address that 404s today is left out of the new sitemap. That address is `/collections/db28xp/`. The slide does not spell the path.

Answers. This is what the site will publish. The AEO column is how it gets checked.

- Product. A watch is marked up as a product, with its reference, image, and description.
- Specifications. Case facts such as material, diameter, and thickness are in that data.
- The sentence. Each watch page names the watch and what distinguishes it.
- llms.txt. A file on the site that points an answer engine at the official pages.
- The Maison. The site names the Maison and describes it. Today's site description is blank.

### AEO column, card copy

What we measure:

- The name. Whether an answer names De Bethune.
- The source. Whether the answer cites the official page.
- The watch. Whether the answer gets the model right.
- The prompts. A taste question, and a question about a specific model.
- Compared. The answers after launch are set beside the answers from the current site.

Semrush:

- Site Audit. Crawls the live site, including the AI-search checks.
- AI Visibility. Tracks when the brand is mentioned, and which page is cited.
- Baseline. Run once against the current site.
- After launch. Run again against the new site.
- The crawl. Semrush crawls the public site. Nothing is added to the Next.js app.

## What is not built yet

The next section after AEO is the plan: what is in the first release, what waits, and the decisions still open. It was described and not drawn. The estimate stays a separate text document. It was requested, then deferred. Do not start it until asked.

Still open, from the roadmap and this session:

- Where the site is hosted today, and who can change the domain.
- Their opinion of WordPress, and who uses wp-admin.
- Whether they will publish French.
- Whether the 178 watches, 49 press kits, and unpublished French pages can stay behind.
- Where enquiries and the newsletter go. The Mailchimp feed was not confirmed. The inbox per contact subject is unread.
- Which SMTP provider replaces Simple SMTP. Mailchimp Transactional is possible and is not assumed.
- The hosting invoice, before anyone compares monthly cost.
- GTM container contents, Google Maps key and billing, Safe Redirect Manager export, Relevanssi not migrating, press zip, who publishes.

Compare-and-contrast stops at the What changes section. Do not mirror plugins, motion libraries, or a second audit tour. The plan section should switch to scope, what waits, and client decisions.

## Useful reference nodes

Do not edit these unless asked. They are templates or the upper audit.

- Card template `106:1746`. 579×340, positions x=60 / 671 / 1282, y=308 and 680, radius 8. Title 24px at 32,32. Body 22px at 32,68, width 515, line-height 140%.
- Section header template `14:8255`. Title at 60,60. Brief near the bottom. Right half is a pale panel.
- Dark divider template `106:1689`.
- Current WordPress architecture `106:1470`, titled “Current Setup”.
- Current front-end inventory `106:1839` (no framework, Lenis, GSAP, Swiper, GLightbox, Choices, theme not a plugin).
- Card-style SEO the user treats as a style reference: `106:1744`.
- Ink `rgb(0.1882, 0.1804, 0.1765)`.

Decisions slide `54:763` still has the original questions plus: the live site is English only, will they publish French; where the site is hosted and who can change the domain; French pages and extra watches are not on the live site, can those stay behind; where enquiries and the newsletter should go, Mailchimp was not confirmed. The duplicate WordPress question was removed. “What is their opinion of Wordpress?” stays.
