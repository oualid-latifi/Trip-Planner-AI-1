package com.tripplanner.security;

import io.jsonwebtoken.*;
import io.jsonwebtoken.security.Keys;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import javax.crypto.SecretKey;
import java.nio.charset.StandardCharsets;
import java.util.Date;

@Service
public class JwtService {

    private final SecretKey key;
    private final long expirationMs;

    JwtService(String secret, long expirationMs) {
        this(secret, expirationMs, false);
    }

    @org.springframework.beans.factory.annotation.Autowired
    public JwtService(
            @Value("${app.jwt.secret}") String secret,
            @Value("${app.jwt.expiration-ms}") long expirationMs,
            @Value("${app.jwt.generate-if-missing:false}") boolean generateIfMissing) {
        if ((secret == null || secret.isBlank()) && generateIfMissing) {
            // développement sans JWT_SECRET : secret aléatoire, propre à cette exécution (jamais dans le dépôt)
            byte[] random = new byte[48];
            new java.security.SecureRandom().nextBytes(random);
            secret = java.util.Base64.getEncoder().encodeToString(random);
            org.slf4j.LoggerFactory.getLogger(JwtService.class)
                    .warn("JWT_SECRET absent : secret temporaire généré, les sessions expirent au redémarrage");
        }
        if (secret == null || secret.getBytes(StandardCharsets.UTF_8).length < 32)
            throw new IllegalStateException("JWT_SECRET manquant ou trop court (32 caractères minimum)");
        this.key = Keys.hmacShaKeyFor(secret.getBytes(StandardCharsets.UTF_8));
        this.expirationMs = expirationMs;
    }

    /** Generate a token that embeds the user id as the subject. */
    public String generateToken(Long userId, String email) {
        return generateToken(userId, email, 0);
    }

    public String generateToken(Long userId, String email, int version) {
        return Jwts.builder()
                .claim("tv", version)
                .subject(email)
                .claim("userId", userId)
                .issuedAt(new Date())
                .expiration(new Date(System.currentTimeMillis() + expirationMs))
                .signWith(key)
                .compact();
    }

    public String extractEmail(String token) {
        return parseClaims(token).getSubject();
    }

    /** Version du jeton (0 pour les jetons émis avant son introduction). */
    public int extractVersion(String token) {
        return parseClaims(token).get("tv") instanceof Number n ? n.intValue() : 0;
    }

    public Long extractUserIdFromToken(String token) {
        Object claim = parseClaims(token).get("userId");
        if (claim instanceof Integer i) return i.longValue();
        if (claim instanceof Long l) return l;
        throw new JwtException("userId claim absent");
    }

    public boolean isTokenValid(String token, String email) {
        try {
            return extractEmail(token).equals(email) && !isExpired(token);
        } catch (JwtException e) {
            return false;
        }
    }

    private boolean isExpired(String token) {
        return parseClaims(token).getExpiration().before(new Date());
    }

    private Claims parseClaims(String token) {
        return Jwts.parser()
                .verifyWith(key)
                .build()
                .parseSignedClaims(token)
                .getPayload();
    }
}
