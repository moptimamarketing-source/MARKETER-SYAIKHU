import { NextRequest, NextResponse } from "next/server";
import { randomUUID } from "node:crypto";
import { mindaOptimaRegistrationSchema } from "@/lib/registration-schema-mo";
import { createFirestoreDocument, updateFirestoreDocument } from "@/lib/firestore-rest";
import { sendMetaLeadEvent } from "@/lib/meta-capi";

const COLLECTION = "mo_registrations";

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

  const eventId = randomUUID();
  const clientIp =
    req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || undefined;
  const userAgent = req.headers.get("user-agent") || undefined;
  const landingUrl = req.headers.get("referer") || undefined;

  let docId: string;
  try {
    const doc = await createFirestoreDocument(COLLECTION, {
      branch: data.branch,
      childAge: data.childAge,
      childDob: data.childDob,
      readingLevel: data.readingLevel,
      healthIssues: data.healthIssues,
      classLanguage: data.classLanguage || null,
      startMonth: data.startMonth,
      phone: data.phone,
      status: "new",
      eventId,
      createdAt: new Date(),
    });
    docId = doc.id;
  } catch (err) {
    console.error("Firestore write failed", err);
    return NextResponse.json({ error: "Failed to save registration" }, { status: 500 });
  }

  // The lead is already saved — a Meta CAPI failure here must not fail the request.
  try {
    const result = await sendMetaLeadEvent({
      eventId,
      parentPhone: data.phone,
      clientIp,
      userAgent,
      landingUrl,
    });
    await updateFirestoreDocument(COLLECTION, docId, {
      metaCapiStatus: result.skipped ? "skipped" : "sent",
    });
  } catch (err) {
    console.error("Meta CAPI failed", err);
    await updateFirestoreDocument(COLLECTION, docId, { metaCapiStatus: "failed" }).catch(() => {});
  }

  return NextResponse.json({ ok: true, id: docId, eventId });
}
