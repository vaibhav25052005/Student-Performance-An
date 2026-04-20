"""
Test script for Student Performance Analysis API
Run this to test all API endpoints
"""

import requests
import json

BASE_URL = 'http://localhost:5000/api'

def test_api():
    print("=" * 60)
    print("Student Performance Analysis - API Test Suite")
    print("=" * 60)
    
    # Test 1: Get all students
    print("\n1. Testing GET /students")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/students')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 2: Add a new student
    print("\n2. Testing POST /students/add")
    print("-" * 40)
    student_data = {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "math": 95,
        "science": 92,
        "english": 88
    }
    try:
        response = requests.post(f'{BASE_URL}/students/add', json=student_data)
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if data.get('success'):
            student_id = data.get('student', {}).get('id')
            print(f"✓ Student added with ID: {student_id}")
        else:
            print(f"✗ Failed to add student: {data.get('message')}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 3: Get specific student
    print("\n3. Testing GET /students/<id>")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/students/1')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 4: Update student
    print("\n4. Testing PUT /students/<id>")
    print("-" * 40)
    update_data = {
        "math": 98
    }
    try:
        response = requests.put(f'{BASE_URL}/students/1', json=update_data)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 5: Get analytics summary
    print("\n5. Testing GET /analytics/summary")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/analytics/summary')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 6: Get subject performance
    print("\n6. Testing GET /analytics/subject-performance")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/analytics/subject-performance')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 7: Get grade distribution
    print("\n7. Testing GET /analytics/grade-distribution")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/analytics/grade-distribution')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 8: Get top performers
    print("\n8. Testing GET /analytics/top-performers?limit=3")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/analytics/top-performers?limit=3')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 9: Get low performers
    print("\n9. Testing GET /analytics/low-performers?limit=2")
    print("-" * 40)
    try:
        response = requests.get(f'{BASE_URL}/analytics/low-performers?limit=2')
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("API Test Complete!")
    print("=" * 60)


if __name__ == '__main__':
    print("\nMake sure the backend server is running!")
    print("Run: python app.py")
    print("\nStarting tests in 3 seconds...\n")
    
    import time
    time.sleep(3)
    
    test_api()
