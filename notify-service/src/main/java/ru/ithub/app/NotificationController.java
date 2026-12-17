package ru.ithub.app;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/notifications")
public class NotificationController {

    private static final Logger log = LoggerFactory.getLogger(NotificationController.class);
    private final List<Map<String, Object>> notifications = new ArrayList<>();

    @PostMapping
    public String receive(@RequestBody Map<String, Object> message) {
        notifications.add(message);
        log.info("NOTIFICATION: {}", message);
        return "logged";
    }

    @GetMapping
    public List<Map<String, Object>> list() {
        return notifications;
    }
}
