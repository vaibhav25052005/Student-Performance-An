# Student Performance Analysis - Backend Configuration

import os

# Database Configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///students.db')
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Flask Configuration
DEBUG = True
TESTING = False
JSON_SORT_KEYS = False

# CORS Configuration
CORS_ORIGINS = ['http://localhost:3000', 'http://localhost:8000', 'http://127.0.0.1:5500']

# API Configuration
API_VERSION = '1.0'
API_PREFIX = '/api'

# Validation Rules
MIN_SCORE = 0
MAX_SCORE = 100
PASS_GPA_THRESHOLD = 6.0
