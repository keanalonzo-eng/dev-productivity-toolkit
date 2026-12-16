import { business } from "@/data/business";

function Fields({ readOnly }: { readOnly: boolean }) {
  return (
    <>
      <label htmlFor="name">
        Name
        <input id="name" name="name" autoComplete="name" required={!readOnly} readOnly={readOnly} />
      </label>
      <label htmlFor="email">
        Email
        <input
          id="email"
          name="email"
          type="email"
          autoComplete="email"
          required={!readOnly}
          readOnly={readOnly}
        />
      </label>
      <label htmlFor="phone">
        Phone <span className="detail">(optional)</span>
        <input id="phone" name="phone" type="tel" autoComplete="tel" readOnly={readOnly} />
      </label>
      <label htmlFor="message">
        Message
        <textarea id="message" name="message" required={!readOnly} readOnly={readOnly} />
      </label>
    </>
  );
}

function Hours() {
  if (business.hours.length === 0) {
    return <p>No hours are listed in the data file.</p>;
  }
  return (
    <>
      <ul className="hours">
        {business.hours.map((slot) => (
          <li key={slot.label}>
            <span>{slot.label}</span>
            <span>
              {slot.opens}–{slot.closes}
            </span>
          </li>
        ))}
      </ul>
      <p className="detail">Days that are not listed are closed.</p>
    </>
  );
}

export function Contact() {
  const connected = business.contact.formAction.length > 0;
  const { latitude, longitude, label } = business.map;
  const pad = 0.008;
  const bbox = [longitude - pad, latitude - pad, longitude + pad, latitude + pad]
    .map((value) => value.toFixed(5))
    .join("%2C");
  const mapSrc = `https://www.openstreetmap.org/export/embed.html?bbox=${bbox}&layer=mapnik&marker=${latitude.toFixed(5)}%2C${longitude.toFixed(5)}`;
  const mapLink = `https://www.openstreetmap.org/?mlat=${latitude}&mlon=${longitude}#map=16/${latitude}/${longitude}`;

  return (
    <section id="contact" aria-labelledby="contact-title">
      <div className="wrap">
        <div className="section-heading">
          <h2 id="contact-title">Contact</h2>
          <p>{business.contact.intro}</p>
        </div>
        <div className="contact-grid">
          <div>
            <address>
              {business.address.street}
              <br />
              {business.address.postalCode} {business.address.city}
              <br />
              {business.address.region}, {business.address.country}
            </address>
            <p>
              <a href={`tel:${business.phoneHref}`}>{business.phone}</a>
              <br />
              <a href={`mailto:${business.email}`}>{business.email}</a>
            </p>
            <h3>Hours</h3>
            <Hours />
            <div className="map">
              <iframe title={label} src={mapSrc} loading="lazy" />
              <p className="detail">
                {label}{" "}
                <a href={mapLink}>Open this pin in OpenStreetMap</a>
              </p>
            </div>
          </div>
          <div>
            {connected ? (
              <form action={business.contact.formAction} method="post">
                <Fields readOnly={false} />
                <button type="submit">Send message</button>
              </form>
            ) : (
              <div>
                <p className="notice" role="note">
                  This form is not connected. It will not send a message. Set{" "}
                  <code>contact.formAction</code> in <code>src/data/business.ts</code> to your n8n
                  contact webhook, or write to {business.email}.
                </p>
                <Fields readOnly />
                <button type="button" disabled>
                  Form not connected
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
