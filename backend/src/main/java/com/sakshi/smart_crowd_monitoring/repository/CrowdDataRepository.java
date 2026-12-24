
package com.sakshi.smart_crowd_monitoring.repository;

import com.sakshi.smart_crowd_monitoring.entity.CrowdData;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface CrowdDataRepository extends JpaRepository<CrowdData, Long> {

    List<CrowdData> findByStationId(Long stationId);

}
