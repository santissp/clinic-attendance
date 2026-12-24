SELECT c.session,
       c.capacity,
       COUNT(s.participant_id) AS registered,
       COALESCE(SUM(s.attended), 0) AS attended,
       c.capacity - COALESCE(SUM(s.attended), 0) AS unused_spots,
       ROUND(100.0 * SUM(s.attended) / NULLIF(COUNT(s.participant_id), 0), 1)
           AS attendance_pct
FROM clinics c
LEFT JOIN signups s ON c.clinic_id = s.clinic_id
GROUP BY c.clinic_id, c.session, c.capacity
ORDER BY c.clinic_id;
