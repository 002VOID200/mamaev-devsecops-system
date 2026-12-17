package ru.ithub.app;

import jakarta.persistence.*;

@Entity
@Table(name = "parking_sessions")
public class ParkingSession {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "motorist_id", nullable = false)
    private Long motoristId;

    @Column(name = "car_number", nullable = false)
    private String carNumber;

    @Column(name = "zone", nullable = false)
    private String zone;

    @Column(name = "hours", nullable = false)
    private Integer hours;

    @Column(name = "paid", nullable = false)
    private Boolean paid;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public Long getMotoristId() { return motoristId; }
    public void setMotoristId(Long motoristId) { this.motoristId = motoristId; }
    public String getCarNumber() { return carNumber; }
    public void setCarNumber(String carNumber) { this.carNumber = carNumber; }
    public String getZone() { return zone; }
    public void setZone(String zone) { this.zone = zone; }
    public Integer getHours() { return hours; }
    public void setHours(Integer hours) { this.hours = hours; }
    public Boolean getPaid() { return paid; }
    public void setPaid(Boolean paid) { this.paid = paid; }
}
