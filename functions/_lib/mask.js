// Masks a phone number so the dashboard never shows the full number.
// "60129170166" -> "6012******66"
export function maskPhone(value) {
  if (!value) return "";
  const digits = String(value).replace(/\D/g, "");
  if (digits.length <= 6) return "*".repeat(digits.length);
  return digits.slice(0, 4) + "*".repeat(digits.length - 6) + digits.slice(-2);
}
