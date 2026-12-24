
package com.sakshi.smart_crowd_monitoring.controller;

import com.sakshi.smart_crowd_monitoring.entity.CrowdData;
import com.sakshi.smart_crowd_monitoring.service.CrowdDataService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/crowd")
@CrossOrigin(origins = "*")
public class CrowdDataController {

    private final CrowdDataService crowdDataService;

    public CrowdDataController(CrowdDataService crowdDataService) {
        this.crowdDataService = crowdDataService;
    }

    @PostMapping
    public CrowdData addCrowdData(@RequestBody CrowdData crowdData) {
        return crowdDataService.saveCrowdData(crowdData);
    }

    @GetMapping
    public List<CrowdData> getAllCrowdData() {
        return crowdDataService.getAllCrowdData();
    }

    @GetMapping("/station/{stationId}")
    public List<CrowdData> getCrowdByStation(@PathVariable Long stationId) {
        return crowdDataService.getCrowdDataByStationId(stationId);
    }

    @DeleteMapping("/{id}")
    public String deleteCrowdData(@PathVariable Long id) {
        crowdDataService.deleteCrowdData(id);
        return "Crowd data deleted successfully!";
    }
}
