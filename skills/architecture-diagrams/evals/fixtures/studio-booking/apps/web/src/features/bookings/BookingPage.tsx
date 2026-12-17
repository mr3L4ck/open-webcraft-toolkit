// Simplified static fixture: a real app would supply framework/runtime wiring.
type Booking = { id: string; startsAt: string; status: string };

export async function loadBookings(
  apiBaseUrl: string,
  accessToken: string,
  workspaceId: string,
): Promise<Booking[]> {
  const response = await fetch(
    `${apiBaseUrl}/api/workspaces/${workspaceId}/bookings`,
    { headers: { Authorization: `Bearer ${accessToken}` } },
  );
  if (!response.ok) throw new Error("Could not load bookings");
  return response.json() as Promise<Booking[]>;
}

export async function createBooking(
  apiBaseUrl: string,
  accessToken: string,
  workspaceId: string,
  startsAt: string,
): Promise<Booking> {
  const response = await fetch(
    `${apiBaseUrl}/api/workspaces/${workspaceId}/bookings`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${accessToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ startsAt }),
    },
  );
  if (!response.ok) throw new Error("Could not create booking");
  return response.json() as Promise<Booking>;
}
