# Deployment Guide - Student Performance Analysis System

## Deployment Options

This guide covers various ways to deploy the Student Performance Analysis System.

---

## Option 1: Local Development (Current Setup)

### Requirements
- Python 3.7+
- Modern web browser
- 2 Terminal windows

### Steps

1. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   python app.py
   ```
   Backend runs on: `http://localhost:5000`

2. **Frontend Setup**
   ```bash
   cd frontend
   python -m http.server 8000
   ```
   Frontend runs on: `http://localhost:8000`

3. **Access Application**
   - Open browser to: `http://localhost:8000`

---

## Option 2: Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed
- Git installed

### Steps

1. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

2. **Create Procfile** (in backend folder)
   ```
   web: python app.py
   ```

3. **Create runtime.txt** (in backend folder)
   ```
   python-3.9.10
   ```

4. **Update configuration** for production:
   ```python
   # In app.py
   app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

---

## Option 3: Docker Containerization

### Prerequisites
- Docker installed
- Docker Hub account (optional)

### Create Dockerfile** (in backend folder)
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

### Build & Run
```bash
# Build image
docker build -t student-analyzer:1.0 .

# Run container
docker run -p 5000:5000 student-analyzer:1.0
```

---

## Option 4: PythonAnywhere Deployment

### Steps

1. **Upload files** to PythonAnywhere
2. **Create web app** with Flask
3. **Configure WSGI file**
4. **Set up virtual environment**
5. **Install dependencies**

### Configuration
```python
# pythonanywhere_wsgi.py
import sys
path = '/home/username/student-analyzer'
sys.path.append(path)

from backend.app import app as application
```

---

## Option 5: AWS Deployment

### Using AWS Elastic Beanstalk

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize**
   ```bash
   eb init -p python-3.9 student-analyzer
   ```

3. **Create environment**
   ```bash
   eb create production
   ```

4. **Deploy**
   ```bash
   eb deploy
   ```

### Using AWS EC2

1. **Launch EC2 instance** (Ubuntu 20.04)
2. **Connect and setup:**
   ```bash
   sudo apt update
   sudo apt install python3-pip
   pip3 install -r requirements.txt
   ```
3. **Run with Gunicorn:**
   ```bash
   pip3 install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

---

## Option 6: DigitalOcean Deployment

### Prerequisites
- DigitalOcean account
- Droplet created (Ubuntu 20.04)

### Steps

1. **SSH into droplet**
   ```bash
   ssh root@your_droplet_ip
   ```

2. **Setup environment**
   ```bash
   apt update && apt upgrade
   apt install python3-pip python3-venv
   cd /var/www
   git clone <your-repo>
   cd student-analyzer
   ```

3. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Install Gunicorn and Nginx**
   ```bash
   pip install gunicorn
   apt install nginx
   ```

5. **Configure Nginx**
   ```nginx
   server {
       listen 80;
       server_name your_domain.com;

       location / {
           proxy_pass http://127.0.0.1:5000;
       }
   }
   ```

6. **Create systemd service**
   ```bash
   # /etc/systemd/system/student-analyzer.service
   [Unit]
   Description=Student Performance Analyzer
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/var/www/student-analyzer
   ExecStart=/var/www/student-analyzer/venv/bin/gunicorn app:app

   [Install]
   WantedBy=multi-user.target
   ```

7. **Start service**
   ```bash
   systemctl start student-analyzer
   systemctl enable student-analyzer
   ```

---

## Option 7: Railway Deployment

### Steps

1. **Connect GitHub repository** to Railway
2. **Set environment variables**
3. **Configure deployment settings**
4. **Deploy automatically**

---

## Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Use strong secret keys
- [ ] Enable HTTPS/SSL
- [ ] Set up environment variables
- [ ] Configure database (PostgreSQL recommended)
- [ ] Set up logging
- [ ] Configure CORS properly
- [ ] Enable rate limiting
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Use CDN for static files
- [ ] Set up error tracking (Sentry)

---

## Environment Variables

Create `.env` file:
```
FLASK_ENV=production
DATABASE_URL=postgresql://user:pass@localhost/db
SECRET_KEY=your-secret-key
CORS_ORIGINS=https://yourdomain.com
```

---

## Database Migration

For production, use PostgreSQL:

```bash
# Install
pip install psycopg2-binary

# Update config
DATABASE_URL = 'postgresql://user:password@localhost/students_db'
```

---

## Monitoring & Maintenance

### Recommended Tools
- **Monitoring:** Datadog, New Relic
- **Error Tracking:** Sentry
- **Logging:** ELK Stack
- **Performance:** Application Insights

### Regular Maintenance
1. Update dependencies monthly
2. Monitor server resources
3. Check error logs daily
4. Backup database daily
5. Review security logs

---

## Scaling Considerations

- **Load Balancer:** Use Nginx or HAProxy
- **Database:** Migrate to PostgreSQL with replicas
- **Caching:** Implement Redis
- **Static Files:** Use CDN (CloudFlare, AWS S3)
- **Auto-scaling:** Configure based on traffic

---

## Security Hardening

1. **Update Dependencies**
   ```bash
   pip list --outdated
   pip install --upgrade pip
   ```

2. **Enable CORS** only for trusted domains
3. **Use HTTPS** in production
4. **Implement authentication** for admin panel
5. **Validate all inputs**
6. **Use parameterized queries**
7. **Set secure headers**

---

## Common Issues & Solutions

### Database locked
```bash
# Delete and recreate
rm students.db
python app.py
```

### Port already in use
```bash
# Change port or kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### CORS errors
```python
# Check CORS_ORIGINS in config
CORS(app, resources={r"/api/*": {"origins": ["http://localhost:8000"]}})
```

---

## Cost Estimation

| Platform | Cost | Best For |
|----------|------|----------|
| PythonAnywhere | $5-50/mo | Learning |
| Heroku | $7-50/mo | Small projects |
| DigitalOcean | $5-20/mo | Small to medium |
| AWS | $5-200/mo | Enterprise |
| Docker | Variable | Any |

---

## Support & Resources

- **Official Docs:** Flask, SQLAlchemy, Heroku
- **Community:** Stack Overflow, GitHub Issues
- **Performance:** Google Lighthouse

---

For questions or deployment issues, check the README.md and API_DOCUMENTATION.md files.
