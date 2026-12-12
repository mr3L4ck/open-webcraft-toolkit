import type { FastifyInstance } from "fastify";
import { createBooking, listBookings } from "../services/booking-service";
import { requireWorkspaceMember } from "../middleware/require-user";

const memberships = [
  { userId: "user-demo-1", workspaceId: "workspace-demo-1" },
];

export async function bookingRoutes(app: FastifyInstance) {
  app.get("/workspaces/:workspaceId/bookings", async (request: any, reply) => {
    const { workspaceId } = request.params;
    const allowed = await requireWorkspaceMember(
      request.user.userId,
      workspaceId,
      memberships,
    );
    if (!allowed) return reply.code(403).send({ error: "forbidden" });
    return listBookings(workspaceId);
  });

  app.post("/workspaces/:workspaceId/bookings", async (request: any, reply) => {
    const { workspaceId } = request.params;
    const allowed = await requireWorkspaceMember(
      request.user.userId,
      workspaceId,
      memberships,
    );
    if (!allowed) return reply.code(403).send({ error: "forbidden" });
    const body = request.body as { startsAt?: string };
    if (!body?.startsAt || Number.isNaN(Date.parse(body.startsAt))) {
      return reply.code(400).send({ error: "invalid_starts_at" });
    }
    const booking = await createBooking(workspaceId, request.user.userId, body.startsAt);
    return reply.code(201).send(booking);
  });
}
