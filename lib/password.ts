// Node-only (uses `crypto`) — never import this from proxy.ts / middleware
// or any other code that runs on the Edge runtime.
import { createHash, timingSafeEqual } from "crypto";

// Constant-time comparison against the single shared staff password, so a
// slow string === doesn't leak timing information about how much of the
// password matched.
export function verifyStaffPassword(input: string): boolean {
  const expected = process.env.STAFF_PASSWORD;
  if (!expected) {
    throw new Error("STAFF_PASSWORD env var is not set. Add one in .env.");
  }
  const a = createHash("sha256").update(input).digest();
  const b = createHash("sha256").update(expected).digest();
  return timingSafeEqual(a, b);
}
