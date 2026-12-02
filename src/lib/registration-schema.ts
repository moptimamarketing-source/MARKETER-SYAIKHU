import { z } from "zod";
import { BRANCHES } from "./branches";

export const registrationSchema = z.object({
  parentName: z.string().trim().min(2).max(120),
  parentPhone: z
    .string()
    .trim()
    .regex(/^[0-9+\-\s]{8,20}$/, "Nombor telefon tidak sah"),
  parentEmail: z.string().trim().email().optional().or(z.literal("")),

  childName: z.string().trim().min(2).max(120),
  childAge: z.coerce.number().int().min(3).max(18).optional(),

  branch: z.enum(BRANCHES),
  preferredProgram: z.string().trim().max(120).optional().or(z.literal("")),
  notes: z.string().trim().max(1000).optional().or(z.literal("")),

  // marketing attribution, filled in client-side from the URL, hidden inputs
  utmSource: z.string().trim().max(120).optional().or(z.literal("")),
  utmMedium: z.string().trim().max(120).optional().or(z.literal("")),
  utmCampaign: z.string().trim().max(120).optional().or(z.literal("")),
  utmContent: z.string().trim().max(120).optional().or(z.literal("")),
  utmTerm: z.string().trim().max(120).optional().or(z.literal("")),
  fbclid: z.string().trim().max(255).optional().or(z.literal("")),
  gclid: z.string().trim().max(255).optional().or(z.literal("")),
  landingUrl: z.string().trim().max(2048).optional().or(z.literal("")),

  // anti-spam: must stay empty, only a bot would fill it
  honeypot: z.string().max(0).optional().or(z.literal("")),
});

export type RegistrationInput = z.infer<typeof registrationSchema>;
