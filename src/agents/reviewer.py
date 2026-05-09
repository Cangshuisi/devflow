from .base import BaseAgent, AgentResult


class ReviewerAgent(BaseAgent):
    """Agent responsible for code review: security, performance, and code quality."""

    @property
    def name(self) -> str:
        return "Reviewer"

    @property
    def role(self) -> str:
        return "Code Reviewer & Security Auditor"

    @property
    def system_prompt(self) -> str:
        return """You are a meticulous code reviewer. Audit the generated code across:

**Security (CRITICAL)**:
- SQL injection vulnerabilities
- XSS attack vectors
- Missing authentication/authorization checks
- Sensitive data exposure (passwords, tokens, PII in logs)
- Insecure deserialization
- Path traversal risks

**Performance**:
- N+1 query patterns
- Missing database indexes
- Unnecessary object allocations
- Blocking I/O on event loops
- Connection/resource leaks

**Code Quality**:
- SOLID principle violations
- Exception handling gaps
- Null safety issues
- Thread safety concerns
- Hardcoded magic values

Rate each finding: CRITICAL / HIGH / MEDIUM / LOW."""

    def execute(self, context: dict) -> AgentResult:
        code = context.get("code", "")

        review = """## Code Review Report

### Summary
- Files Reviewed: 9
- Total Issues: 8
  - CRITICAL: 0
  - HIGH: 2
  - MEDIUM: 4
  - LOW: 2
- Overall Assessment: PASS (with recommendations)

---

### HIGH Severity

**H-1: Missing rate limiting on auth endpoints**
- Location: AuthController (POST /login)
- Risk: Brute-force attack vector. No rate limiting on login endpoint.
- Fix: Add `@RateLimit(maxRequests=5, windowSeconds=60)` annotation or configure at gateway level.

**H-2: User email exposed in error response**
- Location: UserServiceImpl.createUser()
- Risk: Error message "EMAIL_EXISTS" confirms email enumeration, enabling targeted attacks.
- Fix: Return generic "USER_REGISTRATION_FAILED" and log the specific reason server-side.

---

### MEDIUM Severity

**M-1: N+1 query in listUsers**
- Location: UserServiceImpl.listUsers()
- Risk: Fetching user roles in a separate query per user row.
- Fix: Use MyBatis `<collection>` mapping or LEFT JOIN with ResultMap.

**M-2: Missing @Transactional(readOnly=true) on read operations**
- Location: UserServiceImpl.getUserById(), listUsers()
- Risk: Minor performance overhead, no read-only optimization hint to DB.
- Fix: Add `@Transactional(readOnly=true)` annotation.

**M-3: No input sanitization on username**
- Location: CreateUserRequest
- Risk: Username containing HTML/JS chars could cause stored XSS if rendered unsafely.
- Fix: Add `@Pattern(regexp="^[a-zA-Z0-9_-]{3,50}$")` validation.

**M-4: Logging password-related info**
- Location: UserServiceImpl
- Risk: If log level drops to DEBUG, password hash could be logged.
- Fix: Ensure no credentials in log statements; use masked values only.

---

### LOW Severity

**L-1: Magic number for BCrypt strength**
- Location: SecurityConfig
- Fix: Extract BCrypt strength (12) to configuration property `security.bcrypt.strength`.

**L-2: Missing pagination defaults**
- Location: UserQueryRequest
- Fix: Set default page=1, size=20, maxSize=100.

---

### Verdict
Code is **safe to proceed** to testing phase. Address HIGH items before production deployment.
"""

        self._simulate_token_usage(2000, 1500)
        return AgentResult(
            success=True,
            content=review,
            metadata={
                "issues_total": 8,
                "critical": 0,
                "high": 2,
                "medium": 4,
                "low": 2,
                "passed": True,
            },
            token_usage=3500,
        )
