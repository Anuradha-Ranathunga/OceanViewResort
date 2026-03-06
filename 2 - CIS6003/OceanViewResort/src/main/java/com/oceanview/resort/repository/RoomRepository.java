package com.oceanview.resort.repository;

import com.oceanview.resort.model.Room;
import com.oceanview.resort.model.enums.RoomType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;

/**
 * Repository interface for Room entity operations.
 */
@Repository
public interface RoomRepository extends JpaRepository<Room, Long> {
    List<Room> findByRoomType(RoomType roomType);
    List<Room> findByIsAvailableTrue();
    List<Room> findByRoomTypeAndIsAvailableTrue(RoomType roomType);
    Optional<Room> findByRoomNumber(String roomNumber);
    long countByIsAvailableTrue();
}
