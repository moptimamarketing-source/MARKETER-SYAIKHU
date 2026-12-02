import { NextRequest, NextResponse } from "next/server";
import { Timestamp } from "firebase-admin/firestore";
import { mindaOptimaRegistrationSchema } from "@/lib/registration-schema-mo";
import { getFirestoreDb } from "@/lib/firebase-admin";

export async function POST(req: NextRequest) {
  const json = await req.json().catch(() => null);
  if (!json) {
    return NextResponse.json({ error: "Invalid JSON body" }, { status: 400 });
  }

  const parsed = mindaOptimaRegistrationSchema.safeParse(json);
  if (!parsed.success) {
    return NextResponse.json(
      { error: "Validation failed", issues: parsed.error.issues },
      { status: 400 }
    );
  }

  const data = parsed.data;

  // Honeypot caught something — silently pretend success, don't store it.
  if (data.honeypot) {
    return NextResponse.json({ ok: true });
  }

  const db = getFirestoreDb();
  try {
    const docRef = await db.collection("mo_registrations").add({
      branch: data.branch,
      slot: data.slot,
      childNickname: data.childNickname,
      childAge: data.childAge,
      readingLevels: data.readingLevels,
      languages: data.languages,
      specialNeeds: data.specialNeeds || null,
      guardianName: data.guardianName,
      guardianWhatsapp: data.guardianWhatsapp,
      consentPhotos: data.consentPhotos ?? false,
      consentMarketing: data.consentMarketing ?? false,
      status: "new",
      createdAt: Timestamp.now(),
    });

    return NextResponse.json({ ok: true, id: docRef.id });
  } catch (err) {
    console.error("Firestore write failed", err);
    return NextResponse.json({ error: "Failed to save registration" }, { status: 500 });
  }
}
