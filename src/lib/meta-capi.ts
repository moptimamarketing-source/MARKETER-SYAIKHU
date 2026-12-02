import { createHash } from "node:crypto";

function sha256(value: string) {
  return createHash("sha256").update(value.trim().toLowerCase()).digest("hex");
}

type LeadEventInput = {
  eventId: string;
  parentEmail?: string;
  parentPhone: string;
  clientIp?: string;
  userAgent?: string;
  fbclid?: string;
  landingUrl?: string;
};

/**
 * Sends a server-side "Lead" event to Meta's Conversions API.
 * Server-side CAPI is more reliable than the browser pixel alone
 * (works even with ad blockers / iOS tracking restrictions).
 *
 * Requires FB_PIXEL_ID and FB_ACCESS_TOKEN env vars.
 * Docs: https://developers.facebook.com/docs/marketing-api/conversions-api
 */
export async function sendMetaLeadEvent(input: LeadEventInput) {
  const pixelId = process.env.FB_PIXEL_ID;
  const accessToken = process.env.FB_ACCESS_TOKEN;

  if (!pixelId || !accessToken) {
    return { skipped: true as const, reason: "FB_PIXEL_ID/FB_ACCESS_TOKEN not configured" };
  }

  const userData: Record<string, unknown> = {
    ph: [sha256(input.parentPhone.replace(/[^0-9]/g, ""))],
  };
  if (input.parentEmail) userData.em = [sha256(input.parentEmail)];
  if (input.clientIp) userData.client_ip_address = input.clientIp;
  if (input.userAgent) userData.client_user_agent = input.userAgent;
  if (input.fbclid) userData.fbc = `fb.1.${Date.now()}.${input.fbclid}`;

  const body = {
    data: [
      {
        event_name: "Lead",
        event_time: Math.floor(Date.now() / 1000),
        event_id: input.eventId,
        action_source: "website",
        event_source_url: input.landingUrl,
        user_data: userData,
      },
    ],
  };

  const res = await fetch(
    `https://graph.facebook.com/v21.0/${pixelId}/events?access_token=${accessToken}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    }
  );

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Meta CAPI error ${res.status}: ${text}`);
  }

  return { skipped: false as const, response: await res.json() };
}
