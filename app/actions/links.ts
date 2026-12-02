"use server";

import { revalidatePath } from "next/cache";
import { prisma } from "@/lib/prisma";
import { requireAdmin } from "@/lib/session";

function slugify(input: string): string {
  return input
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 60);
}

export async function createLinkAction(formData: FormData) {
  await requireAdmin();

  const title = String(formData.get("title") ?? "").trim();
  const url = String(formData.get("url") ?? "").trim();
  const icon = String(formData.get("icon") ?? "").trim() || "🔗";
  let slug = String(formData.get("slug") ?? "").trim();
  const order = Number(formData.get("order") ?? 0) || 0;

  if (!title || !url) throw new Error("Title and URL are required.");
  if (!slug) slug = slugify(title);
  else slug = slugify(slug);
  if (!slug) throw new Error("Could not derive a slug from the title.");

  new URL(url); // throws if invalid

  await prisma.link.create({
    data: { title, url, icon, slug, order },
  });

  revalidatePath("/admin");
  revalidatePath("/dashboard");
  revalidatePath("/");
}

export async function updateLinkAction(formData: FormData) {
  await requireAdmin();

  const id = String(formData.get("id") ?? "");
  const title = String(formData.get("title") ?? "").trim();
  const url = String(formData.get("url") ?? "").trim();
  const icon = String(formData.get("icon") ?? "").trim() || "🔗";
  const order = Number(formData.get("order") ?? 0) || 0;
  const active = formData.get("active") === "on";

  if (!id || !title || !url) throw new Error("Missing required fields.");
  new URL(url);

  await prisma.link.update({
    where: { id },
    data: { title, url, icon, order, active },
  });

  revalidatePath("/admin");
  revalidatePath("/dashboard");
  revalidatePath("/");
}

export async function deleteLinkAction(formData: FormData) {
  await requireAdmin();

  const id = String(formData.get("id") ?? "");
  if (!id) throw new Error("Missing link id.");

  await prisma.link.delete({ where: { id } });

  revalidatePath("/admin");
  revalidatePath("/dashboard");
  revalidatePath("/");
}
