# AI Email Agents

A beginner-friendly multi-agent system that demonstrates how autonomous LLM-driven agents can collaborate to perform structured tasks using tools, memory, and message passing. This project showcases a minimal but production-influenced architecture suitable for extending into workflow automation, intelligent assistants, or backend orchestration.

## Overview

This project implements two primary agents — **ClassifierAgent** and **ResponseAgent** — that cooperate to process incoming emails. The system includes:

* **Task Planning**: A Supervisor agent orchestrates the pipeline.
* **Email Classification**: Categorizes an email into predefined classes.
* **Templated Response Generation**: Generates a reply using category-specific templates.
* **Tool-Based Reasoning**: Agents call Python tools for deterministic operations.
* **Inter-Agent Messaging**: Agents communicate through a shared message bus.
* **Extensibility Hooks**: Add new email categories, new agents, or external APIs.

All components are implemented with simple Python classes and can be deployed as scripts, a microservice, or integrated into a wider agent system.

## Architecture

```
               ┌──────────────────────────┐
               │      SupervisorAgent     │
               │   (Orchestrates flow)    │
               └──────────────┬───────────┘
                              │
                ┌─────────────┴──────────────┐
                ▼                            ▼
    ┌────────────────────┐        ┌────────────────────┐
    │  ClassifierAgent   │        │   ResponseAgent     │
    │ (Categorizes text) │        │ (Templates reply)   │
    └───────────┬────────┘        └───────────┬────────┘
                │                             │
                ▼                             ▼
        ┌────────────┐                ┌─────────────┐
        │  Tools.py  │                │ Templates.py │
        └────────────┘                └─────────────┘
```

## Features

* Multi-agent orchestration
* Deterministic tool usage
* Task routing via message objects
* Simple stateful memory store
* Modular architecture for scale-out

## File Structure

```
.
├── agents/
│   ├── base_agent.py
│   ├── classifier_agent.py
│   ├── response_agent.py
│   └── supervisor_agent.py
├── templates/
│   ├── billing.txt
│   ├── technical_support.txt
│   ├── general_inquiry.txt
│   └── shipping.txt
├── tools/
│   └── email_tools.py
├── main.py
└── README.md
```

## How It Works

### 1. Input email ingestion

A raw email string is sent to the SupervisorAgent.

### 2. Classification

The Supervisor forwards the email to **ClassifierAgent**, which uses an LLM (or rule-based model) to assign one of the following categories:

* Billing
* Technical Support
* General Inquiry
* Shipping

### 3. Response generation

The Supervisor then forwards the classification result and the original message to **ResponseAgent**. This agent:

* Loads a category-specific template
* Infuses details extracted from the user email
* Produces a structured, respectful reply

### 4. Output delivery

Supervisor returns the final email response to the caller.

## Example

Input email:

```
Hello, I was charged twice for my subscription this month. Can you check this?
```

Classifier output:

```
Billing
```

Generated reply (templated):

```
Thank you for contacting us. It appears there may have been a duplicate charge...
```

## Running the Project

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the script

```
python main.py
```

### 3. Optional: Switch models

You can plug in any LLM by modifying `agents/base_agent.py`. The interface expects a simple `.generate(prompt)` method.

## Extending the System

### Add a new email category

1. Create a new template file in `templates/`
2. Add category name to the classifier output list
3. Update the ResponseAgent routing logic

### Add a new agent

You can introduce agents for:

* Sentiment extraction
* Summarization
* CRM database lookup tools
* Auto-ticket creation

Just subclass `BaseAgent` and register it in the Supervisor.

## Tech Notes

* All agents use message-passing objects instead of raw strings for traceability.
* Tools are stateless and pure for reproducibility.
* Supervisor maintains system-level control flow to prevent agent loops.
* Templates are externalized for clean separation of logic and content.

## Roadmap

* Add vector search for retrieval-augmented replies
* Add evaluation harness for classification accuracy
* Web UI using FastAPI
* Deployable Docker image

## License

MIT
