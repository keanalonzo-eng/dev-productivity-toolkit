import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Fraunces, Outfit } from "next/font/google";
import { business } from "@/data/business";
import { JsonLd } from "@/components/json-ld";
import "./globals.css";

const display = Fraunces({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-display",
});

const sans = Outfit({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-sans",
});

export const metadata: Metadata = {
  title: business.seo.title,
  description: business.description,
  ...(business.siteUrl
    ? {
        metadataBase: new URL(business.siteUrl),
        alternates: { canonical: "/" },
      }
    : {}),
  robots: business.seo.index
    ? { index: true, follow: true }
    : { index: false, follow: false },
  openGraph: {
    title: business.seo.title,
    description: business.description,
    locale: "en",
    type: "website",
    siteName: business.name,
    ...(business.siteUrl ? { url: business.siteUrl } : {}),
  },
  icons: { icon: "/favicon.svg" },
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang={business.language} className={`${display.variable} ${sans.variable}`}>
      <body>
        <JsonLd />
        {children}
      </body>
    </html>
  );
}
