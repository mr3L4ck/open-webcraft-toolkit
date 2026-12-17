export const mailProvider = {
  async send(message: { to: string; subject: string }) {
    // Synthetic adapter only. No network request is made.
    return { accepted: true, message };
  },
};
