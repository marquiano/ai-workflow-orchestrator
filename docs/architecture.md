# Architecture

```text
Incoming Business Event
        ↓
n8n Webhook
        ↓
FastAPI AI Classification Service
        ↓
OpenAI LLM Decision Layer
        ↓
Structured JSON Output
        ↓
n8n Conditional Routing
        ↓
Escalation / Standard Queue / Follow-up Action
```

## Components

### n8n Workflow
Receives the business event, calls the AI service, evaluates the returned priority, and routes the workflow.

### FastAPI Classification Service
Encapsulates the LLM logic and returns structured JSON for downstream automation.

### LLM Decision Layer
Classifies input text by category, priority, summary, recommended action, and confidence score.

### Routing Layer
Uses AI output to decide whether the event should be escalated or placed in a standard queue.
