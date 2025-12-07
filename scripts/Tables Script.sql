CREATE DATABASE campusdb;
USE campusdb;

-- Students table
CREATE TABLE Students (
  student_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  major VARCHAR(50),
  year INT CHECK (year BETWEEN 1 AND 4)
);

-- Lecturers table
CREATE TABLE Lecturers (
  lecturer_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  department VARCHAR(50)
);

-- Courses table
CREATE TABLE Courses (
  course_id VARCHAR(10) PRIMARY KEY,
  course_name VARCHAR(100),
  credits INT,
  lecturer_id INT,
  FOREIGN KEY (lecturer_id) REFERENCES Lecturers(lecturer_id)
);

-- Enrollments table
CREATE TABLE Enrollments (
  enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
  student_id INT,
  course_id VARCHAR(10),
  grade CHAR(1),
  semester VARCHAR(10),
  FOREIGN KEY (student_id) REFERENCES Students(student_id),
  FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);