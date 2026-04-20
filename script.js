const API_BASE_URL = 'http://localhost:5000/api';

// Initialize application
document.addEventListener('DOMContentLoaded', () => {
    loadStudents();
    document.getElementById('student-form').addEventListener('submit', addStudent);
    updateDashboard();
});

// Show/Hide Sections
function showSection(sectionId) {
    const sections = document.querySelectorAll('.section');
    sections.forEach(section => section.classList.remove('active'));
    document.getElementById(sectionId).classList.add('active');

    if (sectionId === 'analytics') {
        setTimeout(() => {
            renderAnalyticsCharts();
        }, 100);
    } else if (sectionId === 'reports') {
        generateReport();
    }
}

// Load Students from Backend
async function loadStudents() {
    try {
        const response = await fetch(`${API_BASE_URL}/students`);
        const data = await response.json();

        if (data.success) {
            displayStudents(data.students);
            updateDashboard();
        } else {
            console.error('Error loading students:', data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        // Use sample data for demo
        const sampleData = [
            {
                id: 1,
                name: 'John Doe',
                email: 'john@example.com',
                math: 85,
                science: 90,
                english: 78,
                gpa: 8.43
            },
            {
                id: 2,
                name: 'Jane Smith',
                email: 'jane@example.com',
                math: 92,
                science: 88,
                english: 95,
                gpa: 9.17
            },
            {
                id: 3,
                name: 'Bob Johnson',
                email: 'bob@example.com',
                math: 65,
                science: 72,
                english: 68,
                gpa: 6.83
            }
        ];
        displayStudents(sampleData);
    }
}

// Display Students in Table
function displayStudents(students) {
    const tbody = document.getElementById('students-tbody');
    tbody.innerHTML = '';

    if (students.length === 0) {
        tbody.innerHTML = '<tr><td colspan="9" style="text-align: center;">No students found</td></tr>';
        return;
    }

    students.forEach(student => {
        const gpa = ((student.math + student.science + student.english) / 30).toFixed(2);
        const status = gpa >= 6 ? 'Pass' : 'Fail';
        const statusClass = gpa >= 6 ? 'pass' : 'fail';

        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${student.id}</td>
            <td>${student.name}</td>
            <td>${student.email}</td>
            <td>${student.math}</td>
            <td>${student.science}</td>
            <td>${student.english}</td>
            <td>${gpa}</td>
            <td><span class="status ${statusClass}">${status}</span></td>
            <td>
                <button class="btn btn-danger" onclick="deleteStudent(${student.id})">Delete</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

// Add New Student
async function addStudent(event) {
    event.preventDefault();

    const studentData = {
        name: document.getElementById('student-name').value,
        email: document.getElementById('student-email').value,
        math: parseInt(document.getElementById('student-math').value),
        science: parseInt(document.getElementById('student-science').value),
        english: parseInt(document.getElementById('student-english').value)
    };

    try {
        const response = await fetch(`${API_BASE_URL}/students/add`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(studentData)
        });

        const data = await response.json();

        if (data.success) {
            alert('Student added successfully!');
            document.getElementById('student-form').reset();
            loadStudents();
            showSection('dashboard');
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error adding student');
    }
}

// Delete Student
async function deleteStudent(studentId) {
    if (!confirm('Are you sure you want to delete this student?')) return;

    try {
        const response = await fetch(`${API_BASE_URL}/students/${studentId}`, {
            method: 'DELETE'
        });

        const data = await response.json();

        if (data.success) {
            alert('Student deleted successfully!');
            loadStudents();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error deleting student');
    }
}

// Update Dashboard
async function updateDashboard() {
    try {
        const response = await fetch(`${API_BASE_URL}/analytics/summary`);
        const data = response.ok ? await response.json() : { success: false };

        if (data.success) {
            document.getElementById('total-students').textContent = data.total_students;
            document.getElementById('avg-gpa').textContent = data.avg_gpa.toFixed(2);
            document.getElementById('top-performer').textContent = data.top_performer || 'N/A';
            document.getElementById('pass-rate').textContent = data.pass_rate.toFixed(1) + '%';
        } else {
            // Use local calculation
            calculateLocalStats();
        }
    } catch (error) {
        calculateLocalStats();
    }
}

// Calculate Stats from Local Data
function calculateLocalStats() {
    const rows = document.querySelectorAll('#students-tbody tr');
    const students = [];

    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length > 1) {
            students.push({
                name: cells[1].textContent,
                math: parseInt(cells[3].textContent),
                science: parseInt(cells[4].textContent),
                english: parseInt(cells[5].textContent),
                gpa: parseFloat(cells[6].textContent)
            });
        }
    });

    if (students.length > 0) {
        document.getElementById('total-students').textContent = students.length;

        const avgGPA = (students.reduce((sum, s) => sum + s.gpa, 0) / students.length).toFixed(2);
        document.getElementById('avg-gpa').textContent = avgGPA;

        const topStudent = students.reduce((max, s) => (s.gpa > max.gpa ? s : max));
        document.getElementById('top-performer').textContent = topStudent.name;

        const passCount = students.filter(s => s.gpa >= 6).length;
        const passRate = ((passCount / students.length) * 100).toFixed(1);
        document.getElementById('pass-rate').textContent = passRate + '%';
    }
}

// Render Analytics Charts
function renderAnalyticsCharts() {
    const rows = document.querySelectorAll('#students-tbody tr');
    let mathTotal = 0, scienceTotal = 0, englishTotal = 0;
    let count = 0;

    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length > 1) {
            mathTotal += parseInt(cells[3].textContent);
            scienceTotal += parseInt(cells[4].textContent);
            englishTotal += parseInt(cells[5].textContent);
            count++;
        }
    });

    if (count > 0) {
        // Subject Performance Chart
        const subjectCtx = document.getElementById('subject-chart').getContext('2d');
        new Chart(subjectCtx, {
            type: 'bar',
            data: {
                labels: ['Math', 'Science', 'English'],
                datasets: [{
                    label: 'Average Score',
                    data: [
                        (mathTotal / count).toFixed(2),
                        (scienceTotal / count).toFixed(2),
                        (englishTotal / count).toFixed(2)
                    ],
                    backgroundColor: ['#4CAF50', '#2196F3', '#ff9800'],
                    borderColor: ['#45a049', '#0b7dda', '#e68900'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });

        // Grade Distribution Chart
        const gradeCtx = document.getElementById('grade-chart').getContext('2d');
        let aCount = 0, bCount = 0, cCount = 0, dCount = 0, fCount = 0;

        rows.forEach(row => {
            const cells = row.querySelectorAll('td');
            if (cells.length > 1) {
                const gpa = parseFloat(cells[6].textContent);
                if (gpa >= 9) aCount++;
                else if (gpa >= 8) bCount++;
                else if (gpa >= 7) cCount++;
                else if (gpa >= 6) dCount++;
                else fCount++;
            }
        });

        new Chart(gradeCtx, {
            type: 'doughnut',
            data: {
                labels: ['A (9.0+)', 'B (8.0+)', 'C (7.0+)', 'D (6.0+)', 'F (<6.0)'],
                datasets: [{
                    data: [aCount, bCount, cCount, dCount, fCount],
                    backgroundColor: ['#4CAF50', '#8BC34A', '#FFC107', '#FF9800', '#f44336'],
                    borderColor: ['#fff'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });

        // Update performance stats
        const allScores = [];
        rows.forEach(row => {
            const cells = row.querySelectorAll('td');
            if (cells.length > 1) {
                allScores.push(parseInt(cells[3].textContent));
                allScores.push(parseInt(cells[4].textContent));
                allScores.push(parseInt(cells[5].textContent));
            }
        });

        if (allScores.length > 0) {
            document.getElementById('highest-score').textContent = Math.max(...allScores);
            document.getElementById('lowest-score').textContent = Math.min(...allScores);
            document.getElementById('average-score').textContent = 
                (allScores.reduce((a, b) => a + b) / allScores.length).toFixed(2);
        }
    }
}

// Generate Report
function generateReport() {
    const rows = document.querySelectorAll('#students-tbody tr');
    let html = '<table style="width: 100%; border-collapse: collapse;">';
    html += '<thead><tr style="background-color: #f5f5f5;">';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">Name</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">Email</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">Math</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">Science</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">English</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">GPA</th>';
    html += '<th style="border: 1px solid #ddd; padding: 10px;">Status</th>';
    html += '</tr></thead><tbody>';

    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length > 1) {
            html += '<tr>';
            for (let i = 1; i < 8; i++) {
                html += `<td style="border: 1px solid #ddd; padding: 10px;">${cells[i].textContent}</td>`;
            }
            html += '</tr>';
        }
    });

    html += '</tbody></table>';
    document.getElementById('report-table').innerHTML = html;
}

// Download Report
function downloadReport(format) {
    const rows = document.querySelectorAll('#students-tbody tr');
    let data = [];

    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length > 1) {
            data.push({
                name: cells[1].textContent,
                email: cells[2].textContent,
                math: cells[3].textContent,
                science: cells[4].textContent,
                english: cells[5].textContent,
                gpa: cells[6].textContent,
                status: cells[7].textContent.trim()
            });
        }
    });

    if (format === 'csv') {
        let csv = 'Name,Email,Math,Science,English,GPA,Status\n';
        data.forEach(student => {
            csv += `${student.name},${student.email},${student.math},${student.science},${student.english},${student.gpa},${student.status}\n`;
        });
        downloadFile(csv, 'students_report.csv', 'text/csv');
    } else if (format === 'json') {
        const json = JSON.stringify(data, null, 2);
        downloadFile(json, 'students_report.json', 'application/json');
    }
}

// Helper function to download file
function downloadFile(content, filename, type) {
    const blob = new Blob([content], { type: type });
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(url);
}

// Print Report
function printReport() {
    window.print();
}
