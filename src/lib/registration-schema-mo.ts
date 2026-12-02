import { z } from "zod";
import { BRANCHES } from "./branches";

export const CLASS_SLOTS = [
  "Slot 1 (9:00 - 10:30 pagi)",
  "Slot 2 (11:00 pagi - 12:30 tengahari)",
] as const;

export const READING_LEVELS = [
  "Belum mengenal huruf",
  "Mengenal huruf",
  "Boleh mengeja",
  "Boleh membaca ayat mudah",
  "Lancar membaca",
] as const;

export const LANGUAGES = ["Bahasa Malaysia", "Bahasa Inggeris", "Bahasa Cina"] as const;

export const mindaOptimaRegistrationSchema = z.object({
  branch: z.enum(BRANCHES),
  slot: z.enum(CLASS_SLOTS),

  childNickname: z.string().trim().min(2).max(60),
  childAge: z.coerce.number().int().min(3).max(18),
  readingLevels: z.array(z.enum(READING_LEVELS)).min(1, "Pilih sekurang-kurangnya satu"),
  languages: z.array(z.enum(LANGUAGES)).min(1, "Pilih sekurang-kurangnya satu"),
  specialNeeds: z.string().trim().max(500).optional().or(z.literal("")),

  guardianName: z.string().trim().min(2).max(120),
  guardianWhatsapp: z
    .string()
    .trim()
    .regex(/^[0-9+\-\s]{8,20}$/, "Nombor WhatsApp tidak sah"),

  consentRequired: z
    .boolean()
    .refine((v) => v === true, { message: "Anda perlu bersetuju untuk teruskan" }),
  consentPhotos: z.boolean().optional(),
  consentMarketing: z.boolean().optional(),

  // anti-spam: must stay empty, only a bot would fill it
  honeypot: z.string().max(0).optional().or(z.literal("")),
});

export type MindaOptimaRegistrationInput = z.infer<typeof mindaOptimaRegistrationSchema>;
