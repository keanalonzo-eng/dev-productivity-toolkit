import { business } from "@/data/business";

export function Services() {
  return (
    <section id="services" aria-labelledby="services-title">
      <div className="wrap">
        <div className="section-heading">
          <h2 id="services-title">Services</h2>
          <p>What a customer can ask you for. Three rows is enough until you have more to say.</p>
        </div>
        <ol className="services">
          {business.services.map((service, index) => (
            <li key={service.name}>
              <span className="index">{String(index + 1).padStart(2, "0")}</span>
              <div>
                <h3>{service.name}</h3>
                <p>{service.summary}</p>
                <p className="detail">{service.detail}</p>
              </div>
            </li>
          ))}
        </ol>
      </div>
    </section>
  );
}
