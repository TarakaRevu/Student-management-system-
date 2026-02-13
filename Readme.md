# Student Management System

A Python-based Student Management System demonstrating Object-Oriented Programming concepts including **Inheritance**, **Encapsulation**, and **Polymorphism**.

## Features

### Core OOP Concepts Demonstrated

1. **Inheritance**
   - `Person` (base class)
   - `Student` (inherits from Person)
   - `UndergraduateStudent` (inherits from Student)
   - `GraduateStudent` (inherits from Student)

2. **Encapsulation**
   - Private attributes (using underscore convention)
   - Property decorators for controlled access
   - Data validation in setters

3. **Polymorphism**
   - `display_info()` method overridden in subclasses
   - `calculate_gpa()` method customized for different student types
   - Different behavior for undergraduate vs graduate students

### Functionality

- **Student Management**
  - Add/Remove students
  - Support for Undergraduate and Graduate students
  - Different attributes for each student type

- **Course Management**
  - Add courses with credits
  - Enroll students in courses
  - Track course enrollment

- **Grade Management**
  - Assign letter grades (A, A-, B+, B, etc.)
  - Automatic GPA calculation
  - Grade point conversion

- **Data Persistence**
  - Save data to JSON file
  - Load data from JSON file
  - Maintains student records, courses, and grades

## Class Structure

```
Person (Base Class)
│
└── Student
    ├── UndergraduateStudent
    │   └── Attributes: major, year
    │   └── Methods: promote_year()
    │
    └── GraduateStudent
        └── Attributes: research_area, advisor
        └── Methods: custom calculate_gpa()

Course
└── Manages course information

Grade
└── Handles grading and GPA calculation

StudentManagementSystem
└── Main system orchestrator
```

## Usage

### Running the Program

```bash
python student_management_system.py
```

### Basic Operations

```python
# Create the system
sms = StudentManagementSystem()

# Add a course
course = Course("CS101", "Introduction to Programming", 3)
sms.add_course(course)

# Add an undergraduate student
student = UndergraduateStudent("UG001", "Alice", "alice@example.com", "CS")
sms.add_student(student)

# Enroll in course
student.enroll_course("CS101")

# Add grade
grade = Grade("CS101", "A")
student.add_grade("CS101", grade)

# Calculate GPA
gpa = student.calculate_gpa()
print(f"GPA: {gpa}")

# Save data
sms.save_to_file()
```

## OOP Principles in Action

### 1. Inheritance Example
```python
class Student(Person):
    def __init__(self, student_id, name, email, program):
        super().__init__(student_id, name, email)  # Call parent constructor
        self._program = program
```

### 2. Encapsulation Example
```python
@property
def name(self):
    return self._name

@name.setter
def name(self, value):
    if len(value) < 2:
        raise ValueError("Name must be at least 2 characters")
    self._name = value
```

### 3. Polymorphism Example
```python
# Graduate students have stricter GPA requirements
class GraduateStudent(Student):
    def calculate_gpa(self) -> float:
        gpa = super().calculate_gpa()
        if gpa < 3.0 and gpa > 0:
            print(f"Warning: GPA {gpa} below requirement")
        return gpa
```

## File Structure

```
student_management_system.py    # Main program
student_data.json               # Data storage (auto-generated)
README.md                       # This file
```

## Data Persistence

The system automatically saves data to `student_data.json` in the following format:

```json
{
  "students": [
    {
      "student_id": "UG001",
      "name": "Alice Johnson",
      "email": "alice@example.com",
      "program": "Undergraduate",
      "major": "Computer Science",
      "year": 2,
      "courses": ["CS101", "CS201"],
      "grades": {
        "CS101": {
          "letter_grade": "A",
          "grade_points": 4.0
        }
      }
    }
  ],
  "courses": [
    {
      "course_code": "CS101",
      "name": "Introduction to Programming",
      "credits": 3
    }
  ]
}
```

## Grade Scale

| Letter Grade | Grade Points |
|--------------|--------------|
| A            | 4.0          |
| A-           | 3.7          |
| B+           | 3.3          |
| B            | 3.0          |
| B-           | 2.7          |
| C+           | 2.3          |
| C            | 2.0          |
| C-           | 1.7          |
| D            | 1.0          |
| F            | 0.0          |

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Key Learning Points

1. **Class Hierarchies**: Understanding parent-child relationships
2. **Method Overriding**: Customizing behavior in subclasses
3. **Data Hiding**: Using properties and private attributes
4. **Type Hints**: Modern Python type annotations
5. **File I/O**: JSON serialization and deserialization
6. **Design Patterns**: Separation of concerns, single responsibility

## Future Enhancements

- Add attendance tracking
- Implement search functionality
- Add more validation rules
- Create a GUI interface
- Add database support (SQLite)
- Generate reports and transcripts
