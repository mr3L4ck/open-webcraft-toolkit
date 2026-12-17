import { sendBookingReminder } from "../services/reminder-service";

// This is an in-process timer, not a durable queue or distributed scheduler.
export function startReminderScheduler(intervalMs: number) {
  return setInterval(async () => {
    await sendBookingReminder();
  }, intervalMs);
}
