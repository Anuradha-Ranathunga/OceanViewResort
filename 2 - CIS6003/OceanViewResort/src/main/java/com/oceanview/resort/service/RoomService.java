package com.oceanview.resort.service;

import com.oceanview.resort.model.Room;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.repository.RoomRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Service class for room management operations.
 */
@Service
public class RoomService {

    private final RoomRepository roomRepository;

    public RoomService(RoomRepository roomRepository) {
        this.roomRepository = roomRepository;
    }

    public List<Room> getAllRooms() {
        return roomRepository.findAll();
    }

    public List<Room> getAvailableRooms() {
        return roomRepository.findByIsAvailableTrue();
    }

    public List<Room> getAvailableRoomsByType(RoomType roomType) {
        return roomRepository.findByRoomTypeAndIsAvailableTrue(roomType);
    }

    public long getAvailableRoomCount() {
        return roomRepository.countByIsAvailableTrue();
    }

    public long getTotalRoomCount() {
        return roomRepository.count();
    }

    public Room save(Room room) {
        return roomRepository.save(room);
    }
}
