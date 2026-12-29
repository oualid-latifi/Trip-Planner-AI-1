package com.tripplanner.auth.controller;

import com.tripplanner.auth.dto.AuthResponse;
import com.tripplanner.auth.dto.LoginRequest;
import com.tripplanner.auth.dto.RegisterRequest;
import com.tripplanner.auth.service.AuthService;
import com.tripplanner.common.response.ApiResponse;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService authService;

    private final com.tripplanner.security.LoginAttemptLimiter limiter;

    public AuthController(AuthService authService, com.tripplanner.security.LoginAttemptLimiter limiter) {
        this.limiter = limiter;
        this.authService = authService;
    }

    /** POST /api/auth/register */
    @PostMapping("/register")
    public ResponseEntity<ApiResponse<AuthResponse>> register(@Valid @RequestBody RegisterRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED)
                .body(ApiResponse.ok(authService.register(request)));
    }

    /** POST /api/auth/login */
    @PostMapping("/login")
    public ResponseEntity<ApiResponse<AuthResponse>> login(@Valid @RequestBody LoginRequest request,
                                                           jakarta.servlet.http.HttpServletRequest http) {
        String ip = http.getRemoteAddr();
        limiter.check(request.email(), ip);
        try {
            AuthResponse response = authService.login(request);
            limiter.succeeded(request.email(), ip);
            return ResponseEntity.ok(ApiResponse.ok(response));
        } catch (org.springframework.security.authentication.BadCredentialsException e) {
            limiter.failed(request.email(), ip);
            throw e;
        }
    }
}
