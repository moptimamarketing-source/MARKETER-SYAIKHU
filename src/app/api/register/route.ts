import { NextRequest, NextResponse } from "next/server";
import { randomUUID } from "node:crypto";
import { registrationSchema } from "@/lib/registration-schema";
import { getSupabaseServerClient } from "@/lib/supabase-server";
import { sendMetaLeadEvent } from "@/lib/meta-capi";
import { sendGa4LeadEvent } from "@/lib/ga4";

export async function POST(req: NextRequest) {
  const json = await req.json().catch(() => null);
  if (!json) {
    return NextResponse.json({ error: "Invalid JSON body" }, { status: 400 });
  }

  const parsed = registrationSchema.safeParse(json);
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

  const supabase = getSupabaseServerClient();
  const { data: inserted, error } = await supabase
    .from("registrations")
    .insert({
      parent_name: data.parentName,
      parent_phone: data.parentPhone,
      parent_email: data.parentEmail || null,
      child_name: data.childName,
      child_age: data.childAge ?? null,
      branch: data.branch,
      preferred_program: data.preferredProgram || null,
      notes: data.notes || null,
      utm_source: data.utmSource || null,
      utm_medium: data.utmMedium || null,
      utm_campaign: data.utmCampaign || null,
      utm_content: data.utmContent || null,
      utm_term: data.utmTerm || null,
      fbclid: data.fbclid || null,
      gclid: data.gclid || null,
      landing_url: data.landingUrl || null,
      event_id: eventId,
    })
    .select("id")
    .single();

  if (error) {
    console.error("Supabase insert failed", error);
    return NextResponse.json({ error: "Failed to save registration" }, { status: 500 });
  }

  // Fire-and-track conversion events. Failures here must not fail the
  // registration itself — the lead is already saved.
  const [metaResult, ga4Result] = await Promise.allSettled([
    sendMetaLeadEvent({
      eventId,
      parentEmail: data.parentEmail || undefined,
      parentPhone: data.parentPhone,
      clientIp,
      userAgent,
      fbclid: data.fbclid || undefined,
      landingUrl: data.landingUrl || undefined,
    }),
    sendGa4LeadEvent({
      eventId,
      landingUrl: data.landingUrl || undefined,
    }),
  ]);

  await supabase
    .from("registrations")
    .update({
      meta_capi_status: metaResult.status === "fulfilled" ? "sent" : "failed",
      ga4_status: ga4Result.status === "fulfilled" ? "sent" : "failed",
    })
    .eq("id", inserted.id);

  if (metaResult.status === "rejected") {
    console.error("Meta CAPI failed", metaResult.reason);
  }
  if (ga4Result.status === "rejected") {
    console.error("GA4 event failed", ga4Result.reason);
  }

  return NextResponse.json({ ok: true, id: inserted.id, eventId });
}
