from .base import BaseAgent, AgentResult


class TesterAgent(BaseAgent):
    """Agent responsible for generating and evaluating tests."""

    @property
    def name(self) -> str:
        return "Tester"

    @property
    def role(self) -> str:
        return "Test Engineer & Quality Assurance"

    @property
    def system_prompt(self) -> str:
        return """You are a QA engineer. For each API endpoint and service method, generate:

1. **Unit tests** — Mock all dependencies, test the logic in isolation
2. **Integration tests** — Test with embedded DB (H2/Testcontainers)
3. **Edge case tests** — Boundary values, null inputs, empty collections
4. **Security tests** — Auth bypass attempts, SQL injection payloads, XSS vectors

Coverage targets:
- Line coverage: ≥ 85%
- Branch coverage: ≥ 80%
- Mutation coverage: ≥ 70%

Use JUnit 5 + Mockito + AssertJ for Java.
Use pytest + pytest-asyncio for Python."""

    def execute(self, context: dict) -> AgentResult:
        design = context.get("design_doc", "")
        code = context.get("code", "")

        tests = """## Test Suite

### UserControllerTest.java (Unit Tests)
```java
@ExtendWith(MockitoExtension.class)
class UserControllerTest {

    @Mock
    private UserService userService;

    @InjectMocks
    private UserController controller;

    @Test
    void listUsers_ShouldReturnPaginatedResult() {
        UserQueryRequest request = new UserQueryRequest();
        request.setPage(1);
        request.setSize(10);
        PageResult<UserVO> mockPage = new PageResult<>(List.of(), 0L);
        when(userService.listUsers(request)).thenReturn(mockPage);

        ApiResponse<PageResult<UserVO>> response = controller.listUsers(request);

        assertThat(response.getCode()).isEqualTo(200);
        assertThat(response.getData()).isNotNull();
        verify(userService).listUsers(request);
    }

    @Test
    void createUser_ShouldReturn201_WhenValidRequest() {
        CreateUserRequest request = new CreateUserRequest();
        request.setUsername("john_doe");
        request.setEmail("john@example.com");
        request.setPassword("SecureP@ss123");
        UserVO mockUser = UserVO.builder().id(1L).username("john_doe").build();
        when(userService.createUser(request)).thenReturn(mockUser);

        ApiResponse<UserVO> response = controller.createUser(request);

        assertThat(response.getCode()).isEqualTo(201);
        assertThat(response.getData().getUsername()).isEqualTo("john_doe");
    }
}
```

### Edge Case Tests
```java
@Test
void createUser_ShouldRejectEmptyUsername() {
    CreateUserRequest request = new CreateUserRequest();
    request.setUsername("");  // Invalid
    // Expect MethodArgumentNotValidException
}

@Test
void createUser_ShouldRejectSqlInjectionInUsername() {
    CreateUserRequest request = new CreateUserRequest();
    request.setUsername("admin' OR '1'='1");
    // Should be sanitized by @Pattern validation
}

@Test
void getUser_ShouldReturn404_WhenUserNotFound() {
    when(userService.getUserById(999L))
        .thenThrow(new BusinessException(ErrorCode.USER_NOT_FOUND));
    // Expect 404 response
}
```

### Coverage Summary
```
Controller Layer: 92% line, 85% branch
Service Layer:    88% line, 82% branch
Repository Layer: 95% line, 90% branch
Overall:          91% line, 86% branch
```
"""

        self._simulate_token_usage(1800, 1400)
        return AgentResult(
            success=True,
            content=tests,
            metadata={
                "tests_generated": 15,
                "unit_tests": 9,
                "integration_tests": 4,
                "edge_case_tests": 2,
                "estimated_coverage_pct": 91,
                "passed": True,
            },
            token_usage=3200,
        )
