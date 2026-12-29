package com.tripplanner.ai.repository;

import com.tripplanner.ai.entity.AiMessage;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface AiMessageRepository extends JpaRepository<AiMessage, Long> {
    List<AiMessage> findByConversationIdOrderByIdAsc(Long conversationId);
    List<AiMessage> findTop12ByConversationIdOrderByIdDesc(Long conversationId);

    /** Verrouille le message : deux confirmations simultanées sont traitées l'une après l'autre. */
    @org.springframework.data.jpa.repository.Lock(jakarta.persistence.LockModeType.PESSIMISTIC_WRITE)
    @org.springframework.data.jpa.repository.Query("select m from AiMessage m where m.id = :id")
    java.util.Optional<AiMessage> findForUpdate(@org.springframework.data.repository.query.Param("id") Long id);
}
