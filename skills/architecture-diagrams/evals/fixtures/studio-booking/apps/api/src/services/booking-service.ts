import { bookingRepository } from "../repositories/booking-repository";

export async function listBookings(workspaceId: string) {
  return bookingRepository.listByWorkspace(workspaceId);
}

export async function createBooking(
  workspaceId: string,
  createdBy: string,
  startsAt: string,
) {
  return bookingRepository.insert({ workspaceId, createdBy, startsAt });
}
