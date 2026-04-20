# Student Performance Analysis System - README

## Project Overview
This is a complete **Students Performance Analysis System** with a modern frontend and robust Python backend.

### Features
✅ Add, view, update, and delete students  
✅ Track performance across three subjects (Math, Science, English)  
✅ Automatic GPA calculation (0-10 scale)  
✅ Interactive dashboard with statistics  
✅ Analytics with charts (Bar charts, Pie charts)  
✅ Grade distribution tracking  
✅ Top and low performers identification  
✅ Export reports (CSV, JSON)  
✅ Responsive design  
✅ REST API backend  

---

## Folder Structure

```
students/code/
│
├── frontend/
│   ├── index.html          # Main HTML file
│   ├── style.css           # Styling
│   ├── script.js           # Frontend logic
│   └── ...
│
└── backend/
    ├── app.py              # Main Flask application
    ├── config.py           # Configuration settings
    ├── requirements.txt    # Python dependencies
    └── ...
```

---

## Installation & Setup

### Backend Setup

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Create virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend:**
   ```bash
   python app.py
   ```

   The backend will start at: `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend folder:**
   ```bash
   cd frontend
   ```

2. **Start a simple HTTP server:**
   ```bash
   # Using Python 3:
   python -m http.server 8000
   
   # Or using Python 2:
   python -m SimpleHTTPServer 8000
   ```

3. **Open browser:**
   Navigate to `http://localhost:8000`

---

## API Endpoints

### Students
- `GET /api/students` - Get all students
- `GET /api/students/<id>` - Get specific student
- `POST /api/students/add` - Add new student
- `PUT /api/students/<id>` - Update student
- `DELETE /api/students/<id>` - Delete student

### Analytics
- `GET /api/analytics/summary` - Get summary statistics
- `GET /api/analytics/subject-performance` - Subject averages
- `GET /api/analytics/grade-distribution` - Grade distribution
- `GET /api/analytics/top-performers` - Top 5 performers
- `GET /api/analytics/low-performers` - Bottom 5 performers

---

## How to Use

### Adding Students
1. Click "Add Student" in navigation
2. Fill in student details (name, email, scores)
3. Click "Add Student" button
4. View in Dashboard

### Viewing Performance
1. Go to "Dashboard" to see all students
2. Check statistics cards for quick insights
3. View table for detailed scores

### Analytics
1. Click "Analytics" tab
2. View subject-wise performance chart
3. Check grade distribution pie chart
4. See performance statistics

### Reports
1. Click "Reports" tab
2. Choose export format (CSV or JSON)
3. Or print the report directly

---

## Scoring & GPA System

**GPA Calculation:**
- GPA = (Math + Science + English) / 30
- Range: 0.0 to 10.0

**Grading:**
- A: 9.0 - 10.0
- B: 8.0 - 8.9
- C: 7.0 - 7.9
- D: 6.0 - 6.9
- F: Below 6.0

**Pass/Fail:**
- Pass: GPA >= 6.0
- Fail: GPA < 6.0

---

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript (Vanilla)
- Chart.js (for analytics)

### Backend
- Python 3
- Flask (Web Framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- Flask-CORS (Cross-origin requests)

---

## Database Schema

### Students Table
```
id          (Primary Key)
name        (String)
email       (String, Unique)
math        (Integer, 0-100)
science     (Integer, 0-100)
english     (Integer, 0-100)
created_at  (DateTime)
updated_at  (DateTime)
```

---

## Sample Student Data

The system includes sample data for demonstration:
- John Doe (Math: 85, Science: 90, English: 78)
- Jane Smith (Math: 92, Science: 88, English: 95)
- Bob Johnson (Math: 65, Science: 72, English: 68)

---

## Troubleshooting

### Backend Connection Issues
- Ensure backend is running on port 5000
- Check browser console for API errors
- Verify CORS is enabled

### Database Issues
- Delete `students.db` to reset database
- Recreate it by running the app again

### Port Already in Use
- Change port in `app.py`: `app.run(port=5001)`
- Or kill existing process using the port

---

## Future Enhancements

🔮 User authentication & login  
🔮 Multiple class management  
🔮 Attendance tracking  
🔮 Assignment submission system  
🔮 Parent portal access  
🔮 SMS/Email notifications  
🔮 Advanced analytics & predictions  
🔮 Mobile app version  

---

## License

This project is open source and free to use.

---

## Support

For issues or questions, please check the code comments or contact support.

**Created with ❤️ for education**
