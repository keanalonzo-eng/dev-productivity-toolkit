import type { Business } from "@/data/business";

export function localBusinessJsonLd(business: Business): Record<string, unknown> {
  const data: Record<string, unknown> = {
    "@context": "https://schema.org",
    "@type": business.schemaType,
    name: business.name,
    description: business.description,
    address: {
      "@type": "PostalAddress",
      streetAddress: business.address.street,
      addressLocality: business.address.city,
      addressRegion: business.address.region,
      postalCode: business.address.postalCode,
      addressCountry: business.address.countryCode,
    },
    geo: {
      "@type": "GeoCoordinates",
      latitude: business.map.latitude,
      longitude: business.map.longitude,
    },
  };

  if (business.siteUrl) {
    data.url = business.siteUrl;
  }
  if (business.email) {
    data.email = business.email;
  }
  if (business.phone) {
    data.telephone = business.phone;
  }
  if (business.areaServed) {
    data.areaServed = business.areaServed;
  }
  if (business.hours.length > 0) {
    data.openingHoursSpecification = business.hours.map((slot) => ({
      "@type": "OpeningHoursSpecification",
      dayOfWeek: slot.days,
      opens: slot.opens,
      closes: slot.closes,
    }));
  }

  return data;
}
