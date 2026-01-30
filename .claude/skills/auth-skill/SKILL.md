---
name: auth-skill
description: Implement secure authentication flows including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill – Secure Authentication

## Instructions

1. **Signup & Signin Flows**
   - Validate user input (email, password, identifiers)
   - Prevent duplicate accounts and enumeration attacks
   - Handle authentication errors safely without leaking information

2. **Password Security**
   - Hash passwords using bcrypt, argon2, or scrypt
   - Apply proper salting and cost factors
   - Verify passwords securely during signin
   - Never store or log plaintext passwords

3. **JWT Token Handling**
   - Generate signed JWT access tokens with short expiration
   - Issue refresh tokens securely
   - Validate, rotate, and revoke tokens correctly
   - Store tokens safely (httpOnly cookies or secure storage)

4. **Better Auth Integration**
   - Configure Better Auth according to security best practices
   - Integrate with existing signup and signin flows
   - Ensure token handling aligns with Better Auth standards
   - Avoid bypassing core authentication checks

## Best Practices

- Follow OWASP Top 10 authentication guidelines
- Use environment variables for secrets and keys
- Apply least-privilege access control
- Implement logout and session invalidation
- Prefer secure defaults over convenience
- Keep auth logic consistent across frontend and backend

## Example Structure

```ts
// Signup
const hashedPassword = await hashPassword(password);
await createUser({ email, password: hashedPassword });

// Signin
const isValid = await verifyPassword(password, user.password);
if (!isValid) throw new AuthError("Invalid credentials");

// JWT
const accessToken = createAccessToken(user.id);
const refreshToken = createRefreshToken(user.id);
