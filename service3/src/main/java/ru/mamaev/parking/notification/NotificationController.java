package ru.mamaev.parking.notification;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/notifications")
public class NotificationController {

    private static final Logger log = LoggerFactory.getLogger(NotificationController.class);

    @PostMapping
    public ResponseEntity<String> receive(@RequestBody Map<String, Object> message) {
        log.info("PARKING NOTIFICATION: {}", message);
        return ResponseEntity.ok("logged");
    }
}
