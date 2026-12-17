package ru.ithub.app;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/motorists")
public class MotoristController {

    private final MotoristRepository repository;

    public MotoristController(MotoristRepository repository) {
        this.repository = repository;
    }

    @GetMapping
    public List<Motorist> list() {
        return repository.findAll();
    }

    @GetMapping("/{id}")
    public ResponseEntity<Motorist> get(@PathVariable Long id) {
        return repository.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    @PostMapping
    public Motorist create(@RequestBody Motorist motorist) {
        return repository.save(motorist);
    }

    @PutMapping("/{id}")
    public ResponseEntity<Motorist> update(@PathVariable Long id, @RequestBody Motorist motorist) {
        return repository.findById(id)
                .map(existing -> {
                    existing.setFullName(motorist.getFullName());
                    existing.setPhone(motorist.getPhone());
                    return ResponseEntity.ok(repository.save(existing));
                })
                .orElse(ResponseEntity.notFound().build());
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        if (!repository.existsById(id)) {
            return ResponseEntity.notFound().build();
        }
        repository.deleteById(id);
        return ResponseEntity.noContent().build();
    }
}
