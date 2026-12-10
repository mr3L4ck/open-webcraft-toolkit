// Test intent fixture: the cases are descriptive, not executable test setup.
describe("workspace booking routes", () => {
  it("rejects unauthenticated requests", () => {
    // Expected: 401 when Authorization is absent.
  });
  it("rejects users outside the requested workspace", () => {
    // Expected: 403 when membership check fails.
  });
  it("creates a booking for a workspace member", () => {
    // Expected: 201 with the created booking.
  });
});
