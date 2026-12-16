import { business } from "@/data/business";

export function Hero() {
  return (
    <section className="hero" id="top" aria-labelledby="business-name">
      <div className="wrap">
        <p className="kicker">
          {business.address.city}
          {business.sample ? " · sample" : ""}
        </p>
        <h1 id="business-name">{business.name}</h1>
        <p className="tagline">{business.tagline}</p>
        <p className="lede">{business.description}</p>
        <p className="hero-actions">
          <a className="button" href="#contact">
            Contact
          </a>
          <a className="text-link" href="#services">
            Services
          </a>
        </p>
      </div>
    </section>
  );
}
