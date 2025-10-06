# Credit Card Intelligence Platform

## Quick Start

### Prerequisites
- Python 3.8+ OR Docker
- Node.js 14+ (if not using Docker)

### Option 1: Run with Docker (Easiest)
```bash
docker-compose up --build
```

### Option 2: Run Locally

#### Backend:
```bash
cd backend
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
python app/main.py
```

#### Frontend (new terminal):
```bash
cd frontend
npm install
npm start
```

## Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Features

1. **Credit Card Recommendations**
   - Enter your profile details
   - Get top 3 personalized card recommendations
   - See estimated rewards and benefits

2. **User Segmentation**
   - Automatic classification into user segments
   - Tailored recommendations based on segment

3. **API Endpoints**
   - `/api/v1/recommend` - Get recommendations
   - `/api/v1/segments` - View customer segments
   - `/health` - Health check
   - `/docs` - Interactive API documentation

## Testing the Application

1. Open http://localhost:3000
2. Enter sample data:
   - Age: 30
   - Income: 15 lakhs
   - Monthly Spend: 35000
   - Credit Score: 750
3. Click "Get Recommendations"
4. View your personalized recommendations!

## Troubleshooting

If backend doesn't start:
- Make sure Python 3.8+ is installed
- Check if port 8000 is available

If frontend doesn't start:
- Make sure Node.js is installed
- Check if port 3000 is available

## Tech Stack
- Backend: FastAPI (Python)
- Frontend: React
- Containerization: Docker
