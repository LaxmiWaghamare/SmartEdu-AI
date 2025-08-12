# SmartEdu AI - Educational AI Platform

A comprehensive AI-powered educational platform that provides intelligent chatbot services, AI-powered tools, and student management features for educational institutions.

## 🚀 Features

### Core Features

- **AI-Powered Chatbot**: Intelligent conversation with context memory
- **Voice-Based Interaction**: Hands-free voice commands and responses
- **Role-Based Authentication**: Student, Teacher, and Admin roles
- **AI Services Dashboard**: Notes generator, quiz generator, academic Q&A, syllabus summarizer
- **Student Services**: Notifications, admission info, marks tracking, event registration
- **Admin Panel**: User management, content management, usage statistics

### AI Services

- **Notes Generator**: Convert PDF/Docx to summarized notes
- **Quiz Generator**: Generate MCQs from uploaded content
- **Academic Q&A**: Subject-specific question answering
- **Syllabus Summarizer**: Concise syllabus summaries

### Student Services

- **Real-time Notifications**: Updates and announcements
- **Admission & Fees Inquiry**: Course details and fee structures
- **Marks & Attendance Tracking**: Performance monitoring
- **Personalized Learning**: Study recommendations and resources
- **Event Registration**: Upcoming events and registration

## 🏗️ Tech Stack

### Backend

- **Framework**: Flask (Python)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens
- **AI Integration**: OpenAI GPT-4/3.5 API
- **File Processing**: PyPDF2, python-docx
- **Voice Processing**: SpeechRecognition, pyttsx3

### Frontend

- **Framework**: React.js 18
- **Styling**: TailwindCSS
- **State Management**: React Context API
- **HTTP Client**: Axios
- **UI Components**: Headless UI, Heroicons

### DevOps

- **Version Control**: Git
- **Environment**: Docker support
- **Deployment**: Render, Railway, Heroku ready

## 📁 Project Structure

```
SmartEdu-AI/
├── backend/                 # Flask API
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models/         # Database models
│   │   ├── routes/         # API routes
│   │   ├── services/       # Business logic
│   │   ├── utils/          # Utilities
│   │   └── config.py       # Configuration
│   ├── requirements.txt
│   └── run.py
├── frontend/               # React application
│   ├── public/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/         # Page components
│   │   ├── context/       # React context
│   │   ├── services/      # API services
│   │   └── utils/         # Utilities
│   ├── package.json
│   └── tailwind.config.js
├── database/              # Database scripts
│   └── schema.sql
├── docs/                  # Documentation
├── .env.example          # Environment variables template
└── README.md
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- OpenAI API key

### Backend Setup

1. **Clone the repository**

```bash
git clone <repository-url>
cd SmartEdu-AI
```

2. **Set up Python virtual environment**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Configure environment variables**

```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Set up database**

```bash
# Create PostgreSQL database
createdb smartedu_ai

# Run migrations
flask db upgrade
```

5. **Start the backend server**

```bash
python run.py
```

### Frontend Setup

1. **Install dependencies**

```bash
cd frontend
npm install
```

2. **Configure environment variables**

```bash
cp .env.example .env
# Edit .env with your backend API URL
```

3. **Start the development server**

```bash
npm start
```

## 🔧 Environment Variables

### Backend (.env)

```env
# Flask Configuration
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Database
DATABASE_URL=postgresql://username:password@localhost:5432/smartedu_ai

# OpenAI
OPENAI_API_KEY=your-openai-api-key

# JWT
JWT_SECRET_KEY=your-jwt-secret-key
JWT_ACCESS_TOKEN_EXPIRES=3600

# File Upload
MAX_CONTENT_LENGTH=16777216
UPLOAD_FOLDER=uploads
```

### Frontend (.env)

```env
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_WS_URL=ws://localhost:5000/ws
```

## 🚀 Deployment

### Backend Deployment (Render)

1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn run:app`
5. Add environment variables in Render dashboard

### Frontend Deployment (Vercel)

1. Connect your GitHub repository to Vercel
2. Set build command: `npm run build`
3. Set output directory: `build`
4. Add environment variables in Vercel dashboard

## 📊 API Documentation

### Authentication Endpoints

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/profile` - Get user profile

### Chatbot Endpoints

- `POST /api/chat/send` - Send message to chatbot
- `GET /api/chat/history` - Get chat history
- `POST /api/chat/voice` - Voice-based interaction

### AI Services Endpoints

- `POST /api/ai/notes` - Generate notes from content
- `POST /api/ai/quiz` - Generate quiz from content
- `POST /api/ai/qa` - Academic Q&A
- `POST /api/ai/syllabus` - Summarize syllabus

### Student Services Endpoints

- `GET /api/notifications` - Get notifications
- `GET /api/events` - Get events
- `POST /api/events/register` - Register for event
- `GET /api/marks` - Get marks and attendance

### Admin Endpoints

- `GET /api/admin/users` - Get all users
- `PUT /api/admin/users/:id` - Update user
- `DELETE /api/admin/users/:id` - Delete user
- `GET /api/admin/stats` - Get usage statistics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support, email support@smartedu-ai.com or create an issue in the repository.

## 🔄 Version History

- **v1.0.0** - Initial release with core features
- **v1.1.0** - Added voice interaction and enhanced AI services
- **v1.2.0** - Added student services and admin panel
