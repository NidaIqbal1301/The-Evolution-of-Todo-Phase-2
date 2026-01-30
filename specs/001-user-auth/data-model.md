# Data Model: User Authentication & JWT Authorization

## Entities

### User
- **Fields**:
  - id: string (UUID) - Unique identifier for the user
  - email: string - Primary identifier, unique, valid email format
  - createdAt: datetime - Account creation timestamp
  - updatedAt: datetime - Last modification timestamp
  - isActive: boolean - Account status indicator

- **Validation rules**:
  - Email must be unique across all users
  - Email must conform to valid email format
  - User ID must be a UUID format
  - CreatedAt and UpdatedAt must be valid ISO 8601 timestamps

- **State transitions**:
  - Unregistered → Registered (on successful signup)
  - Registered → Active (after email verification if implemented)
  - Active → Suspended (if account violates terms)

### JWT Token
- **Fields**:
  - token: string - The JWT token string
  - userId: string - Associated user ID
  - exp: integer - Unix timestamp for token expiration
  - iat: integer - Unix timestamp for token issuance
  - type: string - Token type (e.g., "access", "refresh")

- **Validation rules**:
  - Token must be properly formatted JWT
  - Expiration must be in the future
  - User ID must correspond to an existing user
  - Token must be signed with the correct shared secret

- **State transitions**:
  - Issued → Valid (immediately after creation)
  - Valid → Expired (when expiration time is reached)
  - Valid → Revoked (if user logs out or token is invalidated)

## Relationships
- User (1) → JWT Token (many): A user can have multiple active JWT tokens simultaneously (e.g., from different devices/sessions)

## Constraints
- User email uniqueness is enforced at the database level
- JWT tokens are stateless - no server-side storage required
- Token expiration times are enforced by the JWT verification process
- User data isolation is maintained through proper token validation