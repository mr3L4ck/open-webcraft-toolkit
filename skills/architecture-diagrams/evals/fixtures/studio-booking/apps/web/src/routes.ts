// Synthetic route registry for Studio Booking.
export const routes = [
  { path: "/", page: "MarketingHome", access: "public" },
  { path: "/sign-in", page: "SignInPage", access: "public" },
  { path: "/app/bookings", page: "BookingPage", access: "authenticated" },
  { path: "/app/settings", page: "WorkspaceSettingsPage", access: "authenticated" },
] as const;
