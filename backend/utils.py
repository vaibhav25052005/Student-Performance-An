"""
Student Performance Analysis - Utility Functions
Provides helper functions for data processing and analytics
"""

from datetime import datetime
from typing import List, Dict, Tuple


class PerformanceAnalyzer:
    """Utility class for performance analysis"""
    
    @staticmethod
    def calculate_gpa(math: int, science: int, english: int) -> float:
        """
        Calculate GPA from three subjects
        GPA is out of 10.0
        """
        if not (0 <= math <= 100 and 0 <= science <= 100 and 0 <= english <= 100):
            raise ValueError("All scores must be between 0 and 100")
        
        return round((math + science + english) / 30, 2)
    
    @staticmethod
    def get_grade(gpa: float) -> str:
        """Get letter grade based on GPA"""
        if gpa >= 9.0:
            return 'A'
        elif gpa >= 8.0:
            return 'B'
        elif gpa >= 7.0:
            return 'C'
        elif gpa >= 6.0:
            return 'D'
        else:
            return 'F'
    
    @staticmethod
    def is_passed(gpa: float, threshold: float = 6.0) -> bool:
        """Check if student passed (GPA >= threshold)"""
        return gpa >= threshold
    
    @staticmethod
    def get_subject_average(students: List[Dict], subject: str) -> float:
        """Calculate average score for a subject"""
        if not students:
            return 0
        
        total = sum(student.get(subject, 0) for student in students)
        return round(total / len(students), 2)
    
    @staticmethod
    def get_top_performers(students: List[Dict], limit: int = 5) -> List[Dict]:
        """Get top performing students"""
        if not students:
            return []
        
        # Sort by GPA (assuming GPA is already calculated)
        sorted_students = sorted(
            students,
            key=lambda s: s.get('gpa', 0),
            reverse=True
        )
        
        return sorted_students[:limit]
    
    @staticmethod
    def get_low_performers(students: List[Dict], limit: int = 5) -> List[Dict]:
        """Get low performing students"""
        if not students:
            return []
        
        # Sort by GPA (ascending)
        sorted_students = sorted(
            students,
            key=lambda s: s.get('gpa', 0)
        )
        
        return sorted_students[:limit]
    
    @staticmethod
    def calculate_pass_rate(students: List[Dict], threshold: float = 6.0) -> float:
        """Calculate pass rate percentage"""
        if not students:
            return 0
        
        passed = sum(1 for s in students if s.get('gpa', 0) >= threshold)
        return round((passed / len(students)) * 100, 2)
    
    @staticmethod
    def get_grade_distribution(students: List[Dict]) -> Dict[str, int]:
        """Get distribution of grades"""
        distribution = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
        
        for student in students:
            gpa = student.get('gpa', 0)
            grade = PerformanceAnalyzer.get_grade(gpa)
            distribution[grade] += 1
        
        return distribution
    
    @staticmethod
    def get_performance_summary(students: List[Dict]) -> Dict:
        """Get comprehensive performance summary"""
        if not students:
            return {
                'total_students': 0,
                'average_gpa': 0,
                'highest_gpa': 0,
                'lowest_gpa': 0,
                'math_avg': 0,
                'science_avg': 0,
                'english_avg': 0,
                'pass_rate': 0,
                'grade_distribution': {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
            }
        
        gpas = [s.get('gpa', 0) for s in students]
        
        return {
            'total_students': len(students),
            'average_gpa': round(sum(gpas) / len(gpas), 2),
            'highest_gpa': max(gpas),
            'lowest_gpa': min(gpas),
            'math_avg': PerformanceAnalyzer.get_subject_average(students, 'math'),
            'science_avg': PerformanceAnalyzer.get_subject_average(students, 'science'),
            'english_avg': PerformanceAnalyzer.get_subject_average(students, 'english'),
            'pass_rate': PerformanceAnalyzer.calculate_pass_rate(students),
            'grade_distribution': PerformanceAnalyzer.get_grade_distribution(students)
        }


class DataExporter:
    """Utility class for exporting data"""
    
    @staticmethod
    def to_csv(students: List[Dict]) -> str:
        """Convert student data to CSV format"""
        if not students:
            return "name,email,math,science,english,gpa,grade\n"
        
        csv = "name,email,math,science,english,gpa,grade\n"
        
        for student in students:
            csv += f"{student['name']},{student['email']},{student['math']},{student['science']},{student['english']},{student['gpa']},{student['grade']}\n"
        
        return csv
    
    @staticmethod
    def to_json(students: List[Dict]) -> str:
        """Convert student data to JSON format"""
        import json
        return json.dumps(students, indent=2)


class ValidationHelper:
    """Utility class for data validation"""
    
    @staticmethod
    def validate_score(score: any) -> Tuple[bool, str]:
        """Validate a score"""
        try:
            score_int = int(score)
            if score_int < 0 or score_int > 100:
                return False, "Score must be between 0 and 100"
            return True, "Valid"
        except:
            return False, "Score must be a valid integer"
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, str]:
        """Validate email format"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if re.match(pattern, email):
            return True, "Valid email"
        else:
            return False, "Invalid email format"
    
    @staticmethod
    def validate_name(name: str) -> Tuple[bool, str]:
        """Validate student name"""
        if not name or len(name) < 2:
            return False, "Name must be at least 2 characters long"
        if len(name) > 100:
            return False, "Name must not exceed 100 characters"
        return True, "Valid name"
