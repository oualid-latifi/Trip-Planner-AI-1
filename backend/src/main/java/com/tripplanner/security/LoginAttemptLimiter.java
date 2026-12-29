package com.tripplanner.security;

import com.tripplanner.common.exception.TooManyRequestsException;
import org.springframework.stereotype.Component;

import java.time.Clock;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.concurrent.ConcurrentHashMap;

/** Freine la recherche de mot de passe : 5 échecs par minute pour un couple adresse/IP, 30 pour une IP. */
@Component
public class LoginAttemptLimiter {

    static final int MAX_PER_ACCOUNT = 5;
    static final int MAX_PER_IP = 30;
    private static final long WINDOW_MS = 60_000;

    private final ConcurrentHashMap<String, Deque<Long>> failures = new ConcurrentHashMap<>();
    private final Clock clock;

    public LoginAttemptLimiter() {
        this(Clock.systemUTC());
    }

    LoginAttemptLimiter(Clock clock) {
        this.clock = clock;
    }

    public void check(String email, String ip) {
        if (count(account(email, ip)) >= MAX_PER_ACCOUNT || count(ip) >= MAX_PER_IP) {
            throw new TooManyRequestsException("Trop de tentatives, réessayez dans une minute");
        }
    }

    public void failed(String email, String ip) {
        add(account(email, ip));
        add(ip);
    }

    public void succeeded(String email, String ip) {
        failures.remove(account(email, ip));
    }

    private static String account(String email, String ip) {
        return email.toLowerCase() + "|" + ip;
    }

    private void add(String key) {
        if (failures.size() > 10_000) failures.keySet().removeIf(k -> count(k) == 0);   // mémoire bornée
        Deque<Long> window = failures.computeIfAbsent(key, k -> new ArrayDeque<>());
        synchronized (window) {
            window.addLast(clock.millis());
        }
    }

    private int count(String key) {
        Deque<Long> window = failures.get(key);
        if (window == null) return 0;
        synchronized (window) {
            while (!window.isEmpty() && clock.millis() - window.peekFirst() >= WINDOW_MS) window.pollFirst();
            return window.size();
        }
    }
}
