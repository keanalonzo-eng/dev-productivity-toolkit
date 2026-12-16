import { business } from "@/data/business";
import { Contact } from "@/components/contact";
import { Gallery } from "@/components/gallery";
import { Hero } from "@/components/hero";
import { Services } from "@/components/services";
import { SiteFooter } from "@/components/site-footer";
import { SiteHeader } from "@/components/site-header";

export default function HomePage() {
  return (
    <>
      <a className="skip" href="#content">
        Skip to content
      </a>
      <SiteHeader />
      {business.sample ? (
        <div className="sample-banner">
          <p className="wrap" role="note">
            Sample content for a fictional studio. Replace <code>src/data/business.ts</code> before
            you publish. Search engines are asked not to index this page while{" "}
            <code>seo.index</code> is false.
          </p>
        </div>
      ) : null}
      <main id="content">
        <Hero />
        <Services />
        <Gallery />
        <Contact />
      </main>
      <SiteFooter />
    </>
  );
}
