import { NextRequest, NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";
import { hashIp } from "@/lib/hash";

export async function GET(
  request: NextRequest,
  { params }: { params: Promise<{ slug: string }> }
) {
  const { slug } = await params;
  const link = await prisma.link.findUnique({ where: { slug } });

  if (!link || !link.active) {
    return NextResponse.redirect(new URL("/", request.url));
  }

  const ip =
    request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ??
    request.headers.get("x-real-ip") ??
    "unknown";

  await prisma.click.create({
    data: {
      linkId: link.id,
      referrer: request.headers.get("referer") ?? null,
      userAgent: request.headers.get("user-agent") ?? null,
      ipHash: hashIp(ip),
    },
  });

  return NextResponse.redirect(link.url, { status: 302 });
}
