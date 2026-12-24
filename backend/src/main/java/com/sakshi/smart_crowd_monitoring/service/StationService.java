
package com.sakshi.smart_crowd_monitoring.service;

import com.sakshi.smart_crowd_monitoring.entity.Station;
import com.sakshi.smart_crowd_monitoring.repository.StationRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class StationService {

    private final StationRepository stationRepository;

    public StationService(StationRepository stationRepository) {
        this.stationRepository = stationRepository;
    }

    public Station saveStation(Station station) {
        return stationRepository.save(station);
    }

    public List<Station> getAllStations() {
        return stationRepository.findAll();
    }

    public Optional<Station> getStationById(Long id) {
        return stationRepository.findById(id);
    }

    public void deleteStation(Long id) {
        stationRepository.deleteById(id);
    }
}
