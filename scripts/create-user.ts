import { PrismaClient } from "@prisma/client";
import { hashPassword } from "../lib/password";

const prisma = new PrismaClient();

async function main() {
  const [email, password, role] = process.argv.slice(2);

  if (!email || !password) {
    console.error("Usage: npm run create-user -- <email> <password> [ADMIN|STAFF]");
    process.exit(1);
  }

  const normalizedRole = role === "ADMIN" ? "ADMIN" : "STAFF";

  const user = await prisma.user.upsert({
    where: { email: email.toLowerCase() },
    update: { passwordHash: hashPassword(password), role: normalizedRole },
    create: { email: email.toLowerCase(), passwordHash: hashPassword(password), role: normalizedRole },
  });

  console.log(`User ready: ${user.email} (${user.role})`);
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
