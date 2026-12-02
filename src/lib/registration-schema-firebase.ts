import { z } from "zod";
import { BRANCHES } from "./branches";

// Simplified schema for the Firebase learning demo — no UTM/ad-tracking
// fields, just the core lead data.
export const registrationSchemaFirebase = z.object({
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

  // anti-spam: must stay empty, only a bot would fill it
  honeypot: z.string().max(0).optional().or(z.literal("")),
});

export type RegistrationInputFirebase = z.infer<typeof registrationSchemaFirebase>;
