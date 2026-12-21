# AI Incident Investigator

## Overview

AI Incident Investigator is a Python application designed to reduce
the time engineers spend investigating production incidents.

The system aims to collect operational evidence, identify potential
root causes, and generate evidence-based incident reports using
Large Language Models (LLMs).

## Project Goals

- Normalize operational events from multiple providers.
- Retrieve relevant logs, metrics, and deployment information.
- Generate evidence-based root cause hypotheses.
- Minimize hallucinations through deterministic validation.
- Evaluate diagnostic accuracy, latency, and inference costs.
- Maintain read-only access to infrastructure.

## Current Features

- Incident registration and history management.
- JSON parsing and runtime validation.
- Structured incident representation using Python dataclasses.
- Automated testing for valid and malformed inputs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.15 | Application runtime |
| uv | Dependency and environment management |
| pytest | Automated testing |
| Ruff | Linting and formatting |

## Getting Started

### Prerequisites

- Python 3.15 or later
- uv
- Git

### Installation

Clone the repository and navigate to its root directory.

Install dependencies:

```bash
uv sync
```

### Running Tests

```bash
uv run pytest -v
```

### Linting and Formatting

```bash
uv run ruff check .
uv run ruff format .
```

## Project Structure

| Directory | Responsibility |
|---|---|
| src/ | Core application logic |
| tests/ | Automated tests |
| docs/ | Technical documentation and development progress |
| labs/ | Experimental implementations |
| casefiles/ | Synthetic incident datasets |
| evals/ | AI evaluation pipelines |
| service/ | Future API implementation |

## Development Status

Early development.

The current implementation focuses on deterministic incident
processing and validation. LLM integration, retrieval, agent
orchestration, and evaluation pipelines are planned for future
iterations.