import { z } from "zod";
import { BRANCHES } from "./branches";

// Field structure mirrors the existing lead form at whatsform.com/fmo11
// (no parent/child name — collected later over WhatsApp).
export const CLASS_LANGUAGES = ["Bahasa Melayu", "Bahasa Inggeris"] as const;

export const mindaOptimaRegistrationSchema = z.object({
  branch: z.enum(BRANCHES),
  childAge: z.coerce.number().int().min(1).max(18),
  childDob: z.string().trim().min(1, "Sila isi tarikh lahir anak"),
  readingLevel: z.string().trim().min(2).max(300),
  healthIssues: z.string().trim().min(1).max(500),
  classLanguage: z.enum(CLASS_LANGUAGES).optional(),
  startMonth: z.string().trim().min(1, "Sila isi bila nak mula kelas"),
  phone: z
    .string()
    .trim()
    .regex(/^[0-9+\-\s]{8,20}$/, "Nombor telefon tidak sah"),

  // anti-spam: must stay empty, only a bot would fill it
  honeypot: z.string().max(0).optional().or(z.literal("")),
});

export type MindaOptimaRegistrationInput = z.infer<typeof mindaOptimaRegistrationSchema>;
