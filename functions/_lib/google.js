// Server-side helper that talks to the Google Sheets API using a Service
// Account. Runs on Cloudflare Pages Functions (Workers runtime), so it only
// uses Web Crypto (crypto.subtle) and fetch - no Node.js APIs.
//
// Required environment variables (set as Cloudflare Pages secrets):
//   GOOGLE_SERVICE_ACCOUNT_EMAIL  - the service account's client_email
//   GOOGLE_PRIVATE_KEY            - the service account's private_key (PEM,
//                                    with real newlines or "\n" escapes)
//   GOOGLE_SPREADSHEET_ID         - the target spreadsheet's ID (the long
//                                    id in its URL between /d/ and /edit)
//
// See README.md for how to create the service account and share the sheet
// with it (read-only).

function base64urlFromString(str) {
  return btoa(str).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function base64urlFromArrayBuffer(buf) {
  const bytes = new Uint8Array(buf);
  let binary = "";
  for (let i = 0; i < bytes.length; i++) binary += String.fromCharCode(bytes[i]);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

async function importPrivateKey(pem) {
  const normalized = pem.includes("\\n") ? pem.replace(/\\n/g, "\n") : pem;
  const body = normalized
    .replace(/-----BEGIN PRIVATE KEY-----/, "")
    .replace(/-----END PRIVATE KEY-----/, "")
    .replace(/\s+/g, "");
  const binary = atob(body);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
  return crypto.subtle.importKey(
    "pkcs8",
    bytes.buffer,
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["sign"]
  );
}

async function getAccessToken(env) {
  if (!env.GOOGLE_SERVICE_ACCOUNT_EMAIL || !env.GOOGLE_PRIVATE_KEY || !env.GOOGLE_SPREADSHEET_ID) {
    throw new Error(
      "Missing Google credentials. Set GOOGLE_SERVICE_ACCOUNT_EMAIL, GOOGLE_PRIVATE_KEY and GOOGLE_SPREADSHEET_ID as Cloudflare Pages environment variables (see README.md)."
    );
  }

  const header = { alg: "RS256", typ: "JWT" };
  const now = Math.floor(Date.now() / 1000);
  const claim = {
    iss: env.GOOGLE_SERVICE_ACCOUNT_EMAIL,
    scope: "https://www.googleapis.com/auth/spreadsheets.readonly",
    aud: "https://oauth2.googleapis.com/token",
    exp: now + 3600,
    iat: now,
  };

  const encHeader = base64urlFromString(JSON.stringify(header));
  const encClaim = base64urlFromString(JSON.stringify(claim));
  const unsigned = `${encHeader}.${encClaim}`;

  const key = await importPrivateKey(env.GOOGLE_PRIVATE_KEY);
  const signature = await crypto.subtle.sign(
    "RSASSA-PKCS1-v1_5",
    key,
    new TextEncoder().encode(unsigned)
  );
  const jwt = `${unsigned}.${base64urlFromArrayBuffer(signature)}`;

  const resp = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body:
      "grant_type=" +
      encodeURIComponent("urn:ietf:params:oauth:grant-type:jwt-bearer") +
      "&assertion=" +
      jwt,
  });

  if (!resp.ok) {
    throw new Error(`Google auth failed (${resp.status}): ${await resp.text()}`);
  }
  const data = await resp.json();
  return data.access_token;
}

// Fetches several A1 ranges from the spreadsheet in one call.
// Returns an array of 2D value arrays, in the same order as `ranges`.
export async function getValuesBatch(env, ranges) {
  const token = await getAccessToken(env);
  const params = ranges.map((r) => `ranges=${encodeURIComponent(r)}`).join("&");
  const url =
    `https://sheets.googleapis.com/v4/spreadsheets/${env.GOOGLE_SPREADSHEET_ID}/values:batchGet` +
    `?${params}&valueRenderOption=FORMATTED_VALUE`;

  const resp = await fetch(url, { headers: { Authorization: `Bearer ${token}` } });
  if (!resp.ok) {
    throw new Error(`Sheets API error (${resp.status}): ${await resp.text()}`);
  }
  const data = await resp.json();
  return (data.valueRanges || []).map((vr) => vr.values || []);
}
