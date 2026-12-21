SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';
SELECT device_id, device_type FROM devices WHERE status = 'Spare';
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type ORDER BY total DESC, device_type;
