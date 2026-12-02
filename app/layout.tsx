import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Minda Optima | Link Hub",
  description: "Semua link penting Minda Optima dalam satu tempat.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ms">
      <body>{children}</body>
    </html>
  );
}
