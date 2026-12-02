import { NextRequest, NextResponse } from "next/server";
import { Timestamp } from "firebase-admin/firestore";
import { registrationSchemaFirebase } from "@/lib/registration-schema-firebase";
import { getFirestoreDb } from "@/lib/firebase-admin";

/**
 * Learning demo route: same form data as /api/register, but written to
 * Firestore instead of Supabase. Kept separate on purpose so the original
 * Supabase-backed registration flow is untouched.
 */
export async function POST(req: NextRequest) {
  const json = await req.json().catch(() => null);
  if (!json) {
    return NextResponse.json({ error: "Invalid JSON body" }, { status: 400 });
  }

  const parsed = registrationSchemaFirebase.safeParse(json);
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
    const docRef = await db.collection("leads").add({
      parentName: data.parentName,
      parentPhone: data.parentPhone,
      parentEmail: data.parentEmail || null,
      childName: data.childName,
      childAge: data.childAge ?? null,
      branch: data.branch,
      preferredProgram: data.preferredProgram || null,
      notes: data.notes || null,
      status: "new",
      createdAt: Timestamp.now(),
    });

    return NextResponse.json({ ok: true, id: docRef.id });
  } catch (err) {
    console.error("Firestore write failed", err);
    return NextResponse.json({ error: "Failed to save registration" }, { status: 500 });
  }
}
