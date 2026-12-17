package ru.ithub.app;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;

import java.util.List;
import java.util.Map;
import java.util.concurrent.TimeUnit;

@RestController
@RequestMapping("/api/parking-sessions")
public class ParkingSessionController {

    private static final Logger log = LoggerFactory.getLogger(ParkingSessionController.class);
    private static final String CACHE_KEY = "parking_sessions:all";

    private final ParkingSessionRepository repository;
    private final RedisTemplate<String, Object> redisTemplate;
    private final RestTemplate restTemplate = new RestTemplate();

    @Value("${services.motorists.url}")
    private String motoristsUrl;

    @Value("${services.notify.url}")
    private String notifyUrl;

    public ParkingSessionController(ParkingSessionRepository repository,
                                    RedisTemplate<String, Object> redisTemplate) {
        this.repository = repository;
        this.redisTemplate = redisTemplate;
    }

    @GetMapping
    public List<ParkingSession> list() {
        Object cached = redisTemplate.opsForValue().get(CACHE_KEY);
        if (cached != null) {
            log.info("CACHE HIT");
            return (List<ParkingSession>) cached;
        }
        log.info("CACHE MISS");
        List<ParkingSession> sessions = repository.findAll();
        redisTemplate.opsForValue().set(CACHE_KEY, sessions, 60, TimeUnit.SECONDS);
        return sessions;
    }

    @GetMapping("/{id}")
    public ResponseEntity<ParkingSession> get(@PathVariable Long id) {
        return repository.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    @PostMapping
    public ResponseEntity<?> create(@RequestBody ParkingSession session) {
        try {
            String checkUrl = motoristsUrl + "/api/motorists/" + session.getMotoristId();
            restTemplate.getForObject(checkUrl, Object.class);
        } catch (Exception e) {
            log.warn("Motorist {} not found: {}", session.getMotoristId(), e.getMessage());
            return ResponseEntity.badRequest().body(Map.of("error", "Motorist not found"));
        }

        ParkingSession saved = repository.save(session);
        redisTemplate.delete(CACHE_KEY);

        try {
            restTemplate.postForObject(notifyUrl + "/api/notifications",
                    Map.of("type", "PARKING_SESSION",
                           "message", "Создан сеанс стоянки #" + saved.getId() +
                                      ", авто " + saved.getCarNumber()),
                    String.class);
        } catch (Exception e) {
            log.warn("Notify failed: {}", e.getMessage());
        }

        return ResponseEntity.ok(saved);
    }

    @PutMapping("/{id}")
    public ResponseEntity<ParkingSession> update(@PathVariable Long id,
                                                 @RequestBody ParkingSession session) {
        return repository.findById(id)
                .map(existing -> {
                    existing.setMotoristId(session.getMotoristId());
                    existing.setCarNumber(session.getCarNumber());
                    existing.setZone(session.getZone());
                    existing.setHours(session.getHours());
                    existing.setPaid(session.getPaid());
                    ParkingSession saved = repository.save(existing);
                    redisTemplate.delete(CACHE_KEY);
                    return ResponseEntity.ok(saved);
                })
                .orElse(ResponseEntity.notFound().build());
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        if (!repository.existsById(id)) {
            return ResponseEntity.notFound().build();
        }
        repository.deleteById(id);
        redisTemplate.delete(CACHE_KEY);
        return ResponseEntity.noContent().build();
    }
}
