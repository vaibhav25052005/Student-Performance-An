# Quick Start Guide - Student Performance Analysis System

## 🚀 Getting Started in 5 Minutes

### Prerequisites
- Python 3.7+ installed
- Modern web browser
- Terminal/Command Prompt

---

## Step 1: Start Backend (Terminal 1)

```bash
# Navigate to backend folder
cd backend

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

**Expected Output:**
```
 * Running on http://localhost:5000
 * Debug mode: on
```

---

## Step 2: Start Frontend (Terminal 2)

```bash
# Navigate to frontend folder
cd frontend

# Start a web server (choose one)

# Option 1: Python 3
python -m http.server 8000

# Option 2: Python 2
python -m SimpleHTTPServer 8000

# Option 3: Using PowerShell (Windows)
python -m http.server 8000
```

**Expected Output:**
```
Serving HTTP on 0.0.0.0 port 8000
```

---

## Step 3: Open in Browser

Navigate to: **http://localhost:8000**

---

## 📋 Sample Data Setup

The system comes with sample student data. To add your own:

1. Go to **"Add Student"** tab
2. Fill in the form:
   - Name: Your student name
   - Email: student@example.com
   - Scores: 0-100 for each subject
3. Click **"Add Student"**

---

## 🎯 Quick Features Tour

### Dashboard
- View all students
- See statistics (Total, Average GPA, Top Performer, Pass Rate)
- Quick overview of performance

### Add Student
- Simple form to add new students
- Automatic GPA calculation
- Email validation

### Analytics
- Subject performance bar chart
- Grade distribution pie chart
- Performance statistics
- Highest/lowest scores

### Reports
- Download as CSV (for Excel)
- Download as JSON (for data processing)
- Print report directly

---

## 📊 Understanding the Numbers

**GPA Scale:** 0.0 - 10.0
- Calculated as: (Math + Science + English) / 30

**Grade Letters:**
- A: 9.0 - 10.0
- B: 8.0 - 8.9
- C: 7.0 - 7.9
- D: 6.0 - 6.9
- F: Below 6.0

**Pass/Fail:**
- ✅ Pass: GPA >= 6.0
- ❌ Fail: GPA < 6.0

---

## 🐛 Troubleshooting

### Backend not connecting
- Check if backend is running on port 5000
- Open browser console (F12) and check for errors
- Restart both frontend and backend

### Can't save students
- Ensure backend server is running
- Check email is unique (no duplicates)
- Check all fields are filled

### Charts not showing
- Wait a few seconds for page to load
- Refresh the page
- Check if you have added students

### Port already in use
```bash
# Windows: Find and kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux: Find and kill process
lsof -i :5000
kill -9 <PID>
```

---

## 📁 Project Files

```
backend/
├── app.py          ← Main API server
├── config.py       ← Settings
├── utils.py        ← Helper functions
├── requirements.txt ← Dependencies
└── students.db     ← Database (created automatically)

frontend/
├── index.html      ← Main page
├── style.css       ← Styling
└── script.js       ← Interactive features
```

---

## 💡 Tips

✨ **Performance Tip:** Data is stored locally in SQLite database

✨ **Offline Mode:** Frontend can work without backend with sample data

✨ **Export Data:** Use CSV for Excel, JSON for programming

✨ **Mobile Friendly:** Works on tablets and smartphones

---

## 🔗 Important URLs

- **Frontend:** http://localhost:8000
- **Backend:** http://localhost:5000
- **API Docs:** http://localhost:5000/api/students

---

## ✅ Checklist

- [ ] Python 3.7+ installed
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend running on port 5000
- [ ] Frontend server running on port 8000
- [ ] Browser open to http://localhost:8000
- [ ] Can see dashboard with statistics

---

## Next Steps

1. **Add 5-10 students** to see features in action
2. **View Analytics** to see charts and statistics
3. **Download Report** in CSV or JSON format
4. **Explore API** by visiting http://localhost:5000/api/students

---

## Need Help?

- Check the README.md for detailed documentation
- Review app.py for API endpoints
- Check browser console (F12) for errors
- Verify backend is running by visiting http://localhost:5000

**Happy analyzing! 📊**
