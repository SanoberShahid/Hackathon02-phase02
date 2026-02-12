# Backend Database Models Specification

## Purpose
This document specifies the database schema and models for the Todo Full-Stack Web Application backend. It defines the structure, relationships, constraints, and indexes for all database entities using SQLModel as the ORM.

## Technology Stack
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Database**: PostgreSQL (Neon Serverless)
- **Migration Tool**: Alembic (for schema evolution)

## Database Configuration
- Connection pooling with Neon Serverless PostgreSQL
- SSL encryption enabled for all connections
- Environment variable for database URL: `NEON_DB_URL`
- Connection timeout and retry configurations

## Data Models

### User Model

#### Schema Definition
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE,
    hashed_password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

#### Field Specifications
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique identifier for the user |
| username | VARCHAR(255) | UNIQUE, NOT NULL | User's unique username |
| email | VARCHAR(255) | UNIQUE, OPTIONAL | User's email address |
| hashed_password | VARCHAR(255) | NOT NULL | BCrypt or similar hashed password |
| created_at | TIMESTAMP WITH TIME ZONE | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP WITH TIME ZONE | DEFAULT CURRENT_TIMESTAMP | Record last update timestamp |

#### SQLModel Class Definition
```python
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    username: str = Field(sa_column=Column("username", String, unique=True, nullable=False))
    email: Optional[str] = Field(sa_column=Column("email", String, unique=True, nullable=True))
    hashed_password: str = Field(sa_column=Column("hashed_password", String, nullable=False))
    created_at: datetime = Field(
        sa_column=Column("created_at", DateTime(timezone=True), default=datetime.utcnow)
    )
    updated_at: datetime = Field(
        sa_column=Column("updated_at", DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    )

    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="owner")
```

#### Indexes
- `idx_users_username`: Index on username field for efficient lookups
- `idx_users_email`: Index on email field for efficient lookups
- `idx_users_created_at`: Index on created_at for sorting and filtering

#### Constraints
- `users_username_key`: UNIQUE constraint on username
- `users_email_key`: UNIQUE constraint on email (nullable)
- `users_pkey`: PRIMARY KEY constraint on id

### Task Model

#### Schema Definition
```sql
CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE NOT NULL,
    owner_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

#### Field Specifications
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique identifier for the task |
| title | VARCHAR(255) | NOT NULL | Task title (max 255 characters) |
| description | TEXT | OPTIONAL | Task description (unlimited length) |
| completed | BOOLEAN | DEFAULT FALSE, NOT NULL | Completion status |
| owner_id | UUID | NOT NULL, FOREIGN KEY | References user who owns the task |
| created_at | TIMESTAMP WITH TIME ZONE | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP WITH TIME ZONE | DEFAULT CURRENT_TIMESTAMP | Record last update timestamp |

#### SQLModel Class Definition
```python
class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    title: str = Field(sa_column=Column("title", String, nullable=False))
    description: Optional[str] = Field(sa_column=Column("description", Text, nullable=True))
    completed: bool = Field(sa_column=Column("completed", Boolean, default=False, nullable=False))
    owner_id: UUID = Field(
        sa_column=Column("owner_id", UUID, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    )
    created_at: datetime = Field(
        sa_column=Column("created_at", DateTime(timezone=True), default=datetime.utcnow)
    )
    updated_at: datetime = Field(
        sa_column=Column("updated_at", DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    )

    # Relationship to owner
    owner: User = Relationship(back_populates="tasks")
```

#### Indexes
- `idx_tasks_owner_id`: Index on owner_id for efficient ownership queries
- `idx_tasks_completed`: Index on completed field for filtering
- `idx_tasks_created_at`: Index on created_at for sorting and filtering
- `idx_tasks_owner_completed`: Composite index on owner_id and completed for common queries

#### Constraints
- `tasks_pkey`: PRIMARY KEY constraint on id
- `tasks_owner_id_fkey`: FOREIGN KEY constraint referencing users.id with CASCADE delete
- `tasks_title_check`: CHECK constraint ensuring title is not empty

## Relationships

### User to Tasks (One-to-Many)
- One user can own multiple tasks
- Implemented as: User.tasks (relationship field)
- Cascade delete: When a user is deleted, all their tasks are automatically deleted
- Back reference: Task.owner points back to the owning user

### Tasks to User (Many-to-One)
- Each task belongs to exactly one user
- Implemented as: Task.owner (relationship field)
- Foreign key: owner_id references users.id
- On delete cascade: When user is deleted, tasks are automatically removed

## Database Constraints

### Referential Integrity
- Foreign key constraints ensure data consistency
- CASCADE delete on user removal removes associated tasks
- No orphaned records allowed in tasks table

### Data Validation
- NOT NULL constraints on required fields
- UNIQUE constraints on username and email
- CHECK constraints where appropriate (e.g., non-empty titles)
- Length constraints on VARCHAR fields

## Indexing Strategy

### Primary Indexes
- Primary keys automatically indexed
- UUID-based primary keys for distributed systems
- Efficient random access patterns

### Secondary Indexes
- Username and email indexes for authentication
- Owner_id index for ownership queries
- Completed status index for filtering
- Timestamp indexes for chronological operations

### Composite Indexes
- owner_id + completed for common filtering scenarios
- created_at + owner_id for chronological user queries
- Potential future indexes based on query patterns

## Migration Strategy

### Initial Schema
- Alembic migration for initial schema creation
- Version-controlled schema changes
- Downgrade capability for rollbacks

### Evolution Process
- New migrations for schema changes
- Data migration scripts when needed
- Testing of migrations in staging environment
- Backup before applying migrations to production

## Security Considerations

### Data Encryption
- Connection encryption with SSL/TLS
- Potential field-level encryption for sensitive data
- Password hashing with strong algorithms (BCrypt, Argon2)

### Access Control
- Database user with minimal required privileges
- No direct database access from frontend
- Application-level access controls enforced

### Audit Trail
- Created/updated timestamps for all records
- Potential for additional audit tables if needed
- Change tracking for sensitive operations

## Performance Considerations

### Query Optimization
- Proper indexing for common query patterns
- Efficient JOIN operations between related tables
- Pagination for large result sets

### Connection Management
- Connection pooling to optimize database connections
- Timeout configurations to prevent hanging connections
- Proper session management in application code

### Scalability
- UUID primary keys support distributed systems
- Indexes designed for expected query patterns
- Schema designed to accommodate growth

## Backup and Recovery

### Automated Backups
- Daily automated backups via Neon
- Point-in-time recovery capability
- Retention policies for backup data

### Disaster Recovery
- Procedures for restoring from backups
- Testing of backup restoration processes
- Geographic redundancy options

## Future Enhancements

### Additional Tables
- Activity logs for user actions
- Tags or categories for tasks
- Shared tasks with collaboration features
- Attachments or file uploads

### Advanced Features
- Full-text search capabilities
- Soft delete functionality
- Versioning of task changes
- Analytics and statistics tables