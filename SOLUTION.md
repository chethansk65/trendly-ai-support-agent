# Solution Note

## Architecture

```
React Frontend

        │

        ▼

FastAPI Backend

        │

        ▼

TrendlyAgent

        │

        ▼

Router

 ├── Order Service
 ├── Policy Service
 ├── Business Rules
 ├── Conversation Memory
 └── Escalation Service

        │

        ▼

Groq LLM

        │

        ▼

Customer Response
```

---

# Agent Workflow

1. Receive customer message.

2. Router identifies the request type.

3. Extract Order ID when available.

4. Retrieve order information.

5. Load Trendly policy.

6. Apply business rules.

7. Escalate when necessary.

8. Build an LLM prompt using conversation history, policy, and order context.

9. Generate the final response.

10. Store conversation history.

---

# Key Design Decisions

- FastAPI chosen for lightweight REST APIs.
- React chosen for an interactive frontend.
- Groq Llama 3.1 used for fast inference on the free tier.
- Modular services improve maintainability.
- Router separates orchestration from business logic.
- Conversation memory enables multi-turn interactions.

---

# Trade-offs

Advantages

- Modular architecture
- Easy to extend
- Clear separation of responsibilities
- Lightweight deployment

Limitations

- In-memory conversation history
- Static dataset
- No authentication
- No persistent database
- Single-user conversation state

---

# Discovery Questions

Before deploying this system in production, I would ask Trendly's operations team:

1. How are customers authenticated before viewing order details?

2. Which customer requests must always be escalated to a human?

3. How often is the policy document updated?

4. Should escalation summaries integrate with an existing CRM or ticketing platform?

5. What service-level agreements (SLAs) apply to refunds, exchanges, and delayed deliveries?

---

# Future Improvements

- Database-backed conversation memory
- Authentication and authorization
- Real function calling
- CRM integration
- Admin dashboard
- Deployment on cloud infrastructure