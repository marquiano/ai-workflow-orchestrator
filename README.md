# AI Workflow Orchestrator

## Overview

AI Workflow Orchestrator is an AI-powered automation project that integrates n8n, FastAPI, OpenAI, and REST APIs to classify incoming business events and route workflows automatically.

This project demonstrates how LLMs can be used as decision layers inside operational workflows.

## Problem

Business workflows are often fragmented, manual, and dependent on human triage. Incoming tickets, messages, requests, and events may require classification, prioritization, and routing before action can be taken.

Manual triage is slow, inconsistent, and difficult to scale.

## Solution

This project implements a workflow orchestration system that:

1. Receives an incoming event through an n8n webhook
2. Sends the event to a FastAPI classification service
3. Uses an LLM to classify the event
4. Returns structured JSON
5. Routes the workflow based on AI-generated priority
6. Sends the result back through the webhook response

## Architecture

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

## Tech Stack

- n8n
- Python
- FastAPI
- LangChain
- OpenAI API
- REST APIs
- Webhooks
- Pytest

## Key Features

- Event-driven workflow automation
- AI-based classification
- Priority detection
- Structured JSON output
- Conditional routing
- API-first architecture
- Cost estimation
- n8n workflow template included

## Repository Structure

```text
ai-workflow-orchestrator/
├── api/
├── workflows/
├── docs/
├── examples/
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How to Run the API

```bash
git clone https://github.com/YOUR-USERNAME/ai-workflow-orchestrator.git
cd ai-workflow-orchestrator
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example API Request

```http
POST /classify
```

```json
{
  "text": "Our production payment integration is down and customers cannot complete purchases. The executive team is asking for an urgent update."
}
```

## How to Use the n8n Workflow

1. Open n8n
2. Go to Workflows
3. Click Import from file
4. Select `workflows/ai_workflow_orchestrator.json`
5. Make sure the FastAPI service is running
6. Test the workflow

## Business Impact

- Reduces manual triage effort
- Improves response time for urgent events
- Standardizes classification logic
- Routes business events automatically
- Scales decision-making across systems

## Future Improvements

- Add Slack or email notifications
- Add Google Sheets logging
- Add database persistence
- Add authentication
- Add retry and timeout logic
- Add Docker support
- Add monitoring dashboard
