import json
from datetime import datetime
from typing import List, Dict, Optional


class Person:
    """Base class for all people in the system"""
    
    def __init__(self, person_id: str, name: str, email: str):
        self._person_id = person_id  # Encapsulation: private attribute
        self._name = name
        self._email = email
    
    @property
    def person_id(self):
        return self._person_id
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if len(value) < 2:
            raise ValueError("Name must be at least 2 characters")
        self._name = value
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if '@' not in value:
            raise ValueError("Invalid email format")
        self._email = value
    
    def display_info(self):
        """Display basic information - will be overridden"""
        return f"ID: {self._person_id}, Name: {self._name}, Email: {self._email}"


class Student(Person):
    """Student class - inherits from Person"""
    
    def __init__(self, student_id: str, name: str, email: str, program: str):
        super().__init__(student_id, name, email)
        self._program = program
        self._courses: List[str] = []
        self._grades: Dict[str, 'Grade'] = {}
    
    @property
    def program(self):
        return self._program
    
    def enroll_course(self, course_code: str):
        """Enroll student in a course"""
        if course_code not in self._courses:
            self._courses.append(course_code)
            print(f"✓ {self._name} enrolled in {course_code}")
        else:
            print(f"✗ Already enrolled in {course_code}")
    
    def add_grade(self, course_code: str, grade: 'Grade'):
        """Add grade for a course"""
        if course_code in self._courses:
            self._grades[course_code] = grade
            print(f"✓ Grade added for {course_code}: {grade.letter_grade}")
        else:
            print(f"✗ Not enrolled in {course_code}")
    
    def calculate_gpa(self) -> float:
        """Calculate GPA - polymorphism: can be overridden by subclasses"""
        if not self._grades:
            return 0.0
        
        total_points = sum(grade.grade_points for grade in self._grades.values())
        return round(total_points / len(self._grades), 2)
    
    def display_info(self):
        """Override parent method"""
        base_info = super().display_info()
        gpa = self.calculate_gpa()
        return f"{base_info}\nProgram: {self._program}\nCourses: {len(self._courses)}\nGPA: {gpa}"
    
    def to_dict(self):
        """Convert to dictionary for file storage"""
        return {
            'student_id': self._person_id,
            'name': self._name,
            'email': self._email,
            'program': self._program,
            'courses': self._courses,
            'grades': {code: grade.to_dict() for code, grade in self._grades.items()}
        }


class UndergraduateStudent(Student):
    """Undergraduate student - demonstrates inheritance"""
    
    def __init__(self, student_id: str, name: str, email: str, major: str):
        super().__init__(student_id, name, email, "Undergraduate")
        self._major = major
        self._year = 1
    
    @property
    def major(self):
        return self._major
    
    @property
    def year(self):
        return self._year
    
    def promote_year(self):
        """Promote student to next year"""
        if self._year < 4:
            self._year += 1
            print(f"✓ {self._name} promoted to Year {self._year}")
        else:
            print(f"✗ {self._name} is in final year")
    
    def display_info(self):
        """Override to add undergraduate-specific info"""
        base_info = super().display_info()
        return f"{base_info}\nMajor: {self._major}\nYear: {self._year}"
    
    def to_dict(self):
        data = super().to_dict()
        data['major'] = self._major
        data['year'] = self._year
        data['type'] = 'undergraduate'
        return data


class GraduateStudent(Student):
    """Graduate student - demonstrates inheritance"""
    
    def __init__(self, student_id: str, name: str, email: str, research_area: str):
        super().__init__(student_id, name, email, "Graduate")
        self._research_area = research_area
        self._advisor = None
    
    @property
    def research_area(self):
        return self._research_area
    
    @property
    def advisor(self):
        return self._advisor
    
    @advisor.setter
    def advisor(self, advisor_name: str):
        self._advisor = advisor_name
    
    def calculate_gpa(self) -> float:
        """Override GPA calculation - graduate students need higher standards"""
        gpa = super().calculate_gpa()
        # Graduate students: warn if GPA below 3.0
        if gpa < 3.0 and gpa > 0:
            print(f"⚠ Warning: GPA {gpa} is below graduate requirement (3.0)")
        return gpa
    
    def display_info(self):
        """Override to add graduate-specific info"""
        base_info = super().display_info()
        advisor_info = f"Advisor: {self._advisor}" if self._advisor else "Advisor: Not assigned"
        return f"{base_info}\nResearch Area: {self._research_area}\n{advisor_info}"
    
    def to_dict(self):
        data = super().to_dict()
        data['research_area'] = self._research_area
        data['advisor'] = self._advisor
        data['type'] = 'graduate'
        return data


class Course:
    """Course class"""
    
    def __init__(self, course_code: str, name: str, credits: int):
        self._course_code = course_code
        self._name = name
        self._credits = credits
    
    @property
    def course_code(self):
        return self._course_code
    
    @property
    def name(self):
        return self._name
    
    @property
    def credits(self):
        return self._credits
    
    def display_info(self):
        return f"{self._course_code}: {self._name} ({self._credits} credits)"
    
    def to_dict(self):
        return {
            'course_code': self._course_code,
            'name': self._name,
            'credits': self._credits
        }


class Grade:
    """Grade class - demonstrates polymorphism through different grade types"""
    
    GRADE_SCALE = {
        'A': 4.0, 'A-': 3.7,
        'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7,
        'D': 1.0, 'F': 0.0
    }
    
    def __init__(self, course_code: str, letter_grade: str):
        if letter_grade not in self.GRADE_SCALE:
            raise ValueError(f"Invalid grade: {letter_grade}")
        
        self._course_code = course_code
        self._letter_grade = letter_grade
        self._grade_points = self.GRADE_SCALE[letter_grade]
        self._date = datetime.now().strftime("%Y-%m-%d")
    
    @property
    def letter_grade(self):
        return self._letter_grade
    
    @property
    def grade_points(self):
        return self._grade_points
    
    @property
    def course_code(self):
        return self._course_code
    
    def display_info(self):
        return f"{self._course_code}: {self._letter_grade} ({self._grade_points} points) - {self._date}"
    
    def to_dict(self):
        return {
            'course_code': self._course_code,
            'letter_grade': self._letter_grade,
            'grade_points': self._grade_points,
            'date': self._date
        }


class StudentManagementSystem:
    """Main system class - manages all students and courses"""
    
    def __init__(self):
        self._students: Dict[str, Student] = {}
        self._courses: Dict[str, Course] = {}
        self._data_file = "student_data.json"
    
    def add_student(self, student: Student):
        """Add a new student"""
        if student.person_id in self._students:
            print(f"✗ Student {student.person_id} already exists")
        else:
            self._students[student.person_id] = student
            print(f"✓ Student added: {student.name}")
    
    def remove_student(self, student_id: str):
        """Remove a student"""
        if student_id in self._students:
            student = self._students.pop(student_id)
            print(f"✓ Student removed: {student.name}")
        else:
            print(f"✗ Student {student_id} not found")
    
    def find_student(self, student_id: str) -> Optional[Student]:
        """Find a student by ID"""
        return self._students.get(student_id)
    
    def add_course(self, course: Course):
        """Add a new course"""
        if course.course_code in self._courses:
            print(f"✗ Course {course.course_code} already exists")
        else:
            self._courses[course.course_code] = course
            print(f"✓ Course added: {course.name}")
    
    def find_course(self, course_code: str) -> Optional[Course]:
        """Find a course by code"""
        return self._courses.get(course_code)
    
    def list_all_students(self):
        """List all students"""
        if not self._students:
            print("No students in the system")
            return
        
        print("\n" + "="*60)
        print("ALL STUDENTS")
        print("="*60)
        for student in self._students.values():
            print(f"\n{student.display_info()}")
            print("-"*60)
    
    def list_all_courses(self):
        """List all courses"""
        if not self._courses:
            print("No courses in the system")
            return
        
        print("\n" + "="*60)
        print("ALL COURSES")
        print("="*60)
        for course in self._courses.values():
            print(course.display_info())
    
    def save_to_file(self):
        """Save data to file"""
        try:
            data = {
                'students': [s.to_dict() for s in self._students.values()],
                'courses': [c.to_dict() for c in self._courses.values()]
            }
            
            with open(self._data_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"✓ Data saved to {self._data_file}")
        except Exception as e:
            print(f"✗ Error saving data: {e}")
    
    def load_from_file(self):
        """Load data from file"""
        try:
            with open(self._data_file, 'r') as f:
                data = json.load(f)
            
            # Load courses
            for course_data in data.get('courses', []):
                course = Course(
                    course_data['course_code'],
                    course_data['name'],
                    course_data['credits']
                )
                self._courses[course.course_code] = course
            
            # Load students
            for student_data in data.get('students', []):
                student_type = student_data.get('type', 'undergraduate')
                
                if student_type == 'undergraduate':
                    student = UndergraduateStudent(
                        student_data['student_id'],
                        student_data['name'],
                        student_data['email'],
                        student_data['major']
                    )
                    student._year = student_data.get('year', 1)
                else:
                    student = GraduateStudent(
                        student_data['student_id'],
                        student_data['name'],
                        student_data['email'],
                        student_data['research_area']
                    )
                    student._advisor = student_data.get('advisor')
                
                # Restore courses and grades
                student._courses = student_data.get('courses', [])
                for course_code, grade_data in student_data.get('grades', {}).items():
                    grade = Grade(grade_data['course_code'], grade_data['letter_grade'])
                    student._grades[course_code] = grade
                
                self._students[student.person_id] = student
            
            print(f"✓ Data loaded from {self._data_file}")
            print(f"  Students: {len(self._students)}, Courses: {len(self._courses)}")
        
        except FileNotFoundError:
            print(f"ℹ No existing data file found. Starting fresh.")
        except Exception as e:
            print(f"✗ Error loading data: {e}")


def main():
    """Main function demonstrating the system"""
    
    print("\n" + "="*60)
    print("STUDENT MANAGEMENT SYSTEM")
    print("="*60)
    
    # Create system
    sms = StudentManagementSystem()
    
    # Try to load existing data
    sms.load_from_file()
    
    # Add some courses
    print("\n--- Adding Courses ---")
    sms.add_course(Course("CS101", "Introduction to Programming", 3))
    sms.add_course(Course("CS201", "Data Structures", 4))
    sms.add_course(Course("CS301", "Algorithms", 4))
    sms.add_course(Course("CS401", "Machine Learning", 3))
    
    # Add undergraduate students
    print("\n--- Adding Undergraduate Students ---")
    alice = UndergraduateStudent("UG001", "Alice Johnson", "alice@example.com", "Computer Science")
    bob = UndergraduateStudent("UG002", "Bob Smith", "bob@example.com", "Information Technology")
    
    sms.add_student(alice)
    sms.add_student(bob)
    
    # Add graduate student
    print("\n--- Adding Graduate Student ---")
    charlie = GraduateStudent("GR001", "Charlie Brown", "charlie@example.com", "Machine Learning")
    charlie.advisor = "Dr. Anderson"
    sms.add_student(charlie)
    
    # Enroll students in courses
    print("\n--- Enrolling Students ---")
    alice.enroll_course("CS101")
    alice.enroll_course("CS201")
    bob.enroll_course("CS101")
    charlie.enroll_course("CS301")
    charlie.enroll_course("CS401")
    
    # Add grades
    print("\n--- Adding Grades ---")
    alice.add_grade("CS101", Grade("CS101", "A"))
    alice.add_grade("CS201", Grade("CS201", "B+"))
    bob.add_grade("CS101", Grade("CS101", "B"))
    charlie.add_grade("CS301", Grade("CS301", "A-"))
    charlie.add_grade("CS401", Grade("CS401", "A"))
    
    # Promote undergraduate student
    print("\n--- Promoting Student ---")
    alice.promote_year()
    
    # Display all students
    sms.list_all_students()
    
    # Display all courses
    print()
    sms.list_all_courses()
    
    # Save data
    print()
    sms.save_to_file()
    
    # Demonstrate polymorphism
    print("\n--- Demonstrating Polymorphism ---")
    print(f"Alice's GPA: {alice.calculate_gpa()}")
    print(f"Charlie's GPA: {charlie.calculate_gpa()}")
    
    print("\n" + "="*60)
    print("System demonstration complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
