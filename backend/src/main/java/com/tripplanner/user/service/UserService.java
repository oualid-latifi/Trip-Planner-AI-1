package com.tripplanner.user.service;

import com.tripplanner.common.exception.ForbiddenException;
import com.tripplanner.common.exception.ResourceNotFoundException;
import com.tripplanner.user.dto.ChangePasswordRequest;
import com.tripplanner.user.dto.UpdateProfileRequest;
import com.tripplanner.user.dto.UserDto;
import com.tripplanner.user.entity.User;
import com.tripplanner.user.repository.UserRepository;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional(readOnly = true)
public class UserService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    private final com.tripplanner.security.JwtService jwtService;

    public UserService(UserRepository userRepository, PasswordEncoder passwordEncoder,
                       com.tripplanner.security.JwtService jwtService) {
        this.jwtService = jwtService;
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
    }

    public UserDto getProfile(Long userId) {
        return UserDto.from(findById(userId));
    }

    @Transactional
    public UserDto updateProfile(Long userId, UpdateProfileRequest request) {
        User user = findById(userId);
        user.setFirstName(request.firstName());
        user.setLastName(request.lastName());
        return UserDto.from(userRepository.save(user));
    }

    @Transactional
    public com.tripplanner.auth.dto.AuthResponse changePassword(Long userId, ChangePasswordRequest request) {
        User user = findById(userId);
        if (!passwordEncoder.matches(request.currentPassword(), user.getPassword())) {
            throw new ForbiddenException("Mot de passe actuel incorrect");
        }
        user.setPassword(passwordEncoder.encode(request.newPassword()));
        user.revokeTokens();                       // les autres sessions sont déconnectées
        userRepository.save(user);
        return new com.tripplanner.auth.dto.AuthResponse(
                jwtService.generateToken(user.getId(), user.getEmail(), user.getTokenVersion()), UserDto.from(user));
    }

    private User findById(Long id) {
        return userRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Utilisateur introuvable"));
    }
}
