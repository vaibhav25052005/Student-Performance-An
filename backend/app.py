from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

import pathlib

# Get the frontend directory (one level up from backend)
FRONTEND_DIR = str(pathlib.Path(__file__).resolve().parent.parent)

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False

# Initialize extensions
db = SQLAlchemy(app)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Models
class Student(db.Model):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    math = db.Column(db.Integer, nullable=False)
    science = db.Column(db.Integer, nullable=False)
    english = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def calculate_gpa(self):
        """Calculate GPA (average of all subjects out of 10)"""
        return round((self.math + self.science + self.english) / 30, 2)
    
    def get_grade(self):
        """Get letter grade based on average"""
        avg = (self.math + self.science + self.english) / 3
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'math': self.math,
            'science': self.science,
            'english': self.english,
            'gpa': self.calculate_gpa(),
            'grade': self.get_grade(),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


# Routes

@app.route('/')
def home():
    return send_from_directory(FRONTEND_DIR, 'index.html')


@app.route('/api/students', methods=['GET'])
def get_students():
    """Get all students"""
    try:
        students = Student.query.all()
        return jsonify({
            'success': True,
            'students': [student.to_dict() for student in students],
            'count': len(students)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    """Get specific student"""
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'success': False, 'message': 'Student not found'}), 404
        
        return jsonify({
            'success': True,
            'student': student.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/students/add', methods=['POST'])
def add_student():
    """Add new student"""
    try:
        data = request.get_json()
        
        # Validation
        if not all(key in data for key in ['name', 'email', 'math', 'science', 'english']):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        if data['math'] < 0 or data['math'] > 100:
            return jsonify({'success': False, 'message': 'Invalid math score'}), 400
        if data['science'] < 0 or data['science'] > 100:
            return jsonify({'success': False, 'message': 'Invalid science score'}), 400
        if data['english'] < 0 or data['english'] > 100:
            return jsonify({'success': False, 'message': 'Invalid english score'}), 400
        
        # Check if email exists
        if Student.query.filter_by(email=data['email']).first():
            return jsonify({'success': False, 'message': 'Email already exists'}), 400
        
        # Create student
        student = Student(
            name=data['name'],
            email=data['email'],
            math=int(data['math']),
            science=int(data['science']),
            english=int(data['english'])
        )
        
        db.session.add(student)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Student added successfully',
            'student': student.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    """Update student"""
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'success': False, 'message': 'Student not found'}), 404
        
        data = request.get_json()
        
        if 'name' in data:
            student.name = data['name']
        if 'email' in data:
            # Check if email already exists for another student
            existing = Student.query.filter_by(email=data['email']).first()
            if existing and existing.id != student_id:
                return jsonify({'success': False, 'message': 'Email already exists'}), 400
            student.email = data['email']
        if 'math' in data:
            if 0 <= data['math'] <= 100:
                student.math = int(data['math'])
            else:
                return jsonify({'success': False, 'message': 'Invalid math score'}), 400
        if 'science' in data:
            if 0 <= data['science'] <= 100:
                student.science = int(data['science'])
            else:
                return jsonify({'success': False, 'message': 'Invalid science score'}), 400
        if 'english' in data:
            if 0 <= data['english'] <= 100:
                student.english = int(data['english'])
            else:
                return jsonify({'success': False, 'message': 'Invalid english score'}), 400
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Student updated successfully',
            'student': student.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    """Delete student"""
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'success': False, 'message': 'Student not found'}), 404
        
        db.session.delete(student)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Student deleted successfully'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/analytics/summary', methods=['GET'])
def get_summary():
    """Get summary analytics"""
    try:
        students = Student.query.all()
        
        if not students:
            return jsonify({
                'success': True,
                'total_students': 0,
                'avg_gpa': 0,
                'top_performer': None,
                'pass_rate': 0
            }), 200
        
        # Calculate metrics
        total_students = len(students)
        gpas = [student.calculate_gpa() for student in students]
        avg_gpa = sum(gpas) / len(gpas)
        
        # Top performer
        top_student = max(students, key=lambda s: s.calculate_gpa())
        top_performer = top_student.name
        
        # Pass rate (GPA >= 6.0)
        pass_count = sum(1 for gpa in gpas if gpa >= 6.0)
        pass_rate = (pass_count / total_students) * 100
        
        return jsonify({
            'success': True,
            'total_students': total_students,
            'avg_gpa': round(avg_gpa, 2),
            'top_performer': top_performer,
            'pass_rate': round(pass_rate, 2)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/analytics/subject-performance', methods=['GET'])
def get_subject_performance():
    """Get subject-wise performance"""
    try:
        students = Student.query.all()
        
        if not students:
            return jsonify({
                'success': True,
                'math_avg': 0,
                'science_avg': 0,
                'english_avg': 0
            }), 200
        
        math_avg = sum(s.math for s in students) / len(students)
        science_avg = sum(s.science for s in students) / len(students)
        english_avg = sum(s.english for s in students) / len(students)
        
        return jsonify({
            'success': True,
            'math_avg': round(math_avg, 2),
            'science_avg': round(science_avg, 2),
            'english_avg': round(english_avg, 2)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/analytics/grade-distribution', methods=['GET'])
def get_grade_distribution():
    """Get grade distribution"""
    try:
        students = Student.query.all()
        
        grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
        
        for student in students:
            grade = student.get_grade()
            grade_counts[grade] += 1
        
        return jsonify({
            'success': True,
            'grade_distribution': grade_counts
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/analytics/top-performers', methods=['GET'])
def get_top_performers():
    """Get top performers"""
    try:
        limit = request.args.get('limit', 5, type=int)
        students = Student.query.all()
        
        # Sort by GPA
        sorted_students = sorted(students, key=lambda s: s.calculate_gpa(), reverse=True)
        top_students = sorted_students[:limit]
        
        return jsonify({
            'success': True,
            'top_performers': [student.to_dict() for student in top_students]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/analytics/low-performers', methods=['GET'])
def get_low_performers():
    """Get low performers"""
    try:
        limit = request.args.get('limit', 5, type=int)
        students = Student.query.all()
        
        # Sort by GPA (ascending)
        sorted_students = sorted(students, key=lambda s: s.calculate_gpa())
        low_students = sorted_students[:limit]
        
        return jsonify({
            'success': True,
            'low_performers': [student.to_dict() for student in low_students]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'message': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'message': 'Internal server error'}), 500


if __name__ == '__main__':
    # Create tables
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")
    
    # Run the app
    app.run(debug=True, host='localhost', port=5000)
