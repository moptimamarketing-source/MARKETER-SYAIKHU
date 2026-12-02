import { createHash } from "crypto";

// One-way hash so we never store a visitor's raw IP address.
export function hashIp(ip: string): string {
  return createHash("sha256").update(ip).digest("hex").slice(0, 16);
}
