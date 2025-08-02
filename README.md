# 🏋️‍♂️ HealthMate-AI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/React-18.0+-61DAFB.svg)](https://reactjs.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)](https://www.docker.com/)

> An AI-powered health and fitness recommendation system that provides personalized workout routines, tailored meal plans, and intelligent health insights.

🚀 **[Live Demo](https://healthmate-ai.demo.com)** | 📚 **[Documentation](./docs)** | 🐛 **[Issues](https://github.com/ShamsRupak/HealthMate-AI/issues)**

![HealthMate-AI Dashboard](./docs/images/dashboard-preview.gif)

## ✨ Features

### 🤖 AI-Powered Recommendations
- **Personalized Workout Routines**: ML-based classification for optimal exercise plans
- **Smart Meal Planning**: Nutritionally balanced meal suggestions based on goals
- **Health Insights**: Data-driven progress tracking and health analytics
- **Natural Language Interface**: Chat with AI about fitness, nutrition, and progress

### 💪 Core Functionality
- **User Profiles**: Complete health metrics tracking (weight, height, BMI, goals)
- **Progress Tracking**: Visual charts and analytics for fitness journey
- **Workout Library**: Extensive exercise database with video demonstrations
- **Meal Database**: Comprehensive nutrition information and recipes
- **Shopping Lists**: Auto-generated grocery lists from meal plans
- **Real-time Notifications**: Workout and meal reminders

### 🛡️ Enterprise Features
- **Secure Authentication**: JWT-based auth with encrypted passwords
- **Data Privacy**: GDPR-compliant data handling
- **API Integration**: Connect with Fitbit, Apple Health (optional)
- **Offline Mode**: PWA support for offline access

## 💻 Tech Stack

| Category | Technologies |
|----------|-------------|
| **Backend** | Python 3.9+, FastAPI, MongoDB, Redis |
| **ML/AI** | scikit-learn, TensorFlow, OpenAI API, LangChain |
| **Frontend** | React 18, TypeScript, Tailwind CSS, Chart.js |
| **DevOps** | Docker, GitHub Actions, Nginx |
| **Testing** | pytest, Jest, React Testing Library |
| **Monitoring** | Prometheus, Grafana (optional) |

## 📊 Screenshots

<table>
  <tr>
    <td><img src="./docs/images/dashboard.png" alt="Dashboard" width="400"/></td>
    <td><img src="./docs/images/workout-plan.png" alt="Workout Plan" width="400"/></td>
  </tr>
  <tr>
    <td><img src="./docs/images/meal-plan.png" alt="Meal Plan" width="400"/></td>
    <td><img src="./docs/images/ai-chat.png" alt="AI Chat" width="400"/></td>
  </tr>
</table>

## 🏗️ Architecture

```mermaid
graph TB
    subgraph "Frontend"
        A[React App] --> B[API Gateway]
    end
    
    subgraph "Backend Services"
        B --> C[FastAPI Server]
        C --> D[ML Service]
        C --> E[Auth Service]
        C --> F[Data Service]
    end
    
    subgraph "ML/AI Layer"
        D --> G[Workout Classifier]
        D --> H[Meal Recommender]
        D --> I[User Clustering]
        D --> J[NLP Chat Engine]
    end
    
    subgraph "Data Layer"
        F --> K[(MongoDB)]
        F --> L[(Redis Cache)]
        J --> M[OpenAI API]
    end
```

## 🧠 How It Works

### 1. User Onboarding
- Users sign up and complete a comprehensive health profile
- ML models analyze user data to determine fitness level and goals

### 2. Personalized Plans
- **Workout Generation**: Classification model suggests exercise types
- **Meal Planning**: Recommendation engine creates balanced meal plans
- **User Segmentation**: Clustering algorithm groups similar users

### 3. Natural Language Interaction
- Integrated LLM for fitness Q&A
- Context-aware responses based on user profile
- Voice input support (optional)

### 4. Progress Tracking
- Real-time data visualization
- Predictive analytics for goal achievement
- Adaptive plan adjustments

## ⚙️ Installation

### Prerequisites
- Python 3.9+
- Node.js 16+
- Docker & Docker Compose
- MongoDB (or use Docker)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/ShamsRupak/HealthMate-AI.git
   cd HealthMate-AI
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Using Docker (Recommended)**
   ```bash
   docker-compose up --build
   ```

4. **Manual Setup**
   
   Backend:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
   
   Frontend:
   ```bash
   cd frontend
   npm install
   npm start
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 📂 Project Structure

```
HealthMate-AI/
├── backend/
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Core configuration
│   │   ├── models/        # Database models
│   │   ├── services/      # Business logic
│   │   └── main.py        # FastAPI app
│   ├── models/            # ML models
│   │   ├── workout_classifier.py
│   │   ├── meal_recommender.py
│   │   └── user_clustering.py
│   ├── tests/             # Backend tests
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API services
│   │   └── App.tsx        # Main app
│   ├── public/
│   └── package.json
├── docs/                  # Documentation
├── scripts/               # Utility scripts
├── docker-compose.yml
├── .github/workflows/     # CI/CD
└── README.md
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest tests/ -v --cov=app

# Frontend tests
cd frontend
npm test
npm run test:coverage
```

## 🚀 Deployment

### Using Docker Compose
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Cloud Deployment Options
- **AWS**: Use ECS/EKS with RDS and S3
- **Vercel**: Frontend deployment
- **Render**: Full-stack deployment
- **Heroku**: Quick deployment option

See [deployment guide](./docs/deployment.md) for detailed instructions.

## 📊 API Documentation

### Authentication
```http
POST /api/auth/register
POST /api/auth/login
POST /api/auth/refresh
```

### User Profile
```http
GET    /api/users/profile
PUT    /api/users/profile
DELETE /api/users/profile
```

### Workouts
```http
GET    /api/workouts/recommendations
GET    /api/workouts/plan
POST   /api/workouts/log
GET    /api/workouts/history
```

### Meals
```http
GET    /api/meals/recommendations
GET    /api/meals/plan
POST   /api/meals/log
GET    /api/meals/shopping-list
```

### AI Chat
```http
POST   /api/ai/chat
GET    /api/ai/insights
```

Full API documentation available at `/docs` when running the backend.

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT integration
- The open-source community
- All contributors and testers

## 📧 Contact

**Shams Rupak** - [@ShamsRupak](https://github.com/ShamsRupak)

Project Link: [https://github.com/ShamsRupak/HealthMate-AI](https://github.com/ShamsRupak/HealthMate-AI)

---

<p align="center">Made with ❤️ by Shams Rupak</p>
