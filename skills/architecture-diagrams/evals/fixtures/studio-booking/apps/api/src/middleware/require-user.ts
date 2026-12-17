export type UserIdentity = { userId: string };

declare module "fastify" {
  interface FastifyRequest {
    user: UserIdentity | null;
  }
}

// Synthetic identity adapter. It deliberately does not validate real tokens.
export async function requireUser(request: any, reply: any) {
  const authorization = request.headers.authorization;
  if (typeof authorization !== "string" || !authorization.startsWith("Bearer ")) {
    return reply.code(401).send({ error: "unauthorized" });
  }
  const token = authorization.slice("Bearer ".length);
  if (!token.startsWith("synthetic-user:")) {
    return reply.code(401).send({ error: "unauthorized" });
  }
  request.user = { userId: token.slice("synthetic-user:".length) };
}

export async function requireWorkspaceMember(
  userId: string,
  workspaceId: string,
  memberships: Array<{ userId: string; workspaceId: string }>,
) {
  return memberships.some(
    (membership) =>
      membership.userId === userId && membership.workspaceId === workspaceId,
  );
}
