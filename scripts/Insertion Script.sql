INSERT INTO Students (name, major, year) VALUES
('Alice Johnson', 'Computer Science', 1),
('Bob Smith', 'Information Systems', 2),
('Charlie Brown', 'Computer Science', 3),
('Diana Prince', 'Information Systems', 1),
('Edward Norton', 'Computer Science', 2),
('Fiona Apple', 'Marketing', 1),
('George Lucas', 'Tourism', 4),
('Helen Troy', 'Computer Science', 3),
('Ivan Petrov', 'Information Systems', 2),
('Julia Roberts', 'Marketing', 1),
('Kevin Hart', 'Computer Science', 1),
('Luna Lovegood', 'Tourism', 2),
('Michael Jordan', 'Information Systems', 3),
('Nina Simone', 'Computer Science', 2),
('Oscar Wilde', 'Marketing', 4),
('Penny Lane', 'Tourism', 1),
('Quincy Jones', 'Computer Science', 3),
('Rachel Green', 'Information Systems', 2),
('Steve Jobs', 'Computer Science', 4),
('Tina Turner', 'Marketing', 1),
('Uma Thurman', 'Tourism', 3),
('Victor Hugo', 'Computer Science', 2),
('Wendy Williams', 'Information Systems', 1),
('Xavier Woods', 'Marketing', 4),
('Yara Shahidi', 'Tourism', 2),
('Zoe Kravitz', 'Computer Science', 3);

INSERT INTO Lecturers (name, department) VALUES
('Dr. John Smith', 'Computer Science'),
('Prof. Sarah Adams', 'Information Systems'),
('Dr. Michael Brown', 'Marketing'),
('Dr. Emily Davis', 'Tourism'),
('Prof. David Wilson', 'Computer Science'),
('Dr. Lisa Garcia', 'Information Systems'),
('Prof. James Miller', 'Marketing'),
('Dr. Maria Rodriguez', 'Tourism'),
('Prof. Robert Taylor', 'Computer Science'),
('Dr. Jennifer Lee', 'Information Systems'),
('Prof. William Clark', 'Marketing'),
('Dr. Patricia Hall', 'Tourism');

INSERT INTO Courses VALUES
-- Computer Science Courses (lecturers 1, 5, 9 - Dr. John Smith, Prof. David Wilson, Prof. Robert Taylor)
('CS101', 'Intro to Programming', 3, 1),
('CS102', 'Data Structures', 3, 1),
('CS201', 'Algorithms', 4, 5),
('CS202', 'Object-Oriented Programming', 3, 9),
('CS301', 'Database Systems', 4, 1),
('CS302', 'Software Engineering', 3, 5),
('CS401', 'Computer Networks', 4, 9),
('CS402', 'Artificial Intelligence', 3, 1),

-- Information Systems Courses (lecturers 2, 6, 10 - Prof. Sarah Adams, Dr. Lisa Garcia, Dr. Jennifer Lee)
('IS101', 'Business Fundamentals', 3, 2),
('IS201', 'Business Systems', 3, 2),
('IS301', 'System Analysis', 4, 6),
('IS302', 'Project Management', 3, 10),
('IS401', 'Enterprise Systems', 4, 2),
('IS402', 'Data Analytics', 3, 6),

-- Marketing Courses (lecturers 3, 7, 11 - Dr. Michael Brown, Prof. James Miller, Prof. William Clark)
('MK101', 'Marketing Principles', 3, 3),
('MK201', 'Consumer Behavior', 3, 7),
('MK301', 'Digital Marketing', 4, 11),
('MK302', 'Brand Management', 3, 3),
('MK401', 'Marketing Strategy', 4, 7),

-- Tourism Courses (lecturers 4, 8, 12 - Dr. Emily Davis, Dr. Maria Rodriguez, Dr. Patricia Hall)
('TO101', 'Tourism Fundamentals', 3, 4),
('TO201', 'Hospitality Management', 3, 8),
('TO301', 'Travel Planning', 4, 12),
('TO302', 'Cultural Tourism', 3, 4),
('TO401', 'Sustainable Tourism', 4, 8);

INSERT INTO Enrollments (student_id, course_id, grade, semester) VALUES
-- Alice Johnson (CS Year 1)
(1, 'CS101', 'A', '2024-1'),
(1, 'CS102', 'B', '2024-1'),
(1, 'IS101', 'A', '2024-2'),

-- Bob Smith (IS Year 2)
(2, 'IS201', 'A', '2024-1'),
(2, 'IS101', 'B', '2023-2'),
(2, 'CS101', 'B', '2023-1'),
(2, 'IS301', 'A', '2024-2'),

-- Charlie Brown (CS Year 3)
(3, 'CS101', 'A', '2022-1'),
(3, 'CS102', 'A', '2022-1'),
(3, 'CS201', 'B', '2022-2'),
(3, 'CS202', 'A', '2023-1'),
(3, 'CS301', 'B', '2023-2'),
(3, 'CS302', 'A', '2024-1'),

-- Diana Prince (IS Year 1)
(4, 'IS101', 'A', '2024-1'),
(4, 'CS101', 'B', '2024-1'),
(4, 'IS201', 'A', '2024-2'),

-- Edward Norton (CS Year 2)
(5, 'CS101', 'A', '2023-1'),
(5, 'CS102', 'A', '2023-1'),
(5, 'CS201', 'B', '2023-2'),
(5, 'CS202', 'A', '2024-1'),
(5, 'IS101', 'B', '2024-2'),

-- Fiona Apple (Marketing Year 1)
(6, 'MK101', 'A', '2024-1'),
(6, 'IS101', 'B', '2024-2'),

-- George Lucas (Tourism Year 4)
(7, 'TO101', 'B', '2021-1'),
(7, 'TO201', 'A', '2021-2'),
(7, 'TO301', 'B', '2022-1'),
(7, 'TO302', 'A', '2022-2'),
(7, 'TO401', 'A', '2023-1'),
(7, 'MK101', 'B', '2023-2'),

-- Helen Troy (CS Year 3)
(8, 'CS101', 'A', '2022-1'),
(8, 'CS102', 'A', '2022-1'),
(8, 'CS201', 'A', '2022-2'),
(8, 'CS202', 'A', '2023-1'),
(8, 'CS301', 'B', '2023-2'),
(8, 'CS302', 'A', '2024-1'),

-- Ivan Petrov (IS Year 2)
(9, 'IS101', 'B', '2023-1'),
(9, 'CS101', 'B', '2023-1'),
(9, 'IS201', 'A', '2023-2'),
(9, 'IS301', 'B', '2024-1'),

-- Julia Roberts (Marketing Year 1)
(10, 'MK101', 'A', '2024-1'),
(10, 'IS101', 'A', '2024-2'),

-- Kevin Hart (CS Year 1)
(11, 'CS101', 'B', '2024-1'),
(11, 'IS101', 'B', '2024-2'),

-- Luna Lovegood (Tourism Year 2)
(12, 'TO101', 'A', '2023-1'),
(12, 'TO201', 'A', '2023-2'),
(12, 'IS101', 'B', '2024-1'),

-- Michael Jordan (IS Year 3)
(13, 'IS101', 'A', '2022-1'),
(13, 'IS201', 'A', '2022-2'),
(13, 'IS301', 'B', '2023-1'),
(13, 'IS302', 'A', '2023-2'),
(13, 'CS101', 'B', '2024-1'),

-- Nina Simone (CS Year 2)
(14, 'CS101', 'A', '2023-1'),
(14, 'CS102', 'A', '2023-1'),
(14, 'CS201', 'B', '2023-2'),
(14, 'CS202', 'A', '2024-1'),

-- Oscar Wilde (Marketing Year 4)
(15, 'MK101', 'B', '2021-1'),
(15, 'MK201', 'A', '2021-2'),
(15, 'MK301', 'A', '2022-1'),
(15, 'MK302', 'B', '2022-2'),
(15, 'MK401', 'A', '2023-1'),

-- Penny Lane (Tourism Year 1)
(16, 'TO101', 'A', '2024-1'),
(16, 'IS101', 'B', '2024-2'),

-- Quincy Jones (CS Year 3)
(17, 'CS101', 'A', '2022-1'),
(17, 'CS102', 'A', '2022-1'),
(17, 'CS201', 'A', '2022-2'),
(17, 'CS202', 'A', '2023-1'),
(17, 'CS301', 'A', '2023-2'),
(17, 'CS302', 'B', '2024-1'),

-- Rachel Green (IS Year 2)
(18, 'IS101', 'A', '2023-1'),
(18, 'IS201', 'B', '2023-2'),
(18, 'IS301', 'A', '2024-1'),
(18, 'CS101', 'B', '2024-2'),

-- Steve Jobs (CS Year 4)
(19, 'CS101', 'A', '2021-1'),
(19, 'CS102', 'A', '2021-1'),
(19, 'CS201', 'A', '2021-2'),
(19, 'CS202', 'A', '2022-1'),
(19, 'CS301', 'A', '2022-2'),
(19, 'CS302', 'A', '2023-1'),
(19, 'CS401', 'A', '2023-2'),
(19, 'CS402', 'A', '2024-1'),

-- Tina Turner (Marketing Year 1)
(20, 'MK101', 'A', '2024-1'),

-- Uma Thurman (Tourism Year 3)
(21, 'TO101', 'A', '2022-1'),
(21, 'TO201', 'B', '2022-2'),
(21, 'TO301', 'A', '2023-1'),
(21, 'TO302', 'A', '2023-2'),
(21, 'IS101', 'B', '2024-1'),

-- Victor Hugo (CS Year 2)
(22, 'CS101', 'B', '2023-1'),
(22, 'CS102', 'A', '2023-1'),
(22, 'CS201', 'B', '2023-2'),
(22, 'CS202', 'B', '2024-1'),

-- Wendy Williams (IS Year 1)
(23, 'IS101', 'A', '2024-1'),
(23, 'CS101', 'B', '2024-2'),

-- Xavier Woods (Marketing Year 4)
(24, 'MK101', 'A', '2021-1'),
(24, 'MK201', 'B', '2021-2'),
(24, 'MK301', 'A', '2022-1'),
(24, 'MK302', 'A', '2022-2'),
(24, 'MK401', 'A', '2023-1'),

-- Yara Shahidi (Tourism Year 2)
(25, 'TO101', 'A', '2023-1'),
(25, 'TO201', 'A', '2023-2'),
(25, 'MK101', 'B', '2024-1'),

-- Zoe Kravitz (CS Year 3)
(26, 'CS101', 'A', '2022-1'),
(26, 'CS102', 'A', '2022-1'),
(26, 'CS201', 'A', '2022-2'),
(26, 'CS202', 'A', '2023-1'),
(26, 'CS301', 'A', '2023-2'),
(26, 'CS302', 'A', '2024-1');
