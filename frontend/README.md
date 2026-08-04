# Trendly AI Customer Support Agent

## Overview

Trendly AI Customer Support Agent is an AI-powered customer support application developed as part of the **Yellow.ai Forward Deployed Engineer (Intern) Screening Assignment**.

The assistant helps customers by answering order-related questions, checking return eligibility, explaining Trendly policies, handling delayed orders, and escalating complex cases to a human support agent.

The application consists of a **React frontend**, a **FastAPI backend**, and **Groq Llama 3.1** for AI-powered responses.

---

## Features

- Order lookup using Order ID
- Shipping status tracking
- Return eligibility checking
- Exchange policy support
- Policy-based question answering
- Delayed order handling
- Human escalation summary
- Multi-turn conversation memory
- Router-based request orchestration
- REST API built with FastAPI
- Responsive React chat interface

---

## Technology Stack

### Backend
- Python
- FastAPI
- Groq API
- Llama 3.1 8B Instant

### Frontend
- React
- Vite
- Axios

---

## Project Structure

```text
trendly-agent/
│
├── backend/
│   ├── app/
│   │   ├── agent/
│   │   ├── data/
│   │   ├── memory/
│   │   ├── services/
│   │   ├── config.py
│   │   └── main.py
│   ├── requirements.txt
│   └── test_*.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── README.md
├── PROMPTS.md
└── SOLUTION.md
```

---

## Installation

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file inside the `backend` folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

Swagger API:

```
http://127.0.0.1:8000/docs
```

---

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend URL:

```
http://localhost:5173
```

---

## API Endpoint

### POST `/chat`

### Example Request

```json
{
  "message": "Where is my order TR-4525?"
}
```

### Example Response

```json
{
  "response": "Your order is delayed and qualifies for a ₹250 store credit."
}
```

---

## Sample Questions

- Where is my order TR-4525?
- Can I return TR-4530?
- What is the Trendly return policy?
- Can I exchange my shoes?
- My order is delayed.
- Where is my refund?
- I want to speak to a human agent.

---

## AI Usage

This project was developed using AI-assisted tools, including ChatGPT, for brainstorming, debugging assistance, documentation drafting, and implementation guidance. All generated code was reviewed, modified, integrated, and tested before submission.

---

## Future Improvements

- Persistent conversation memory
- Database integration
- User authentication
- CRM integration
- Cloud deployment
- Real-time order APIs

---

## Author

**Chethan S K**

GitHub: https://github.com/chethansk65

---

## License

This project was developed solely for the **Yellow.ai Forward Deployed Engineer (Intern) Screening Assignment**.
