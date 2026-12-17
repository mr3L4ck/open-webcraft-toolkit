import Fastify from "fastify";
import { bookingRoutes } from "./routes/bookings";
import { requireUser } from "./middleware/require-user";

export function buildServer() {
  const app = Fastify({ logger: true });
  app.decorateRequest("user", null);
  app.addHook("preHandler", requireUser);
  app.register(bookingRoutes, { prefix: "/api" });
  app.get("/health", async () => ({ status: "ok" }));
  return app;
}
