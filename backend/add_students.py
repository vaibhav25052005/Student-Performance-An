#!/usr/bin/env python3
"""
Add sample students to the database
"""

from app import app, db, Student

def add_sample_students():
    """Add sample students to the database"""
    with app.app_context():
        # Clear existing students
        Student.query.delete()
        db.session.commit()

        # Add sample students
        students_data = [
            {
                'name': 'John Doe',
                'email': 'john@example.com',
                'math': 85,
                'science': 90,
                'english': 78
            },
            {
                'name': 'Jane Smith',
                'email': 'jane@example.com',
                'math': 92,
                'science': 88,
                'english': 95
            },
            {
                'name': 'Bob Johnson',
                'email': 'bob@example.com',
                'math': 65,
                'science': 72,
                'english': 68
            },
            {
                'name': 'Alice Brown',
                'email': 'alice@example.com',
                'math': 78,
                'science': 85,
                'english': 82
            },
            {
                'name': 'Charlie Wilson',
                'email': 'charlie@example.com',
                'math': 88,
                'science': 91,
                'english': 87
            }
        ]

        for student_data in students_data:
            student = Student(
                name=student_data['name'],
                email=student_data['email'],
                math=student_data['math'],
                science=student_data['science'],
                english=student_data['english']
            )
            db.session.add(student)

        db.session.commit()
        print("✅ Added 5 sample students to database!")

        # Show all students
        students = Student.query.all()
        print(f"\n📊 Total students: {len(students)}")
        print("\n📋 Student List:")
        print("-" * 60)
        for student in students:
            gpa = student.calculate_gpa()
            grade = student.get_grade()
            status = "Pass" if gpa >= 6.0 else "Fail"
            print(f"ID: {student.id} | {student.name} | GPA: {gpa} | Grade: {grade} | Status: {status}")

if __name__ == '__main__':
    add_sample_students()