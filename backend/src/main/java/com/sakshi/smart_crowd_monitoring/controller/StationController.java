
package com.sakshi.smart_crowd_monitoring.controller;

import com.sakshi.smart_crowd_monitoring.entity.Station;
import com.sakshi.smart_crowd_monitoring.service.StationService;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/stations")
@CrossOrigin(origins = "*")
public class StationController {

    private final StationService stationService;

    public StationController(StationService stationService) {
        this.stationService = stationService;
    }

    @PostMapping
    public Station addStation(@RequestBody Station station) {
        return stationService.saveStation(station);
    }

    @GetMapping
    public List<Station> getAllStations() {
        return stationService.getAllStations();
    }

    @GetMapping("/{id}")
    public Optional<Station> getStationById(@PathVariable Long id) {
        return stationService.getStationById(id);
    }

    @DeleteMapping("/{id}")
    public String deleteStation(@PathVariable Long id) {
        stationService.deleteStation(id);
        return "Station deleted successfully!";
    }
}

