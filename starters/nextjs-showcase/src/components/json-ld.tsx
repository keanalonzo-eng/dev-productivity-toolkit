import { business } from "@/data/business";
import { localBusinessJsonLd } from "@/lib/json-ld";

export function JsonLd() {
  const json = JSON.stringify(localBusinessJsonLd(business));
  return (
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />
  );
}
