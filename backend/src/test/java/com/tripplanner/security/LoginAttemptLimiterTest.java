package com.tripplanner.security;

import com.tripplanner.common.exception.TooManyRequestsException;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class LoginAttemptLimiterTest {

    @Test
    void cinqEchecsBloquentLeCompteDepuisCetteAdresseSeulement() {
        LoginAttemptLimiter limiter = new LoginAttemptLimiter();
        for (int i = 0; i < 5; i++) limiter.failed("Sara@x.ma", "1.1.1.1");
        assertThrows(TooManyRequestsException.class, () -> limiter.check("sara@x.ma", "1.1.1.1"));
        assertDoesNotThrow(() -> limiter.check("sara@x.ma", "2.2.2.2"));
        assertDoesNotThrow(() -> limiter.check("autre@x.ma", "1.1.1.1"));
    }
}
