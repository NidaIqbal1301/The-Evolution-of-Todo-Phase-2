---
name: database-skill
description: Design relational database schemas, create tables, and manage safe, versioned migrations.
---

# Database Skill – Schema Design & Migrations

## Instructions

1. **Schema Design**
   - Identify entities and relationships clearly
   - Normalize tables appropriately
   - Define primary keys, foreign keys, and constraints
   - Choose correct data types for accuracy and performance

2. **Table Creation**
   - Create tables with explicit constraints
   - Enforce referential integrity
   - Use indexes where necessary for query efficiency
   - Avoid redundant or unused columns

3. **Migrations**
   - Create versioned, reversible migrations
   - Apply migrations incrementally and safely
   - Avoid destructive schema changes without data strategy
   - Validate migrations in staging before production

## Best Practices

- Follow relational database design principles
- Use consistent naming conventions
- Prefer migrations over manual schema changes
- Protect production data from accidental loss
- Document schema changes clearly
- Keep schema compatible with application logic

## Example Structure

```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
