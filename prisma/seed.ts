import { PrismaClient } from "@prisma/client";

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
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
