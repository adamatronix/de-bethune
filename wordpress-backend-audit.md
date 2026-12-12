# De Bethune — WordPress backend audit

Notes on the existing WordPress backend. The goal is to understand what the current site depends on before any rebuild or migration.

Site: [debethune.ch](https://www.debethune.ch/). A single WordPress site, not a Multisite network. WordPress 7.1.5 on PHP 8.4. Core and wp-admin are in the `/wp/` directory. Theme `debethune`, asset version 1.3.43. The public language is English (`en-GB`) only.

Status: in progress. Versions and active/inactive state are filled in when they are known.

## Content model

### Posts, edited in Gutenberg

- **What was confirmed:** The built-in **Posts** type is in use, and posts are written in the block editor (Gutenberg), not the Classic Editor.
- **What Gutenberg is:** Part of WordPress core since 5.0. It is the visual editor, not a plugin, unless the separate Gutenberg plugin is also installed (that plugin only ships newer editor features ahead of core).
- **How the content is stored:** The body lives in `post_content` as HTML mixed with block comments, for example `<!-- wp:paragraph -->`. Core fields around that are the usual ones: title, slug, excerpt, featured image, publish date, author, categories, and tags. Synced patterns (reusable blocks) are a separate post type, `wp_block`.
- **Where this shows on the public site:** The [Journal](https://www.debethune.ch/journal/) is the built-in `post` type. A Journal article such as `/journal/db25-digitale/` renders as `single-post` on the theme `debethune`. The public site also has a separate `press` post type (`/press/`, `single-press`) and a `press-type` taxonomy (`/press-type/collaboration/`). Those are not the Journal posts.
- **Why it matters for this audit:** The article body is freeform blocks, so the design system is whatever blocks editors actually insert. The next thing to record from an open post is the block list in the editor (core blocks only, or blocks from a plugin), plus featured image, excerpt, and any taxonomy sidebar.
- **Rebuild note:** A new CMS can keep the rendered HTML, or parse the blocks into structured fields. Custom blocks and synced patterns do not survive a move unless they are mapped. Categories, tags, and any `press-type` terms are separate from the body and need their own fields.

### Pages, built with Gutenberg blocks

- **What was confirmed:** Pages are laid out in the block editor. The page is the design, not a fixed template with a single blob of copy.
- **What the public pages are made of:** Core blocks. The homepage, Contact, and Our vision are groups, columns, covers, media-and-text, images, headings, paragraphs, buttons, quotes, spacers, and video. Gravity Forms on Contact sits inside that block layout. Retailers also includes a theme block, `acf/lounges-map`, documented under Shop Lounge.
- **Theme:** `debethune`, using the default page template. The homepage is page ID 14. Contact is page ID 10. Collections (`/collections/`) has almost no block content in the HTML, so that page is mostly a theme template with a thin block shell.
- **Published English pages** (from the Yoast page sitemap): Home, Warranty, Terms and conditions, Legal notice, Chores, Privacy policy, Aesthetic philosophy, Technical innovations, Collections, Heritage, Historical catalog, Maestriart, Retailers, Dream Watch 5, Our vision, Contact.
- **Why it matters for this audit:** A rebuild has to account for composed layouts, not just titles and rich text. The useful next pass on an open page is the block outline in the editor: which of these core blocks are real content, and whether any are synced patterns (`wp_block`) or custom blocks registered by the theme.
- **Rebuild note:** These layouts can be recreated as structured sections, or the rendered HTML can be carried over. Synced patterns and theme-registered blocks need their own mapping. Template-driven pages such as Collections are a separate piece of the theme, not something the block content contains.

### French content, not on the live site

- **What was confirmed in wp-admin:** Some content is in French.
- **What the live site does:** The public site is British English. `<html lang="en-GB">`. The language switcher in the header and the footer only offers **EN**. There is no French URL in the homepage HTML, and `/fr/` resolves to the English homepage. The Yoast page sitemap lists the English URLs only.
- **French records that are published in WordPress but not routed:** A parallel set of pages has no Polylang language, including Notre histoire (`/notre-histoire/`), Pièces historiques, Sobriété esthétique, and a French homepage. `/notre-histoire/` is a 404. Same pattern as the language-less watches and press kits.
- **French that does reach the live site:** Press kits attach French PDFs. The History timeline on Our Vision also prints the French milestone next to the English one. See History and Press.
- **How that can both be true:** The site runs **Polylang**. Each translation is its own page or post, tied to a language. The switcher is Polylang’s (`polylang-item`, `lang-item`). English is language term 17. If a French page is draft, private, or not published as a French translation, Polylang will not put it on the public site, and the switcher will not offer FR.
- **What to check on a French item:** The language in the Polylang metabox, and the status (draft, pending, private, or published). Also **Languages** in wp-admin: whether Français is an active language, and whether any French item is actually published. That distinguishes leftover draft translations from a second public locale.
- **Rebuild note:** Do not treat the French records as a live locale unless some of them are published. If they are drafts, they are unused content in the database. The live locale to carry is `en-GB`. French press PDFs are the exception: they are files on the English Press items, and they are publicly downloadable. See Press.

### Shop Lounge

- **What was confirmed:** A custom post type in wp-admin named **Shop Lounge**. It is the store and stockist list.
- **Where it shows on the public site:** One list, on the Retailers page (`/retailers/`, page ID 170). There are 28 published locations. The page is a Gutenberg page with a theme block, `acf/lounges-map` (`wp-block-acf-lounges-map`), scripted from `themes/debethune/dist/blocks/lounges-map/`. The block renders every location as a card and a Google Map, with a search box labelled “Search lounge…”. Visitors do not get a page per location. `/shop-lounge/`, `/lounge/`, and `/shop-lounges/` are 404s. The type is absent from the public REST index and from the Yoast sitemap, so it is an admin record the theme queries, not a public post type.
- **What each card contains:** The post title is the store name. Several titles repeat (`De Bethune Lounge`, `The Hour Glass`, `Bucherer 1888`), so the address is what distinguishes them. 27 of the 28 have a featured image. The card body is HTML: street address, sometimes an email, usually a phone, sometimes WhatsApp, and either opening hours or “By appointment only”. The same card also has separate map data: a geocoding string (`data-address`), latitude, and longitude. That geocoding string is not always the same text as the card. Lausanne’s map string is in French (“Suisse”) while the card is in English, which fits a Google geocode result rather than a French translation of the post.
- **One list for two kinds of place:** De Bethune’s own showrooms (Geneva, Hong Kong, New York, and others, often “By appointment only”) and third-party retailers (Bucherer, The Hour Glass, Seddiqi, and so on) are the same post type, in one list. Nothing in the markup labels lounge versus stockist. If that distinction exists, it is a field or a sort order in wp-admin, not a separate type.
- **What to read off an edit screen:** The field group. Expect a rich-text body (or the main editor) for the card, a featured image, and address / lat / lng fields. Also whether Polylang is enabled for this type, and whether the order on the page is menu order.
- **Rebuild note:** This is structured location data, even though the card copy is stored as HTML. A new locator wants name, image, address lines, email, phone, WhatsApp, hours or appointment-only, and coordinates. The Retailers page is the presentation. The 28 records are the content.

### Watches

- **What was confirmed:** A custom post type, REST slug `watch`. These are the watch product pages.
- **Live catalog:** 224 published watches with Polylang language `en`. That matches the Yoast watch sitemap. Another 178 published Watch posts have no language set. 161 of those share a title with a live English watch. Their URLs are not product pages: checked examples redirect to `/historical-catalog/` or return 404. Treat that set as leftover records until an edit screen shows otherwise.
- **URL:** `/collections/{collection}/{watch}/`, for example `/collections/db25/db25-digitale/`. The template is `single-watch`. The H1 is the post title (`DIGITALE`). The collection name comes from the `model-collection` term (`DB25`), not from the title.
- **What a product page is made of:**
  - Featured image, and an ACF field `header_over_image` (true/false) that lets the header sit over the image.
  - The body is Gutenberg content: headings, paragraphs, columns, media-and-text, lists, galleries, buttons, and **Details** accordions. The spec sheet lives in that content. On DB25 Digitale the accordion is labelled Watch, then Case and Display, with labelled rows such as Material, Diameter, Thickness, Lugs, and Crystal. Those rows are written in the editor. They are richer than the taxonomy terms (lugs and crystal have no taxonomy).
  - Two ACF blocks inside the content: `acf/image-slider` and `acf/similar-watches`. Similar watches render as cards linking to other product pages.
- **Taxonomies** (catalog facets, also translated by Polylang):

  | Taxonomy | What it is | Notes |
  | --- | --- | --- |
  | `model-collection` | Family: DB25, DB28, DB28XS, DB Kind of Two, and others | About 34 English terms have watches. Archive is `/collections/db25/`. The menu links to these terms. |
  | `watch_type` | Current Collection, Heritage, Historical Pieces | Three terms. |
  | `function` | Complications: hours, jumping hours, moon phase, GMT, and others | |
  | `material` | Titanium, rose gold, white gold, platinum, and others | |
  | `movement` | Manual, automatic, and similar | |
  | `diameter` | Case size | |
  | `thickness` | Case height | |
  | `watch_year` | Year | |

- **Data quality:** Terms are duplicated. Polylang keeps an English term and an older French or unassigned term for the same value (`Or gris` linked to `White gold`, `Acier trempé` next to `Hardened steel`). Diameter and thickness are also split by spelling (`11.3`, `11.3mm`, `11.3 mm`). The live filters and the written spec sheet can disagree because they are stored separately.
- **Collection index:** `/collections/` is a Page (ID 5371), not the watch archive. `/collections/db25/` is the `model-collection` archive.
- **Rebuild note:** Each live watch needs the title, collection, featured image, header flag, the block-built story and spec accordion, the image slider, the similar-watches links, and the eight taxonomies. The 178 language-less posts should be reviewed before they are imported. The spec sheet does not fall out of the taxonomies. Both have to be mapped.

### Press

- **What was confirmed:** A custom post type, REST slug `press`. These are press kits, not articles. The Journal (`post`) is the long-form writing. Press has an empty `post_content` on all 120 records.
- **Live kits:** 71 published items with Polylang language `en`. That matches the Yoast press sitemap (the archive plus those singles). Another 49 published Press posts have no language. A checked URL, `/press/dw5-al-amal-3/`, is a 404. Same pattern as the leftover watches.
- **URL:** `/press/{slug}/` on the template `single-press`. The index is the post type archive `/press/`, a paginated list of cards (image, date, title). Example: `/press/db25vd/`, titled “DB25 Digitale”, dated 02/09/2026.
- **What a kit contains:**
  - Featured image, used as the card thumbnail.
  - A gallery of press images. The single page has a “Download All (.zip)” button (`zip-ajax`) that packages those images. The zip is built by the theme, not stored as one file.
  - A file list. Labels are written per file, so they vary: “Press Release EN”, “Press Release (ENG)”, “Technical Specs. EN”, “Technical Data (FR)”. On the kits checked, the files are PDFs in English and French: a press release and a technical sheet, both languages. The French PDFs are attachments on the English kit. They are on the live site.
  - A “more press” row of other kits at the bottom.
- **Taxonomies:**

  | Taxonomy | What it is | Notes |
  | --- | --- | --- |
  | `press-category` | Year: 2018 through 2026 | One year on every item. Not translated. 2026 has 5 items. |
  | `press-type` | Collaboration, Coverage, Distinctions & awards, Events, Lounge, Watches | English items in use: Lounge 50, Watches 12, Collaboration 3. Coverage, Distinctions & awards, and Events have no published English items. Terms are duplicated for Polylang, same as the watch taxonomies. |

- **Type labels are not a clean split.** A kit tagged Lounge, DB28GS Swordfish, is still a watch press kit: images plus EN/FR press release and technical PDF. Confirm on the edit screen what Lounge, Watches, and Collaboration are meant to separate.
- **Where the fields live:** Nothing is in the post body, and the public REST `acf` payload is empty. The gallery and the file repeater are field-group or theme meta that REST is not showing. The edit screen is the source for those fields.
- **Rebuild note:** A press kit is a dated asset record: title, date, thumbnail, image set, zip-all behaviour, and a labelled file list that includes French PDFs. It is not a Gutenberg article. The 49 language-less posts should be checked before import. `/press-type/collaboration/` is a public archive of the type.

### History

- **What was confirmed:** A custom post type in wp-admin named **History**. It is not in the public REST index and it has no single URL. The theme queries it.
- **Where it shows:** The `acf/our-story` block, headed “Defining moments in our history”. It is on [Our Vision](https://www.debethune.ch/our-vision/) and also on the Chores page (`/chores/`). The French page Notre histoire contains the same block, and that URL is a 404.
- **What each entry is:** A date, a title, a short paragraph, and a featured image. The date is a real date: the slide shows the year and the day as `22.04`, with `datetime="2002-04-22"`. The image is the post thumbnail.
- **What the English page actually renders:** About 100 slides, and that whole run is printed twice in the page HTML, so the slider markup has 200 slides. Entries alternate English and French for the same day, from 22 April 2002 (“De Bethune Foundation” / “Fondation de De Bethune”) through 2023 (“DBD Season 2”). The block is not filtering to `en`. A few pairs are uneven: “Nouveau CEO chez De Bethune” (2 January 2011) has no English twin in the list, one “Nouveau balancier” slide has no year, and the French polo entry is spelled “Princely Polo Cub”.
- **Rebuild note:** This is a timeline, not page copy. Each moment wants a date, title, text, and image, in one language, with the French copy kept as a translation rather than as the next slide. The double output is theme behaviour to confirm in the browser before treating 200 as the number of records.

### Rewards

- **What was confirmed:** A custom post type in wp-admin named **Rewards**. It is not in the public REST index and it has no single URL. On the site the block is `acf/awards`.
- **Where it shows:** Our Vision, in a slider above the history timeline. Notre histoire has the same block, and that page is a 404. Unlike History, this slider is not doubled and it does not alternate in French.
- **What each entry is:** A year, an organisation, and a prize name. The star is one shared SVG in the template, not an image on the record. The slides have no links.
- **The 23 live prizes:**

  | Year | Organisation | Prize |
  | --- | --- | --- |
  | 2024 | GPHG | Men’s complication Watch Prize |
  | 2024 | TEMPORIS | Watch of the Year Prize |
  | 2024 | LIFETIME | Collectible Brand Award |
  | 2022 | REVOLUTION | Calendar and Moon Phase Award |
  | 2021 | REVOLUTION | “Best Complication” Prize |
  | 2021 | GPHG | Tourbillon Watch Prize |
  | 2021 | ROBB REPORT | “Best of the best” Award |
  | 2021 | CHRONOSCOPE TV | Best Custom Watch Award |
  | 2019 | THE SIAR | “Best Sport Watch” Prize |
  | 2018 | GPHG | “Chronometry” Prize |
  | 2016 | REVOLUTION | “Best Design” Prize |
  | 2016 | MPP | “Best Tourbillon Watch” Award |
  | 2015 | ROBB REPORT | “Best Chronograph” Prize |
  | 2014 | MPP | “Best Chronograph Watch” Prize |
  | 2014 | SPIRAL MAGAZINE | “Best Design & Concept Watch” Prize |
  | 2014 | GPHG | “Chronograph Prize” |
  | 2014 | THE SIAR | “Reloj Cronografo” Prize |
  | 2013 | SALÓN INTERNACIONAL ALTA RELOJERÍA | “Marca en Ascensco” Prize |
  | 2013 | ROBB REPORT | “Best of the Best” Award |
  | 2011 | GPHG | “Aiguille d’Or” and “Best Timepiece of the Year” |
  | 2009 | ROBB REPORT | “Best of the Best” Prize |
  | 2006 | REVOLUTION | “Best Men’s Watch” Prize |
  | 2005 | ROBB REPORT | “Best of the Best” Award |

- **Rebuild note:** Three fields per prize: year, organisation, name. Confirm on an edit screen whether a logo or a URL exists and is simply not rendered. The list on Our Vision is the catalog to carry.

### Dynamic Content

- **What was confirmed:** A custom post type, REST slug `dynamic-content`. There are 22 published English records. It is a library of reusable snippets, not a set of pages. ACF did not supply this post type. ACF is how a page points at a record.
- **How a page uses one:** The theme registers an ACF block, `acf/dynamic-content` (`themes/debethune/dist/blocks/dynamic-content/`). In the editor you insert that block and choose one Dynamic Content record. The block stores that post’s ID (`data-cpt_id`). The same record could be placed on more than one page. On the live site each of the 22 is used once. The record itself is ordinary post data: title, featured image, and Gutenberg body. Its public `acf` payload is empty, so the copy is not stored in an ACF field group.
- **What the page shows before a click:** The record’s title and featured image, as a panel inside the page’s columns. The body is not in the first HTML. The panel’s content div is empty, and a button (`js-trigger-content`) asks the theme for the body over admin-ajax, action `dynamic_content_action`, passing the post ID. The copy then opens in a popup.
- **What the record contains:** A title, a featured image, and a short Gutenberg body: a heading, paragraphs, and often a label line such as “De Bethune Innovation (2005)”. No ACF fields are exposed on the public REST response. A direct URL such as `/dynamic-content/the-triple-shock-absorbing-system/` redirects to the homepage, so these are not articles.
- **Where the 22 are used:**

  Technical Innovations, nine panels: The Balance Wheel & Hairspring, The Escapement & Silicon Wheel, High-frequency tourbillon, The spherical moon Phase, Triple Pare-Chute Shock-Absorbing System, The Floating Lugs, Jumping Seconds, Absolute Clutch, Oscillating Weight & Shock-Absorbing System.

  Aesthetic Philosophy, six panels: De Bethune Blue, Mirror Polishing, Black Zirconium, The Deltoid Shape, The Art of Chromatic Oxidation, Côtes De Bethune.

  Maestri’Art, seven panels: DW5 Tigre & Dragon, Cempasúchil II, DW5 Empreinte, DW5 Cempasúchil, DW5 Armilia, Maestri’Art II, Maestri’Art I.

- **Rebuild note:** Each snippet is a titled image plus a short rich-text body, and a page is a chosen list of those snippets. The popup behaviour is theme code. The text is ordinary block content and can move as structured copy.

## Plugins

The Plugins screen lists 23 plugins. Every one is active. Five have an update waiting: Polylang Pro 3.9.3, Post Types Order 2.6.2, Redis Object Cache 3.1.0, WP Rocket 3.24.3, Yoast SEO 29.0. There is no WooCommerce and no page-builder plugin. The cart and account icons in the header are theme markup.

| Plugin | Version | What it is for |
| --- | --- | --- |
| ACF Options for Polylang | 2.0.0 | Per-language values on ACF options pages |
| Advanced Custom Fields PRO | 6.8.12 | Fields, options pages, and the theme’s ACF blocks |
| Axeptio | 2.6.5 | Cookie consent / GDPR banner |
| WP Consent API | 2.1.0 | Consent signal other plugins read. Required by Axeptio |
| Google Tag Manager | 1.0.4 | Injects the GTM container |
| Gravity Forms | 3.2.3.1 | Contact and newsletter forms |
| Gravity Forms Mailchimp Add-On | 5.7.2 | Sends a form into Mailchimp |
| Gravity Forms reCAPTCHA Add-On | 2.2.3 | The CAPTCHA on the contact form |
| Imagify | 2.3.5 | Compresses media and makes WebP / AVIF |
| Polylang Pro | 3.9.2 | Languages |
| Post Types Order | 2.6.1 | Drag-and-drop order of posts |
| Public Post Preview | 3.1.2 | Share a draft before it is published |
| Redis Object Cache | 3.0.2 | Persistent object cache |
| Relevanssi | 4.28.10 | Site search |
| Safe Redirect Manager | 2.3.0 | HTTP redirects |
| Safe SVG | 2.5.2 | Allows SVG uploads and sanitizes them |
| Simple SMTP | 1.3.4.1 | Outbound mail |
| Stream | 4.5.1 | Admin activity log |
| WP Migrate | 2.7.12 | Push, pull, and search-replace between environments |
| WP Rocket | 3.24.2 | Page cache and front-end performance |
| Yoast Duplicate Post | 4.7 | Clone a post, or rewrite and republish |
| Yoast SEO | 28.9 | Titles, meta, and the XML sitemaps |
| Display Environment Type | 1.6.0 | Shows the environment name in wp-admin |

### Stream

- **Full name:** Stream – Activity Log & Audit Trail
- **Author:** XWP
- **Slug:** `stream`
- **Version:** 4.5.1. Active.
- **Role on the site:** Operations. It does not render pages, store brand content, or power the public site.
- **What it does:** Records who changed what in wp-admin, and when. The log covers posts, pages, custom post types, media, menus, users, comments, settings, themes, plugins, and core updates. Records can be filtered by user, role, context, action, or IP. It can also send email alerts or webhooks (Slack, IFTTT) for chosen events, and export the log as CSV or JSON.
- **Where it lives:** Its own admin screen, **Stream**, plus **Stream → Settings**. Records are stored in custom tables (`wp_stream`, `wp_stream_meta`), not in posts.
- **Why it matters for this audit:** The log is a record of real editorial and admin behaviour. Recent entries show which post types, plugins, and users are actually in use, which is more reliable than the plugin list alone. Connectors go deeper for some plugins if they are installed (ACF, WooCommerce, Gravity Forms, Yoast SEO, Jetpack, and others).
- **Rebuild note:** Nothing on the public site depends on Stream. The historical log is optional to keep. A new stack needs its own audit trail if that accountability still matters. Uninstall does not reliably delete the log tables (data removal has been disabled in recent versions), so the tables can remain in the database after the plugin is removed. Stream has a Gravity Forms connector, so form, entry, and settings changes may already be in this log.

### Gravity Forms

- **Full name:** Gravity Forms
- **Author:** Rocketgenius
- **Slug:** `gravityforms`
- **Version:** 3.2.3.1. Active. Two add-ons are active with it: Mailchimp 5.7.2 and reCAPTCHA 2.2.3.
- **Role on the site:** Lead generation. Commercial plugin (not the WordPress.org directory). Forms are built in wp-admin, embedded in content, and each submission is stored as an entry.
- **Where it lives:** **Forms** in wp-admin (form list, entries, settings, add-ons). Entries are custom tables (`wp_gf_form`, `wp_gf_form_meta`, `wp_gf_entry`, `wp_gf_entry_meta`, `wp_gf_entry_notes`), not posts. Public pages load the Orbital theme and submit over AJAX.
- **Confirmed on the site:** Both forms are on the Contact page (`/contact/`, WordPress page ID 10). The newsletter form is also on Chores (`/chores/`, page ID 357). They are not on the homepage, a sample watch URL, the retailers page, or press templates. Other forms may still exist in wp-admin and simply not be embedded on those URLs.

  **Form 1** (`gform_1`, CSS class `gform_contact`). Button: “Forward my request”. Every field except CAPTCHA is required.

  | Field | Type |
  | --- | --- |
  | Name | Text |
  | Email | Email |
  | Country | Select |
  | Phone | Phone, international format |
  | Subject | Select. Options: Book an appointment, Sales inquiry, After sales service, Marketing and advertising, Press, Careers and recruitment, General |
  | Message | Paragraph |
  | Consent | Checkbox, required. “I agree to my personal data being processed in accordance with our privacy policy.” |
  | CAPTCHA | reCAPTCHA |

  **Form 2** (`gform_2`, CSS class `gform_newsletter`). Button: “Subscribe”. One required email field. The page copy around it is a newsletter: latest news, new creations, and event invitations.

- **Why it matters for this audit:** This is the inbound lead pipeline, not page content. The subject list is the routing key. In **Forms → [form] → Settings → Notifications**, check whether each subject emails a different inbox (sales, press, after-sales, careers). Mail leaves through **Simple SMTP**. The reCAPTCHA add-on is what serves the CAPTCHA on form 1. The Mailchimp add-on is installed, so a feed is the likely path for the newsletter. Confirm which form has that feed under the form’s Mailchimp settings. The privacy policy says contact details are stored in their database and may be used, with permission, for brand, product, and event messages. The newsletter form is that permission path; the contact form’s consent checkbox is the other.
- **Rebuild note:** Recreate the fields, the required consent, reCAPTCHA, the per-subject notification routing, and the Mailchimp subscription. Historical entries are personal data. Export them only if the client needs the history, and treat the export as personal data rather than site content.

### Polylang

- **Full name:** Polylang Pro
- **Author:** WP SYNTEX
- **Slug:** `polylang-pro`
- **Version:** 3.9.2. Active. 3.9.3 is available.
- **Role on the site:** Languages. The public site only exposes English.
- **What it does:** Assigns each page, post, and (depending on settings) taxonomy and menu a language, and links translations together. The header and footer switchers are its markup. With one published language, visitors only see EN and `en-GB`.
- **Where it lives:** **Languages** in wp-admin, plus a language metabox on each page and post. Translations are separate items, not a second field on the English item.
- **Why it matters for this audit:** French content in the admin is almost certainly Polylang translations or items flagged as French. They are not part of the live site. See the content-model note above for what to check before counting French as a locale.
- **Rebuild note:** Plan for one public locale, `en-GB`, unless published French translations turn up. Polylang’s language links, string translations, and per-language menus only need to be recreated if a second locale is actually going live.

### Advanced Custom Fields

- **Full name:** Advanced Custom Fields PRO
- **Author:** WP Engine
- **Slug:** `advanced-custom-fields-pro`
- **Version:** 6.8.12. Active.
- **Role on the site:** Fields, options pages, and blocks. Pro is what provides options pages, repeaters, and the block registration the theme uses. Confirmed by blocks such as `acf/lounges-map`.
- **What it does:** Adds field groups to posts, pages, and custom post types, and can register blocks that editors insert in Gutenberg. Theme blocks registered this way include `acf/lounges-map`, `acf/dynamic-content`, `acf/our-story`, `acf/awards`, `acf/image-slider`, and `acf/similar-watches`. The block is ACF. The post type it reads is not.
- **Why it matters for this audit:** Shop Lounge’s map pin (address, latitude, longitude) is almost certainly an ACF field group, separate from the card’s HTML. Watches already expose one ACF field, `header_over_image`, and two ACF blocks, `image-slider` and `similar-watches`. The field groups are the real content model. More fields may exist that the public REST response does not show.
- **Rebuild note:** Each field group has to be mapped to structured fields. The blocks are theme code, not content. Options pages are part of that map: **ACF Options for Polylang** (2.0.0, Be API) is active, which only matters if an ACF options page exists. Each language can then hold its own option values. Check **ACF → Options** for global content that is not on a post.

### The rest of the list

These are active. They do not define a content type. They do change how the site runs, and a few of them explain behaviour already seen on the public site.

- **Axeptio 2.6.5 and WP Consent API 2.1.0.** The cookie banner. Axeptio cannot run without WP Consent API, which is why that plugin cannot be deactivated on its own. Consent has to be recreated with whatever tag system the new site uses.
- **Google Tag Manager 1.0.4.** A single container ID, printed in the page footer from **Settings → General**. Analytics and other tags live in the GTM container, not in more plugins.
- **Imagify 2.3.5.** Compresses the media library and generates WebP and AVIF. A migration should take the original files. The derivatives can be regenerated.
- **Safe SVG 2.5.2.** SVG uploads are allowed, then sanitized. Icons and logos in the library may be SVG.
- **Post Types Order 2.6.1.** Drag-and-drop order, stored as menu order. This is the likely order of the 28 Shop Lounges and of any other list that is not sorted by date. The History timeline is dated, so it may ignore this.
- **Relevanssi 4.28.10.** Replaces WordPress search. The header search (“Search for a watch, a reference”) is this index, including custom post types if they were ticked in its settings. The index is rebuilt, not migrated.
- **Safe Redirect Manager 2.3.0.** The redirect list. Old watch and press URLs that 404 or land on `/historical-catalog/` may be rules here. Export the rules before launch. They are content, in the same way the pages are.
- **Yoast SEO 28.9.** Free, not Premium. Titles, meta descriptions, and the XML sitemaps already used in this audit. Per-page SEO fields need to come across with each post and page.
- **Yoast Duplicate Post 4.7.** Clones a post, and can rewrite and republish. A plausible source of the extra Watch and Press records that share a title with a live one.
- **Public Post Preview 3.1.2.** A private link for an unpublished draft. Nothing on the public site depends on it.
- **Simple SMTP 1.3.4.1.** How WordPress sends mail, including Gravity Forms notifications. The new site needs its own mail transport. Do not copy the SMTP secret into the audit notes.
- **WP Rocket 3.24.2 and Redis Object Cache 3.0.2.** Cache. Rocket’s auto-updates are disabled. Neither holds content. A new host replaces both.
- **WP Migrate 2.7.12.** The agency tool for moving the database between environments, including search-replace. It explains how this site is deployed. It is not a feature of the public site.
- **Stream 4.5.1** and **Display Environment Type 1.6.0.** Admin-only. Stream is the activity log above. Display Environment Type prints the environment name in wp-admin.

### If the public site becomes headless

WordPress can stay as the editor and the API. The plugins that only print markup, scripts, or redirects into the theme will not run for visitors, because those requests never hit the theme. They do not crash. They just stop covering the public site.

The new frontend has to take these on:

- **Axeptio, WP Consent API, and the Google Tag Manager plugin.** The banner and the container are injected into the WordPress footer. Install the Axeptio SDK and the GTM snippet in the frontend, and keep the consent choice in front of the tags. Axeptio is already set to emit GTM events.
- **Gravity Forms, including Mailchimp and reCAPTCHA.** The form HTML and the submit script are rendered by the plugin. Entries, notification email, and a Mailchimp feed can stay if the frontend submits to the Gravity Forms API. The fields, consent checkbox, and CAPTCHA have to be rebuilt in the frontend.
- **Safe Redirect Manager.** Rules run only when WordPress sees the request. If the new app owns the domain, old watch and press URLs will not redirect until those rules are copied to the host.
- **Yoast SEO.** Titles, canonicals, and schema are printed in `wp_head`. Yoast can also put them on each REST object as `yoast_head_json`. On this site that field is not present on public pages or watches, so the frontend would not get it until that output is turned on. The XML sitemap is already a separate URL and can be proxied.
- **Relevanssi.** It replaces WordPress’s own search, which is what the header search uses. The REST search endpoint does not use that index unless it is wired up. Search has to call Relevanssi on purpose, or move to a new index.
- **Public Post Preview.** The preview link opens the WordPress theme. Editors need a preview path on the new frontend.
- **WP Rocket.** It caches and rewrites WordPress HTML. It does nothing for a separate frontend.
- **ACF blocks and the theme.** The data can still be fetched. The PHP and JS that present it cannot: the lounges map, the press “Download all” zip, the dynamic-content popup, the history timeline, and the awards slider.

These keep working in wp-admin and on the API: ACF Pro, Polylang Pro, Post Types Order (`menu_order`), Imagify and Safe SVG (files in the library), Simple SMTP, Stream, Redis, WP Migrate, Yoast Duplicate Post, and Display Environment Type. Imagify’s automatic HTML rewriting will not run, so the frontend has to request the optimised file URLs itself.

## Open questions

- Who uses wp-admin day to day (editors, translators, the agency, the client).
- Status of the French items in Polylang: draft or published, and whether Français is an active language. This is leftover content, not a second public site. The live frontend is English only.
- Which blocks a typical Journal post uses. Public pages are core blocks (group, columns, cover, media-and-text, image, buttons, quote, spacer, video).
- Gravity Forms: which form has the Mailchimp feed, and who each contact subject notifies.
- ACF options pages: what global content they hold, and whether the French language has its own values.
- Safe Redirect Manager: export the rules and see which old watch and press URLs they catch.
- Shop Lounge edit screen: which fields are the card HTML, which are the map pin, and whether Post Types Order is what sequences the 28.
- On a Watch edit screen: the full ACF field group, and whether the 178 language-less watches are duplicates from Yoast Duplicate Post. On a Press edit screen: the gallery and file fields, and what the Press type terms are meant to separate. On History and Rewards: whether the edit screen has fields the slider does not show, and why Our Vision prints the timeline twice.
