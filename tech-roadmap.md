# De Bethune — potential tech roadmap

Proposed direction for the rebuild. The public site gets a new visual identity, so the frontend is new. This note sets the stack and the tradeoffs. It sits beside the WordPress backend audit, which is the inventory this plan is based on.

Site: [debethune.ch](https://www.debethune.ch/). Status: proposed, 9 December 2026.

## Approach

**Sanity for content. Next.js for the site.** WordPress stays up as the export source through launch, then it is retired. It is not the headless backend.

The first release is English (`en-GB`) only, matching the live site. French press PDFs travel as files on the English press kit. A French locale is a later decision, not part of the model for v1.

| Layer | Choice |
| --- | --- |
| Public site | Next.js |
| Content | Sanity (Content Lake + Studio) |
| Current site | WordPress 7.1.5, theme `debethune`. Source for the migration, then retired |

## What the new stack takes on

Counts are the live English set from the audit. Leftover records with no Polylang language stay out of the import until someone checks they are unique: 178 watches and 49 press kits.

| Today | Live set | In the new stack |
| --- | --- | --- |
| Watches | 224 product pages | Watch documents. Collection and facets as references. Story as rich text. Repeating spec rows (Material, Diameter, Thickness, and the rest) as fields. |
| Journal | Posts, Gutenberg body | Articles as rich text, set in the new layout. |
| Pages | 16 English pages | Rebuilt for the new identity. Collections is a template. |
| Press | 71 kits, EN and FR PDFs | Press kit documents. Zip download is a Next.js feature. |
| Shop Lounge | 28 locations | Location documents: address, coordinates, hours, appointment-only. The map is Next.js. |
| History | Timeline on Our Vision, printed twice | One English entry per moment. |
| Rewards | 23 prizes | Award documents: year, organisation, name. |
| Dynamic content | 22 snippets, each used once | Snippet documents that pages reference. |

These jobs leave WordPress and do not become Sanity content:

| Job | Today | After cutover |
| --- | --- | --- |
| Contact and newsletter | Gravity Forms, Mailchimp add-on, reCAPTCHA | Forms in Next.js. Mailchimp API for the list. reCAPTCHA on contact. |
| Consent and tags | Axeptio, WP Consent API, Google Tag Manager | Axeptio script and the GTM snippet in the app. Consent still gates the tags. |
| Old URLs | Safe Redirect Manager | Export the rules into Next.js redirects before cutover. |
| Search | Relevanssi | Search over Sanity content. |
| Images | Imagify, Safe SVG | Sanity’s image pipeline. Import original files. |

## Pros

- **The new identity has a frontend built for it.** Next.js owns layout, type, motion, and the product-page template. The current theme is what draws the map, the press zip, the timeline, the awards slider, similar watches, and the dynamic-content panels. That code does not come along with a headless API.
- **The catalog becomes fields.** Watch specs today live in a Gutenberg accordion, richer than the taxonomies, and the two can disagree. Locations are HTML cards plus separate map coordinates. Sanity is a place to store name, references, spec rows, and coordinates as data the new templates can rely on.
- **Studio can be shaped to how they publish.** A watch, a press kit, and a location are different jobs. The editing UI follows the schema instead of a general block canvas plus ACF.
- **English-only v1 is a small model.** One language, no locale switcher, no parallel French pages. If French becomes a real publishing locale later, document-level localization (`@sanity/document-internationalization`) gives one document per language that can be published on its own. Short shared labels can use an internationalized array on the same document. Both are official plugins. Sanity does not ship Strapi’s built-in locale mode.
- **The overlap is finite.** WordPress keeps serving the live site while content is imported and checked. Cutover is a freeze, a redirect list, and retirement, not two CMSs in production.
- **Images, preview, and the page are one system.** Originals go into Sanity. Next.js renders them. Editors can preview the new templates before the WordPress site is switched off.

## Cons

- **The 224 product pages have to be remodelled, not pasted.** Spec accordions, image sliders, and similar-watches blocks do not drop into Studio as-is. Import gets title, collection, taxonomies, images, and the story. Repeating spec rows become fields where the pattern is consistent. Freeform paragraphs stay rich text. That modelling is the expensive part of the migration.
- **Editors leave wp-admin.** Anyone who publishes watches learns Studio. The win depends on the schema being obvious: a watch form, not a blank page builder.
- **Sanity is a hosted content platform.** Studio, the Content Lake, and bandwidth sit on a Sanity plan. AI translation (AI Assist) is a Growth-plan feature and still needs a person to review it. It is not required for the English launch.
- **Localization is a plugin choice, not a core switch.** There is no Strapi-style `locale` on the content type and no `?locale=` on the API. Document-level translations are separate documents joined by translation metadata. Field-level translations are an array of `{ language, value }`. GROQ filters the language in the query. For v1 this is irrelevant. It matters the day French is a real locale.
- **A set of site jobs is application work.** Forms, Mailchimp, reCAPTCHA, Axeptio, GTM, search, the retailers map, the press zip, and redirects are built in Next.js. Sanity does not replace them.
- **Data cleanup happens during the import.** Taxonomy terms are duplicated across languages and split by spelling (`11.3`, `11.3mm`, `11.3 mm`). Diameter in the accordion and diameter as a term are stored separately. The import has to pick one value per facet.
- **Portable Text and GROQ are Sanity-specific.** Content can be exported, and the rich text format is documented, but the editing UI, the query language, and the plugins do not move to another CMS without a second migration.
- **Two systems run until cutover.** WordPress remains the live site. Edits made there after the import has started have to be copied across, or the WordPress content has to be frozen before the final pass.

## Running cost

Worth a short note, as a range, not a quote. Figures are public list prices checked on 9 December 2026, in USD unless marked, and they exclude tax. The project cost of the rebuild is separate from this, and it is the larger number.

The new stack has two platform fees.

| | Plan for this site | List price |
| --- | --- | --- |
| Sanity | Growth. Free is the wrong plan: its datasets are public only, and it stops at the quota instead of billing overage. | $15 per editor seat / month. Viewers are included. Two editors is $30. |
| Vercel | Pro, for the production site. | $20 / month, one deploying seat included. Each extra person who can deploy is $20. Viewers are free. |

A small team lands around **$50–80 a month** before tax if usage stays inside the included quotas. Growth includes 25,000 documents, 100GB of assets, 100GB of bandwidth, and 1 million API CDN requests. This catalog is a few hundred documents, so the document cap is not the risk. Image weight and image traffic are. Asset storage over 100GB is $0.50 per GB, and bandwidth over 100GB is $0.30 per GB. Vercel Pro includes 1TB of data transfer and 10 million CDN requests. A site of this size should sit inside that. Form posts and press zips are the function usage.

Growth includes two datasets, and either can be private, so a private dataset for enquiries fits the plan. A further dataset is an add-on at $999 a month. Do not add one.

WordPress is not a single comparable bill, and we do not have their hosting invoice. That invoice is the number that decides whether the new platforms cost more or less. What can be counted is the commercial plugins this site can stop renewing once WordPress is retired. These are single-site list prices, not a confirmed receipt:

| Plugin on the site | List price |
| --- | --- |
| ACF Pro, Personal, 1 site | $49 / year |
| Polylang Pro, 1 site | €99 / year. Renewals are currently half that. |
| Gravity Forms, Basic, 1 site | $59 / year. The Mailchimp add-on requires at least Basic. They may already be on a higher or shared license. |
| WP Rocket, single site | $5 / month, billed yearly |
| Imagify | Unknown. The paid Growth plan is about $5 / month. They may be on the free quota. |
| WP Migrate | A per-developer license (Basic lists at $99 / year). Often an agency seat, not a line on this site. |

Those content plugins are on the order of **$25 a month**. The server under them is the rest. PHP 8.4, Redis, and WP Rocket mean a real host, not a cheap shared plan, and that bill is unread.

Mailchimp, Google Maps, Axeptio, and reCAPTCHA continue on either stack. Replacing Simple SMTP adds a small transactional-email line.

Do not write this up as a saving. Ask for the current hosting invoice and which of these licenses are billed to the client. Then the comparison is a fact.

## Phases

1. **Model.** Sanity schemas for watch, collection, facets, article, page, press kit, location, award, timeline entry, and snippet. English only.
2. **Migrate.** Import the live records while WordPress stays up. Editors check watches and press kits in Studio. Leave the 178 watches and 49 press records out unless a spot check shows they are unique.
3. **Build.** Next.js for the new identity: product pages, journal, collection archives, retailers map, press downloads, similar watches.
4. **Replace the edges.** Contact form, newsletter, Mailchimp, reCAPTCHA, Axeptio, GTM, search, and the redirect list.
5. **Cut over.** Freeze WordPress. Keep it read-only through launch for exports and any missed redirect, then retire it.

## Form capture

Both live forms sit on `/contact/`. Nothing else on the homepage, a sample watch, retailers, or press was a form. Other Gravity Forms may exist in wp-admin and simply not be embedded. Confirm the form list before build.

A submission can be a Sanity document. Sanity’s own forms guide treats that as a possible inbox, and uses Mailchimp or HubSpot as the usual bucket. For this site the document is an optional copy, not the pipeline. The app still checks reCAPTCHA and sends the email. The newsletter still goes to Mailchimp.

If they want the copy, it goes in a private dataset, written by a server-only token, and it is not published to the public content dataset. A published enquiry would be readable by the same API that serves the watches. Hiding that type from the people who edit watches is a custom access rule, which Sanity documents as an Enterprise feature. History and dataset exports keep the personal data, so a deletion request has to include those, and the privacy policy keeps the line that contact details are stored.

**Contact** (`gform_1`). Button “Forward my request”. Every field except CAPTCHA is required: name, email, country, international phone, subject, message, and a consent checkbox (“I agree to my personal data being processed in accordance with our privacy policy.”). The subject list is the routing key:

- Book an appointment
- Sales inquiry
- After sales service
- Marketing and advertising
- Press
- Careers and recruitment
- General

“Book an appointment” is a subject, not a calendar. There is no booking tool on the site. Mail today goes out through Simple SMTP. Who each subject notifies is still unread in Forms → Notifications. That routing is the piece to copy. If sales, press, after-sales, and careers are different inboxes, the new form keeps that split.

**Newsletter** (`gform_2`). One required email. Button “Subscribe”. Copy is latest news, new creations, and event invitations. The Mailchimp add-on is installed. Which form owns the feed is unconfirmed. Assume this form, and check it. The new app subscribes that address through the Mailchimp API. It does not also email the address to an inbox unless the current feed does something more than a list subscribe.

**What has to be decided with them**

- The inbox for each contact subject, taken from the Gravity Forms notifications.
- Whether the newsletter feed is Mailchimp only, and which audience.
- Whether old entries in `wp_gf_entry` are exported. They are personal data. Export them only if someone still works that history. They are not site content.
- The privacy policy. It says contact details are stored in their database. If the new app stores nothing and only emails the enquiry, that sentence changes. The consent checkbox stays.
- The mail transport that replaces Simple SMTP. SPF and DKIM move with it.
- reCAPTCHA stays on the contact form. Axeptio has to allow that script before the widget can run. The form itself is first-party and does not wait on a marketing cookie.

## Still to decide

These are outside the content model. Each one is a launch dependency.

- **URLs and SEO.** Watch URLs are `/collections/{collection}/{slug}/`. Journal, press, and the 16 pages have their own paths. Yoast titles and descriptions were not on the public REST payloads, so meta has to be read from the admin or the live HTML and stored on the Sanity documents. The sitemap moves to Next.js. Safe Redirect Manager rules are exported before cutover, including whatever sends old watches to `/historical-catalog/`.
- **Search.** The header is “Search for a watch, a reference”. Relevanssi’s index does not migrate. A reference is only searchable if the import lifts it out of the spec accordion into a field.
- **Tag manager.** The GTM container ID lives in WordPress settings. What the container fires, including form-submit events, is inside Google, not in the plugin. Export the container or have them list the tags before the snippet is copied. Axeptio already gates GTM.
- **Maps.** The retailers page loads Google Maps. The new locator needs the same key and billing account, and the map script stays behind consent.
- **Account and cart icons.** They are in the header. There is no WooCommerce. Treat them as unused theme markup unless someone is actually signing in or checking out somewhere the audit has not seen.
- **Press downloads.** “Download all” builds a zip on request today. Next.js builds that zip from the kit’s PDFs. French and English files stay attached to the same kit.
- **Who publishes.** The audit still does not say who uses wp-admin. Studio roles (who can edit a watch, who can only edit the journal) need that answer. Stream, the current activity log, does not come across. A new audit trail is a separate decision if they still want one.

## What would change this recommendation

Keep WordPress as the backend only if the people who publish watches must stay in wp-admin and there is no room to remodel the 224 product pages. That path still rebuilds the map, the press download, the sliders, and the forms in Next.js, and the article and spec bodies remain WordPress HTML.
