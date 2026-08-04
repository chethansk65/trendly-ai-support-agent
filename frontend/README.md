# Trendly AI Customer Support Agent

## Overview

Trendly AI Customer Support Agent is an AI-powered support assistant developed as part of the Yellow.ai Forward Deployed Engineer (Intern) screening assignment.

The assistant helps customers by answering order-related questions, checking return eligibility, explaining Trendly policies, handling delayed orders, and escalating complex cases to a human support agent.

The application consists of a FastAPI backend and a React frontend powered by the Groq Llama 3.1 language model.

---

# Features

- Order lookup using Order ID
- Shipping status explanation
- Return eligibility checking
- Exchange eligibility support
- Policy-based question answering
- Delayed order handling
- Human escalation summary
- Multi-turn conversation memory
- Router-based request orchestration
- REST API with FastAPI
- React Chat Interface

---

# Technology Stack

## Backend

- Python
- FastAPI
- Groq API
- Llama 3.1 8B Instant

## Frontend

- React
- Vite
- Axios

---

# Project Structure

```
backend/
    app/
        agent/
        services/
        memory/
        data/
        main.py

frontend/
    src/
        components/
        services/
```

---

# Installation

## Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend URL

```
http://localhost:5173
```

---

# API Endpoint

POST

```
/chat
```

Example Request

```json
{
  "message": "Where is my order TR-4525?"
}
```

Example Response

```json
{
  "response": "Your order is delayed and qualifies for a ₹250 store credit."
}
```

---

# Sample Questions

- Where is my order TR-4525?
- Can I return TR-4530?
- What is the Trendly return policy?
- Can I exchange my shoes?
- My order is delayed.
- Where is my refund?

---

# AI Usage

The project was developed using AI-assisted tools including ChatGPT for brainstorming, debugging assistance, documentation drafting, and implementation guidance. All generated code was reviewed, integrated, modified, and tested before submission.

---

# Author

Chethan S K