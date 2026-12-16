# nextjs-showcase

A one-page Next.js site (App Router, TypeScript) for a small business: hero, services, gallery, contact, and a map. Business facts live in [`src/data/business.ts`](src/data/business.ts). The rest of the files are the layout.

The copy shipped here is a fictional studio, Studio Esempio, so the page has something to render. It is not a client and not a real listing. The phone is `+39 000 000 0000`, the email is `hello@example.com`, and the street is `Via Esempio 1`. `sample` is true, which shows a banner, and `seo.index` is false, which asks crawlers not to index the page (`app/robots.ts` disallows `/` as well).

The page does not load an analytics script, and it has no review count and no form backend. The gallery is inline graphics, not photographs. `next build` and `next dev` can send Next.js's own anonymous telemetry; that is separate from this site, and you can turn it off with `npx next telemetry disable` or `NEXT_TELEMETRY_DISABLED=1`.

## Requirements

Node.js 20.9 or newer. Next.js 16.5.2.

## Scripts

```bash
npm install
npm run dev
npm run build
npm start
```

`npm run dev` serves the page locally. `npm run build` is the check used in CI.

Fonts are [Fraunces](https://fonts.google.com/specimen/Fraunces) and [Outfit](https://fonts.google.com/specimen/Outfit), loaded by `next/font` at build time. Headings use tight letter-spacing, set in `src/app/globals.css`.

## Swap in a business

Edit `src/data/business.ts` only, until you want to change the design:

- Replace the name, description, address, phone, email, hours, services, and gallery captions.
- Set `siteUrl` to the real origin, including `https://`, when you have one. Canonical and Open Graph URLs are omitted while it is empty.
- Set `schemaType` to a more specific [schema.org LocalBusiness subtype](https://schema.org/LocalBusiness) if one fits, such as `Bakery`. The page emits JSON-LD for that type. It does not emit `aggregateRating`.
- Set `sample` to false and `seo.index` to true only after the listing is real.
- Gallery tiles are patterns named `bands`, `grid`, `arcs`, and `dots`. Replace `GalleryMark` when you have photos.
- The map is an OpenStreetMap embed of `map.latitude` / `map.longitude`. No API key. The sample pin is a point in central Bologna, not a shop.

Section labels (Services, Gallery, Contact) are English, in the components. `language` sets `<html lang>`. Change the components if you translate the interface.

## Contact form

While `contact.formAction` is empty, the fields are read-only and the button does nothing.

To send messages through the contact workflow in `n8n-templates/contact-form-to-email-and-sheet`, set `formAction` to the production webhook URL n8n shows (`https://<your-n8n>/webhook/contact-form`). The form POSTs fields named `name`, `email`, `phone`, and `message`. The browser then shows the workflow's thank-you page. Activate that workflow only after a test submission writes the email and the sheet row.

## License

MIT. See the repository `LICENSE`.
