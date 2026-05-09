from .base import BaseAgent, AgentResult


class PlannerAgent(BaseAgent):
    """Agent responsible for requirements analysis and technical design."""

    @property
    def name(self) -> str:
        return "Planner"

    @property
    def role(self) -> str:
        return "Technical Architect & Requirements Analyst"

    @property
    def system_prompt(self) -> str:
        return """You are a senior technical architect. Your job is to:
1. Analyze the user's natural language requirements
2. Break down the task into atomic development units
3. Design the technical solution including:
   - API endpoint definitions (method, path, request/response)
   - Database schema (tables, columns, indexes, relationships)
   - Business logic flow (sequence diagram-level detail)
   - Error handling strategy
   - Security considerations (auth, input validation, rate limiting)
4. Identify cross-module dependencies and potential risks
5. Output a structured design document

Think step-by-step. Consider edge cases and failure modes."""

    def execute(self, context: dict) -> AgentResult:
        task = context.get("task", "")
        tech_stack = context.get("tech_stack", "Spring Boot 3 + MyBatis-Plus + MySQL")

        design_doc = f"""## Technical Design Document

### 1. Requirements Summary
{task}

### 2. Tech Stack
{tech_stack}

### 3. API Endpoints
| Method | Path | Description | Auth Required |
|--------|------|-------------|---------------|
| GET    | /api/v1/users | List users (paginated) | Yes (ADMIN) |
| GET    | /api/v1/users/{{id}} | Get user detail | Yes |
| POST   | /api/v1/users | Create user | Yes (ADMIN) |
| PUT    | /api/v1/users/{{id}} | Update user | Yes (ADMIN) |
| DELETE | /api/v1/users/{{id}} | Delete user (soft) | Yes (ADMIN) |
| POST   | /api/v1/auth/login | User login | No |
| POST   | /api/v1/auth/logout | User logout | Yes |

### 4. Database Schema
```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('ADMIN', 'USER', 'VIEWER') DEFAULT 'USER',
    status TINYINT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME NULL,
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role_status (role, status)
);
```

### 5. Business Logic Flow
```
Request → AuthFilter → RateLimiter → Controller
  → ParamValidator → Service → Repository → DB
  → Response DTO → JSON Response
```

### 6. Error Handling
- 400: Validation errors (Bean Validation)
- 401: Authentication failed
- 403: Insufficient permissions
- 404: Resource not found
- 429: Rate limit exceeded
- 500: Internal server error (with trace ID)

### 7. Risk Assessment
- Password hashing: BCrypt with salt rounds >= 12
- SQL injection: Prevented by MyBatis parameterized queries
- CSRF: Stateless JWT, no CSRF concern
- Rate limiting: Token bucket per user, 100 req/min
"""

        self._simulate_token_usage(1500, 800)
        return AgentResult(
            success=True,
            content=design_doc,
            metadata={"modules": 4, "apis": 7, "tables": 1},
            token_usage=2300,
        )
