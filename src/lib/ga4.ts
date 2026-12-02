type LeadEventInput = {
  eventId: string;
  clientId?: string;
  landingUrl?: string;
};

/**
 * Sends a server-side "generate_lead" event via GA4 Measurement Protocol.
 * Requires GA4_MEASUREMENT_ID (G-XXXXXXX) and GA4_API_SECRET env vars.
 * Docs: https://developers.google.com/analytics/devguides/collection/protocol/ga4
 */
export async function sendGa4LeadEvent(input: LeadEventInput) {
  const measurementId = process.env.GA4_MEASUREMENT_ID;
  const apiSecret = process.env.GA4_API_SECRET;

  if (!measurementId || !apiSecret) {
    return { skipped: true as const, reason: "GA4_MEASUREMENT_ID/GA4_API_SECRET not configured" };
  }

  // GA4 requires a client_id; if the browser didn't send one (e.g. _ga cookie),
  // fall back to a random id tied to this event.
  const clientId = input.clientId || input.eventId;

  const res = await fetch(
    `https://www.google-analytics.com/mp/collect?measurement_id=${measurementId}&api_secret=${apiSecret}`,
    {
      method: "POST",
      body: JSON.stringify({
        client_id: clientId,
        events: [
          {
            name: "generate_lead",
            params: {
              event_id: input.eventId,
              page_location: input.landingUrl,
            },
          },
        ],
      }),
    }
  );

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`GA4 Measurement Protocol error ${res.status}: ${text}`);
  }

  return { skipped: false as const };
}
