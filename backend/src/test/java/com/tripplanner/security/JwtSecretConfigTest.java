package com.tripplanner.security;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.ConfigDataApplicationContextInitializer;
import org.springframework.boot.test.context.runner.ApplicationContextRunner;

import static org.junit.jupiter.api.Assertions.*;

/** Le secret JWT par défaut n'existe qu'en développement : en production il doit venir de JWT_SECRET. */
class JwtSecretConfigTest {

    private final ApplicationContextRunner runner = new ApplicationContextRunner()
            .withInitializer(new ConfigDataApplicationContextInitializer());

    @Test
    void enDeveloppementAucunSecretPublicMaisUnSecretAleatoire() {
        runner.withPropertyValues("spring.profiles.active=dev").run(ctx -> {
            assertEquals("", ctx.getEnvironment().getProperty("app.jwt.secret", ""));
            assertEquals("true", ctx.getEnvironment().getProperty("app.jwt.generate-if-missing"));
            JwtService jwt = new JwtService("", 60_000, true);
            assertEquals("a@b.ma", jwt.extractEmail(jwt.generateToken(1L, "a@b.ma")));
            assertThrows(IllegalStateException.class, () -> new JwtService("", 60_000, false));
        });
    }

    @Test
    void enProductionSansVariableLeSecretNEstPasResolu() {
        runner.withPropertyValues("spring.profiles.active=prod").run(ctx ->
                assertThrows(IllegalArgumentException.class, () -> ctx.getEnvironment().getProperty("app.jwt.secret")));
    }

    @Test
    void enProductionLeSecretVientDeLEnvironnement() {
        runner.withPropertyValues("spring.profiles.active=prod", "JWT_SECRET=prod-secret-prod-secret-prod-secret-32")
                .run(ctx -> assertEquals("prod-secret-prod-secret-prod-secret-32", ctx.getEnvironment().getProperty("app.jwt.secret")));
    }
}
