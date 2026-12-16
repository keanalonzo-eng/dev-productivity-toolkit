import { business } from "@/data/business";

export function SiteFooter() {
  return (
    <footer className="site-footer">
      <div className="wrap footer-inner">
        <p>
          {business.name}
          <span> · {business.address.city}</span>
        </p>
        {business.sample ? <p>Sample content. Not a real business.</p> : null}
        <p>
          Starter by{" "}
          <a href="https://github.com/keanalonzo-eng/dev-productivity-toolkit">Kean Alonzo</a>
        </p>
      </div>
    </footer>
  );
}
