# API Documentation - Student Performance Analysis System

## Base URL
```
http://localhost:5000/api
```

## Response Format
All responses are in JSON format with the following structure:
```json
{
    "success": true/false,
    "message": "Response message",
    "data": {}
}
```

---

## Endpoints

### 1. Get All Students
**Endpoint:** `GET /students`

**Description:** Retrieve all students in the system

**Response (200 OK):**
```json
{
    "success": true,
    "students": [
        {
            "id": 1,
            "name": "John Doe",
            "email": "john@example.com",
            "math": 85,
            "science": 90,
            "english": 78,
            "gpa": 8.43,
            "grade": "B"
        }
    ],
    "count": 1
}
```

**cURL:**
```bash
curl -X GET http://localhost:5000/api/students
```

---

### 2. Get Specific Student
**Endpoint:** `GET /students/<student_id>`

**Description:** Get details of a specific student by ID

**Parameters:**
- `student_id` (integer, required): Student ID

**Response (200 OK):**
```json
{
    "success": true,
    "student": {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "math": 85,
        "science": 90,
        "english": 78,
        "gpa": 8.43,
        "grade": "B"
    }
}
```

**Error (404 Not Found):**
```json
{
    "success": false,
    "message": "Student not found"
}
```

**cURL:**
```bash
curl -X GET http://localhost:5000/api/students/1
```

---

### 3. Add New Student
**Endpoint:** `POST /students/add`

**Description:** Create a new student record

**Request Body:**
```json
{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "math": 92,
    "science": 88,
    "english": 95
}
```

**Required Fields:**
- `name` (string): Student name (2-100 characters)
- `email` (string): Unique email address
- `math` (integer): Math score (0-100)
- `science` (integer): Science score (0-100)
- `english` (integer): English score (0-100)

**Response (201 Created):**
```json
{
    "success": true,
    "message": "Student added successfully",
    "student": {
        "id": 2,
        "name": "Jane Smith",
        "email": "jane@example.com",
        "math": 92,
        "science": 88,
        "english": 95,
        "gpa": 9.17,
        "grade": "A"
    }
}
```

**Error (400 Bad Request):**
```json
{
    "success": false,
    "message": "Email already exists"
}
```

**cURL:**
```bash
curl -X POST http://localhost:5000/api/students/add \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "math": 92,
    "science": 88,
    "english": 95
  }'
```

---

### 4. Update Student
**Endpoint:** `PUT /students/<student_id>`

**Description:** Update student information (partial update supported)

**Parameters:**
- `student_id` (integer, required): Student ID

**Request Body (any of these fields):**
```json
{
    "name": "Jane Doe",
    "email": "janedoe@example.com",
    "math": 95,
    "science": 90,
    "english": 98
}
```

**Response (200 OK):**
```json
{
    "success": true,
    "message": "Student updated successfully",
    "student": {
        "id": 2,
        "name": "Jane Doe",
        "email": "janedoe@example.com",
        "math": 95,
        "science": 90,
        "english": 98,
        "gpa": 9.43,
        "grade": "A"
    }
}
```

**cURL:**
```bash
curl -X PUT http://localhost:5000/api/students/2 \
  -H "Content-Type: application/json" \
  -d '{"math": 95, "english": 98}'
```

---

### 5. Delete Student
**Endpoint:** `DELETE /students/<student_id>`

**Description:** Remove a student from the system

**Parameters:**
- `student_id` (integer, required): Student ID

**Response (200 OK):**
```json
{
    "success": true,
    "message": "Student deleted successfully"
}
```

**Error (404 Not Found):**
```json
{
    "success": false,
    "message": "Student not found"
}
```

**cURL:**
```bash
curl -X DELETE http://localhost:5000/api/students/2
```

---

## Analytics Endpoints

### 6. Get Summary Statistics
**Endpoint:** `GET /analytics/summary`

**Description:** Get overall performance statistics

**Response (200 OK):**
```json
{
    "success": true,
    "total_students": 5,
    "avg_gpa": 7.92,
    "top_performer": "Jane Smith",
    "pass_rate": 80.0
}
```

**cURL:**
```bash
curl -X GET http://localhost:5000/api/analytics/summary
```

---

### 7. Get Subject Performance
**Endpoint:** `GET /analytics/subject-performance`

**Description:** Get average scores by subject

**Response (200 OK):**
```json
{
    "success": true,
    "math_avg": 85.4,
    "science_avg": 86.2,
    "english_avg": 82.8
}
```

**cURL:**
```bash
curl -X GET http://localhost:5000/api/analytics/subject-performance
```

---

### 8. Get Grade Distribution
**Endpoint:** `GET /analytics/grade-distribution`

**Description:** Get count of students by grade

**Response (200 OK):**
```json
{
    "success": true,
    "grade_distribution": {
        "A": 2,
        "B": 1,
        "C": 1,
        "D": 1,
        "F": 0
    }
}
```

**cURL:**
```bash
curl -X GET http://localhost:5000/api/analytics/grade-distribution
```

---

### 9. Get Top Performers
**Endpoint:** `GET /analytics/top-performers?limit=5`

**Description:** Get top performing students

**Query Parameters:**
- `limit` (integer, optional): Number of students to return (default: 5)

**Response (200 OK):**
```json
{
    "success": true,
    "top_performers": [
        {
            "id": 2,
            "name": "Jane Smith",
            "email": "jane@example.com",
            "math": 92,
            "science": 88,
            "english": 95,
            "gpa": 9.17,
            "grade": "A"
        }
    ]
}
```

**cURL:**
```bash
curl -X GET "http://localhost:5000/api/analytics/top-performers?limit=3"
```

---

### 10. Get Low Performers
**Endpoint:** `GET /analytics/low-performers?limit=5`

**Description:** Get students with lowest performance

**Query Parameters:**
- `limit` (integer, optional): Number of students to return (default: 5)

**Response (200 OK):**
```json
{
    "success": true,
    "low_performers": [
        {
            "id": 3,
            "name": "Bob Johnson",
            "email": "bob@example.com",
            "math": 65,
            "science": 72,
            "english": 68,
            "gpa": 6.83,
            "grade": "D"
        }
    ]
}
```

**cURL:**
```bash
curl -X GET "http://localhost:5000/api/analytics/low-performers?limit=2"
```

---

## Error Handling

### Common Error Responses

**400 Bad Request:**
```json
{
    "success": false,
    "message": "Missing required fields"
}
```

**404 Not Found:**
```json
{
    "success": false,
    "message": "Endpoint not found"
}
```

**500 Internal Server Error:**
```json
{
    "success": false,
    "message": "Internal server error"
}
```

---

## Data Validation

### Score Validation
- Must be integer between 0 and 100
- Example: `85` ✓, `150` ✗, `3.5` ✗

### Email Validation
- Must be unique in database
- Must follow email format
- Example: `user@domain.com` ✓

### Name Validation
- Must be 2-100 characters
- Cannot be empty
- Example: `John Doe` ✓

---

## GPA Calculation

```
GPA = (Math + Science + English) / 30
Range: 0.0 - 10.0

Example: Math=85, Science=90, English=78
GPA = (85 + 90 + 78) / 30 = 253 / 30 = 8.43
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid data |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |

---

## Testing

Use the provided test script:
```bash
pip install requests
python test_api.py
```

Or use cURL commands provided in each endpoint section.

---

## Rate Limiting
Currently no rate limiting. For production, implement rate limiting for better security.

---

## CORS
CORS is enabled for development. Access is allowed from:
- http://localhost:3000
- http://localhost:8000
- http://127.0.0.1:5500
