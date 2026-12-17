type NewBooking = {
  workspaceId: string;
  createdBy: string;
  startsAt: string;
};

const rows: Array<NewBooking & { id: string; status: string }> = [];

export const bookingRepository = {
  async listByWorkspace(workspaceId: string) {
    return rows.filter((row) => row.workspaceId === workspaceId);
  },
  async insert(input: NewBooking) {
    const row = {
      ...input,
      id: `booking-${rows.length + 1}`,
      status: "confirmed",
    };
    rows.push(row);
    return row;
  },
};
