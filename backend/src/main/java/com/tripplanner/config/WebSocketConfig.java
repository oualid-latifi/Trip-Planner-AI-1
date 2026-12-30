package com.tripplanner.config;

import com.tripplanner.websocket.TripWebSocketHandler;
import com.tripplanner.websocket.WebSocketAuthInterceptor;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.socket.config.annotation.EnableWebSocket;
import org.springframework.web.socket.config.annotation.WebSocketConfigurer;
import org.springframework.web.socket.config.annotation.WebSocketHandlerRegistry;

@Configuration
@EnableWebSocket
public class WebSocketConfig implements WebSocketConfigurer {

    private final TripWebSocketHandler handler;
    private final WebSocketAuthInterceptor interceptor;

    private final String[] origins;

    public WebSocketConfig(TripWebSocketHandler handler, WebSocketAuthInterceptor interceptor,
                           @org.springframework.beans.factory.annotation.Value("${app.cors.allowed-origins:http://localhost:*,http://127.0.0.1:*,http://192.168.*.*:*,http://10.*.*.*:*,http://172.*.*.*:*}") String[] origins) {
        this.origins = origins;
        this.handler = handler;
        this.interceptor = interceptor;
    }

    @Override
    public void registerWebSocketHandlers(WebSocketHandlerRegistry registry) {
        registry.addHandler(handler, "/ws/trips")
                .addInterceptors(interceptor)
                .setAllowedOriginPatterns(origins);
    }
}
