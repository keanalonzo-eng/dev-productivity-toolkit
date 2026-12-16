import { business } from "@/data/business";
import { GalleryMark } from "@/components/gallery-mark";

export function Gallery() {
  return (
    <section id="gallery" aria-labelledby="gallery-title">
      <div className="wrap">
        <div className="section-heading">
          <h2 id="gallery-title">Gallery</h2>
          <p>
            These tiles are placeholders. Put photographs in <code>public</code> and point the
            captions at them.
          </p>
        </div>
        <div className="gallery">
          {business.gallery.map((item) => (
            <figure key={item.title}>
              <div className="frame">
                <GalleryMark pattern={item.pattern} />
              </div>
              <figcaption>
                <span>{item.title}</span>
                <span className="detail">{item.caption}</span>
              </figcaption>
            </figure>
          ))}
        </div>
      </div>
    </section>
  );
}
