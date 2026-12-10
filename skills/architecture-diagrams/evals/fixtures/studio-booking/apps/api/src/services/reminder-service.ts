import { mailProvider } from "../integrations/mail-provider";

export async function sendBookingReminder() {
  // The fixture has no real booking query or actual mail delivery.
  return mailProvider.send({ to: "synthetic@example.invalid", subject: "Reminder" });
}
