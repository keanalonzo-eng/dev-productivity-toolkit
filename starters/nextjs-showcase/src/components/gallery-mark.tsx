import type { GalleryPattern } from "@/data/business";

type GalleryMarkProps = {
  pattern: GalleryPattern;
};

export function GalleryMark({ pattern }: GalleryMarkProps) {
  switch (pattern) {
    case "bands":
      return (
        <svg viewBox="0 0 800 640" role="img" aria-hidden="true">
          <rect width="800" height="640" fill="currentColor" />
          <g fill="none" stroke="#f3efe6" strokeWidth="14">
            <path d="M0 120 H800" />
            <path d="M0 250 H800" />
            <path d="M0 410 H800" />
            <path d="M0 540 H800" stroke="#8c2f24" />
          </g>
        </svg>
      );
    case "grid":
      return (
        <svg viewBox="0 0 800 600" role="img" aria-hidden="true">
          <rect width="800" height="600" fill="currentColor" />
          <g stroke="#f3efe6" strokeWidth="1">
            {Array.from({ length: 8 }, (_, index) => (
              <line key={`v${index}`} x1={80 + index * 80} y1="40" x2={80 + index * 80} y2="560" />
            ))}
            {Array.from({ length: 6 }, (_, index) => (
              <line key={`h${index}`} x1="40" y1={70 + index * 80} x2="760" y2={70 + index * 80} />
            ))}
          </g>
          <rect x="240" y="150" width="240" height="160" fill="#8c2f24" />
        </svg>
      );
    case "arcs":
      return (
        <svg viewBox="0 0 800 600" role="img" aria-hidden="true">
          <rect width="800" height="600" fill="currentColor" />
          <g fill="none" stroke="#f3efe6" strokeWidth="10">
            <circle cx="180" cy="420" r="220" />
            <circle cx="180" cy="420" r="140" />
            <circle cx="560" cy="180" r="160" stroke="#8c2f24" />
          </g>
        </svg>
      );
    case "dots":
      return (
        <svg viewBox="0 0 800 600" role="img" aria-hidden="true">
          <rect width="800" height="600" fill="currentColor" />
          {Array.from({ length: 48 }, (_, index) => {
            const column = index % 8;
            const row = Math.floor(index / 8);
            return <circle key={index} cx={70 + column * 90} cy={60 + row * 85} r="7" fill="#f3efe6" />;
          })}
          <circle cx="520" cy="315" r="36" fill="#8c2f24" />
        </svg>
      );
    default: {
      const exhaustive: never = pattern;
      return exhaustive;
    }
  }
}
