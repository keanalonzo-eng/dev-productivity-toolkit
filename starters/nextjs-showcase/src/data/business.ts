/**
 * The only file you need to edit to swap in a business.
 *
 * `sample` is true on purpose. The page then shows a banner, and `seo.index`
 * asks crawlers not to index it. The copy is a fictional studio so the layout
 * has something to render. It is not a client and not a real listing.
 * Replace every field, set `sample` to false, and set `seo.index` to true
 * only when the text, address, and phone are the real ones.
 */

export type GalleryPattern = "bands" | "grid" | "arcs" | "dots";

export type OpeningHours = {
  label: string;
  days: string[];
  opens: string;
  closes: string;
};

export type Business = {
  sample: boolean;
  name: string;
  tagline: string;
  description: string;
  language: string;
  schemaType: string;
  areaServed: string;
  email: string;
  phone: string;
  phoneHref: string;
  siteUrl: string;
  address: {
    street: string;
    city: string;
    region: string;
    postalCode: string;
    country: string;
    countryCode: string;
  };
  map: {
    latitude: number;
    longitude: number;
    label: string;
  };
  hours: OpeningHours[];
  services: {
    name: string;
    summary: string;
    detail: string;
  }[];
  gallery: {
    title: string;
    caption: string;
    pattern: GalleryPattern;
  }[];
  contact: {
    formAction: string;
    intro: string;
  };
  seo: {
    index: boolean;
    title: string;
  };
};

export const business: Business = {
  sample: true,
  name: "Studio Esempio",
  tagline: "A one-page site for a neighbourhood studio.",
  description:
    "Sample text so you can see the type, the spacing, and the sections. Replace it with what the business actually does.",
  language: "en",
  schemaType: "LocalBusiness",
  areaServed: "Bologna",
  email: "hello@example.com",
  phone: "+39 000 000 0000",
  phoneHref: "+390000000000",
  siteUrl: "",
  address: {
    street: "Via Esempio 1",
    city: "Bologna",
    region: "Emilia-Romagna",
    postalCode: "40121",
    country: "Italy",
    countryCode: "IT",
  },
  map: {
    latitude: 44.494,
    longitude: 11.343,
    label: "Sample pin in central Bologna. It is not a real shop.",
  },
  hours: [
    {
      label: "Monday–Friday",
      days: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      opens: "09:00",
      closes: "18:00",
    },
    {
      label: "Saturday",
      days: ["Saturday"],
      opens: "09:00",
      closes: "13:00",
    },
  ],
  services: [
    {
      name: "Websites",
      summary: "A single page with your services, photos, and a way to write to you.",
      detail: "Sample service. Replace this with something you sell, or delete the row.",
    },
    {
      name: "Photographs",
      summary: "Pictures of the place and the work, prepared for this page.",
      detail: "Sample service. The gallery below is drawn graphics, not a portfolio.",
    },
    {
      name: "A written reply",
      summary: "Messages from the form, once you connect it, land in your inbox.",
      detail: "Sample service. The form on this page does not submit until contact.formAction is set.",
    },
  ],
  gallery: [
    {
      title: "Storefront",
      caption: "Replace with a photo of the place.",
      pattern: "bands",
    },
    {
      title: "Detail",
      caption: "Replace with a close-up of the work.",
      pattern: "grid",
    },
    {
      title: "Interior",
      caption: "Replace with a photo of the room.",
      pattern: "arcs",
    },
    {
      title: "Process",
      caption: "Replace with a photo of the work being made.",
      pattern: "dots",
    },
  ],
  contact: {
    formAction: "",
    intro:
      "Call, write, or visit during the hours below. Those hours are sample hours, and the street is not a real address.",
  },
  seo: {
    index: false,
    title: "Studio Esempio · Bologna",
  },
};
