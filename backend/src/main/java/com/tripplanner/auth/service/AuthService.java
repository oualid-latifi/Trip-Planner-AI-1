package com.tripplanner.auth.service;

import java.util.Optional;
import com.tripplanner.auth.dto.AuthResponse;
import com.tripplanner.auth.dto.LoginRequest;
import com.tripplanner.auth.dto.RegisterRequest;
import com.tripplanner.common.exception.ConflictException;
import com.tripplanner.security.JwtService;
import com.tripplanner.user.dto.UserDto;
import com.tripplanner.user.entity.User;
import com.tripplanner.user.repository.UserRepository;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional(readOnly = true)
public class AuthService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;

    public AuthService(UserRepository userRepository,
                       PasswordEncoder passwordEncoder,
                       JwtService jwtService) {
        this.userRepository  = userRepository;
        this.passwordEncoder = passwordEncoder;
        this.jwtService      = jwtService;
    }

    @Transactional
    public AuthResponse register(RegisterRequest request) {
        if (userRepository.existsByEmailIgnoreCase(request.email())) {
            throw new ConflictException("Un compte avec cet email existe déjà");
        }
        User user = new User(
                request.firstName(),
                request.lastName(),
                request.email(),
                passwordEncoder.encode(request.password())
        );
        user = userRepository.save(user);
        String token = jwtService.generateToken(user.getId(), user.getEmail(), user.getTokenVersion());
        return new AuthResponse(token, UserDto.from(user));
    }

    public AuthResponse login(LoginRequest request) {
        // adresse exacte d'abord ; sinon sans tenir compte de la casse, à condition qu'un seul compte corresponde
        User user = userRepository.findByEmail(request.email())
                .or(() -> Optional.of(userRepository.findAllByEmailIgnoreCase(request.email()))
                        .filter(found -> found.size() == 1).map(found -> found.get(0)))
                .orElseThrow(() -> new BadCredentialsException("Email ou mot de passe incorrect"));
        if (!passwordEncoder.matches(request.password(), user.getPassword())) {
            throw new BadCredentialsException("Email ou mot de passe incorrect");
        }
        String token = jwtService.generateToken(user.getId(), user.getEmail(), user.getTokenVersion());
        return new AuthResponse(token, UserDto.from(user));
    }
}
