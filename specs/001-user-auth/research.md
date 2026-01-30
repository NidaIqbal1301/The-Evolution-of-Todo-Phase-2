# Research Summary: User Authentication & JWT Authorization

## Decision: JWT Token Storage Strategy
**Rationale**: For enhanced security, JWT tokens will be stored in memory (frontend state) rather than in localStorage or cookies. This prevents XSS attacks from accessing the token, though it means the token will be lost on page refresh. For our todo application, this is acceptable as users can be redirected to login on page refresh.

**Alternatives considered**:
- HttpOnly cookies: More secure against XSS but vulnerable to CSRF
- localStorage: Persistent but vulnerable to XSS
- Memory storage: Secure against XSS but not persistent across page refreshes

## Decision: JWT Verification Approach
**Rationale**: Using middleware-based JWT verification in FastAPI is the most appropriate approach as it centralizes authentication logic and applies it consistently across all protected endpoints. This follows FastAPI best practices and ensures all protected routes have the same authentication requirements.

**Alternatives considered**:
- Dependency injection per route: More granular control but repetitive
- Decorator-based approach: Similar to middleware but harder to maintain
- Middleware approach: Centralized, consistent, follows FastAPI conventions

## Decision: Better Auth Configuration
**Rationale**: Better Auth will be configured with JWT plugin enabled to work seamlessly with our FastAPI backend. The shared secret will be provided via environment variable (BETTER_AUTH_SECRET) as required by the specification.

**Alternatives considered**:
- Session-based authentication: Would require server-side session storage
- Custom JWT implementation: Would duplicate functionality already provided by Better Auth
- Better Auth with JWT: Leverages existing solution with proper JWT support

## Decision: Token Expiration Handling
**Rationale**: JWT tokens will have a reasonable expiration time (e.g., 15 minutes for access tokens) with refresh tokens for extended sessions. This balances security (short-lived tokens) with usability (refresh mechanism).

**Alternatives considered**:
- Long-lived tokens: More convenient but less secure
- Short-lived tokens with refresh: Good security but requires more complex handling
- Session-based: Different architecture entirely

## Decision: User Identity Extraction
**Rationale**: The JWT token will contain user identity information (user ID, email) that can be decoded by the FastAPI backend to identify the authenticated user. This enables proper user isolation as required by the specification.

**Alternatives considered**:
- Separate user lookup after JWT validation: Less efficient
- Client-provided user ID (unverified): Insecure
- JWT with embedded user data: Efficient and secure when properly signed