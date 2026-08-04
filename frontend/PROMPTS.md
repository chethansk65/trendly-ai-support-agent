# Prompt Engineering

## System Prompt

The assistant acts as Trendly's official AI customer support assistant.

Responsibilities

- Answer only using the provided Trendly policy.
- Never invent company policies.
- Use order information whenever available.
- Explain decisions clearly.
- Escalate complex issues to a human.
- Refuse unauthorized actions.
- Never expose confidential customer information.

---

## Prompt Components

Each request combines:

- System Prompt
- Conversation History
- Router Decision
- Trendly Policy
- Order Information
- Customer Question

This ensures every response is grounded in business data.

---

## Prompt Evolution

### Version 1

- Basic prompt
- No routing
- No memory

### Version 2

- Added policy grounding
- Added order context

### Version 3

- Added conversation memory
- Added request router
- Added escalation summaries
- Improved safety instructions

---

## Safety Guardrails

- No hallucinated policies
- No fabricated discounts
- No fabricated refunds
- Policy-first responses
- Human escalation for unsupported requests