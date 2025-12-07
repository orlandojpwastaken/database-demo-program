CREATE OR REPLACE VIEW EnrollmentDetails AS
SELECT 
    e.enrollment_id,
    s.name AS student_name,
    c.course_name,
    l.name AS lecturer_name,
    c.credits,
    e.grade,
    e.semester
FROM Enrollments e
JOIN Students s ON e.student_id = s.student_id
JOIN Courses c ON e.course_id = c.course_id
JOIN Lecturers l ON c.lecturer_id = l.lecturer_id;