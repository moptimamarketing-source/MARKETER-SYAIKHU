import { PrismaClient } from "@prisma/client";
import { hashPassword } from "../lib/password";

const prisma = new PrismaClient();

const links = [
  { slug: "whatsapp", title: "WhatsApp Kami", url: "https://wa.me/60123456789", icon: "💬", order: 1 },
  { slug: "daftar", title: "Daftar / Assessment Percuma", url: "https://mindaoptima.example.com/daftar", icon: "📝", order: 2 },
  { slug: "instagram", title: "Instagram", url: "https://instagram.com/mindaoptima", icon: "📷", order: 3 },
  { slug: "facebook", title: "Facebook", url: "https://facebook.com/mindaoptima", icon: "👍", order: 4 },
  { slug: "tiktok", title: "TikTok", url: "https://tiktok.com/@mindaoptima", icon: "🎵", order: 5 },
  { slug: "website", title: "Laman Web Rasmi", url: "https://mindaoptima.example.com", icon: "🌐", order: 6 },
];

async function main() {
  for (const l of links) {
    await prisma.link.upsert({
      where: { slug: l.slug },
      update: l,
      create: l,
    });
  }
  console.log(`Seeded ${links.length} links.`);

  const adminEmail = process.env.ADMIN_EMAIL;
  const adminPassword = process.env.ADMIN_PASSWORD;

  if (adminEmail && adminPassword) {
    await prisma.user.upsert({
      where: { email: adminEmail.toLowerCase() },
      update: {},
      create: {
        email: adminEmail.toLowerCase(),
        passwordHash: hashPassword(adminPassword),
        role: "ADMIN",
      },
    });
    console.log(`Admin user ready: ${adminEmail}`);
  } else {
    console.log("Set ADMIN_EMAIL and ADMIN_PASSWORD in .env to seed an admin user.");
  }
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
