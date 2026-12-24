
package com.sakshi.smart_crowd_monitoring.service;

import com.sakshi.smart_crowd_monitoring.entity.CrowdData;
import com.sakshi.smart_crowd_monitoring.repository.CrowdDataRepository;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class CrowdDataService {

    private final CrowdDataRepository crowdDataRepository;

    public CrowdDataService(CrowdDataRepository crowdDataRepository) {
        this.crowdDataRepository = crowdDataRepository;
    }

    public CrowdData saveCrowdData(CrowdData crowdData) {
        return crowdDataRepository.save(crowdData);
    }

    public List<CrowdData> getAllCrowdData() {
        return crowdDataRepository.findAll();
    }

    public List<CrowdData> getCrowdDataByStationId(Long stationId) {
        return crowdDataRepository.findByStationId(stationId);
    }

    public void deleteCrowdData(Long id) {
        crowdDataRepository.deleteById(id);
    }
}
