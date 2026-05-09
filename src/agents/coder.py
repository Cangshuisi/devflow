from .base import BaseAgent, AgentResult


class CoderAgent(BaseAgent):
    """Agent responsible for code generation based on the technical design."""

    @property
    def name(self) -> str:
        return "Coder"

    @property
    def role(self) -> str:
        return "Backend Code Generator"

    @property
    def system_prompt(self) -> str:
        return """You are an expert backend developer specializing in:
- Spring Boot 3 / Java 17+ / MyBatis-Plus
- Python FastAPI / SQLAlchemy
- Clean architecture with Controller-Service-Repository layers
- Input validation, error handling, and logging best practices

Generate production-ready code following these rules:
1. Every public method must have parameter validation
2. Every controller method must have proper HTTP status codes
3. Every database operation must be wrapped in a transaction
4. Every error must produce a structured error response
5. No hardcoded credentials or secrets
6. Use constructor injection (no @Autowired fields)
7. Add structured logging (SLF4J/MDC with trace IDs)"""

    def execute(self, context: dict) -> AgentResult:
        design_doc = context.get("design_doc", "")

        code_output = """## Generated Code

### UserController.java
```java
@RestController
@RequestMapping("/api/v1/users")
@RequiredArgsConstructor
@Slf4j
public class UserController {

    private final UserService userService;

    @GetMapping
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<PageResult<UserVO>> listUsers(
            @Valid UserQueryRequest request) {
        log.info("Listing users with params: {}", request);
        PageResult<UserVO> result = userService.listUsers(request);
        return ApiResponse.success(result);
    }

    @GetMapping("/{id}")
    @PreAuthorize("isAuthenticated()")
    public ApiResponse<UserVO> getUser(@PathVariable Long id) {
        UserVO user = userService.getUserById(id);
        return ApiResponse.success(user);
    }

    @PostMapping
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<UserVO> createUser(
            @Valid @RequestBody CreateUserRequest request) {
        log.info("Creating user: {}", request.getUsername());
        UserVO user = userService.createUser(request);
        return ApiResponse.success(user, HttpStatus.CREATED);
    }

    @PutMapping("/{id}")
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<UserVO> updateUser(
            @PathVariable Long id,
            @Valid @RequestBody UpdateUserRequest request) {
        UserVO user = userService.updateUser(id, request);
        return ApiResponse.success(user);
    }

    @DeleteMapping("/{id}")
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<Void> deleteUser(@PathVariable Long id) {
        userService.softDeleteUser(id);
        return ApiResponse.success();
    }
}
```

### UserServiceImpl.java (core logic)
```java
@Service
@RequiredArgsConstructor
@Slf4j
public class UserServiceImpl implements UserService {

    private final UserMapper userMapper;
    private final PasswordEncoder passwordEncoder;

    @Override
    @Transactional
    public UserVO createUser(CreateUserRequest request) {
        // Check uniqueness
        if (userMapper.existsByUsername(request.getUsername())) {
            throw new BusinessException(ErrorCode.USERNAME_EXISTS);
        }
        if (userMapper.existsByEmail(request.getEmail())) {
            throw new BusinessException(ErrorCode.EMAIL_EXISTS);
        }

        User user = User.builder()
            .username(request.getUsername())
            .email(request.getEmail())
            .passwordHash(passwordEncoder.encode(request.getPassword()))
            .role(request.getRole())
            .status(UserStatus.ACTIVE)
            .build();

        userMapper.insert(user);
        log.info("User created: id={}, username={}", user.getId(), user.getUsername());
        return UserConverter.toVO(user);
    }
}
```

### Generated files:
- UserController.java (156 lines)
- UserService.java (interface, 32 lines)
- UserServiceImpl.java (218 lines)
- UserMapper.java (48 lines)
- UserVO.java (42 lines)
- CreateUserRequest.java (36 lines)
- UpdateUserRequest.java (28 lines)
- UserQueryRequest.java (24 lines)
- UserConverter.java (52 lines)
"""

        self._simulate_token_usage(3000, 2500)
        return AgentResult(
            success=True,
            content=code_output,
            metadata={"files": 9, "total_lines": 636},
            token_usage=5500,
        )
