# AI-Powered Backlog Prioritization Assistant

An AI-powered decision-support prototype designed to help Product Owners analyse, evaluate, and prioritize product backlog items using artificial intelligence and established prioritization techniques.

## Project Overview

Managing and prioritizing a product backlog is an important responsibility of a Product Owner. As a product evolves, the backlog can grow with features, bug fixes, improvements, and technical tasks. Evaluating these items requires considering several factors, including business value, urgency, customer impact, and development effort.

This project aims to develop an AI-powered prototype that assists Product Owners in analysing backlog requirements and generating explainable priority recommendations.

The system will use natural language processing and locally running AI models to extract relevant information from backlog items. It will then support prioritization using established methods such as RICE and Weighted Shortest Job First (WSJF).

The application is intended to support human decision-making, not replace the Product Owner.

## Project Objectives

- Investigate existing product backlog prioritization techniques.
- Analyse natural-language backlog requirements using AI.
- Extract relevant prioritization attributes such as business value, urgency, customer impact, and development effort.
- Develop an AI-assisted prioritization mechanism.
- Provide transparent explanations for priority recommendations.
- Explore semantic similarity to identify potentially duplicate requirements.
- Evaluate the prototype against established prioritization approaches.

## Key Features

### Implemented

- [x] Streamlit application setup.
- [x] Backlog dashboard.
- [x] CSV backlog import.
- [x] Manual backlog item creation.
- [x] Backlog item deletion.

### Planned

- [ ] Local AI integration using Ollama.
- [ ] AI-based requirement analysis.
- [ ] Automatic extraction of prioritization attributes.
- [ ] RICE prioritization.
- [ ] WSJF prioritization.
- [ ] Explainable AI recommendations.
- [ ] Semantic duplicate detection.
- [ ] Human review and feedback.
- [ ] Persistent storage using SQLite.
- [ ] Automated testing and evaluation.
- [ ] CSV export of prioritization results.

## Technology Stack

| Technology            | Purpose                      |
| --------------------- | ---------------------------- |
| Python                | Core programming language    |
| Streamlit             | Web application interface    |
| Pandas                | Backlog data processing      |
| Ollama                | Local AI model execution     |
| Sentence Transformers | Semantic similarity analysis |
| SQLite                | Data persistence             |
| Pytest                | Automated testing            |
| Git                   | Version control              |
| GitHub                | Source code hosting          |

All selected tools are intended to be free or open-source for local development. Model licences and dependencies will be reviewed before final deployment.

## System Architecture

The planned system consists of the following components:

1. **Backlog Management:** Import, create, and manage backlog items.
2. **AI Requirement Analysis:** Analyse requirement descriptions and extract structured attributes.
3. **Semantic Analysis:** Identify potentially similar or duplicate requirements.
4. **Prioritization Engine:** Calculate and compare priorities using RICE and WSJF.
5. **Explanation Engine:** Explain the reasoning behind recommendations.
6. **Human Review:** Allow Product Owners to accept, reject, or modify recommendations.
7. **Dashboard:** Display prioritization results and backlog insights.

## Project Structure

```text
AI_Backlog_Prioritization/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_backlog.csv
│
├── modules/
│   ├── __init__.py
│   ├── backlog.py
│   ├── ai_analysis.py
│   ├── prioritization.py
│   └── duplicate_detection.py
│
├── database/
│   └── db_manager.py
│
├── tests/
│
└── docs/
```

*Note: The structure represents the planned architecture. Some modules will be added during development.*

## Installation and Setup

### Prerequisites

- Python 3.11 or newer.
- Git.
- Windows, Linux, or macOS.
- Ollama (required when local AI integration is implemented).

### 1. Clone the repository

```bash
git clone https://github.com/msoel/ai-backlog-prioritization.git

cd ai-backlog-prioritization
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**If needed:**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
``` 

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local address displayed in the terminal, normally:

```text
http://localhost:8501
```

## AI Integration

The planned AI component will use Ollama to run a language model locally.

This approach is intended to:

- Avoid dependence on paid LLM API services.
- Reduce external data sharing.
- Support natural-language requirement analysis.
- Generate structured information for prioritization.

The model and its licence will be selected based on hardware requirements, performance, and project suitability.

## Evaluation Strategy

The prototype will be evaluated through:

- Comparison of AI-assisted recommendations with RICE and WSJF.
- Comparison of AI rankings with human assessments.
- Evaluation of requirement attribute extraction.
- Testing semantic duplicate detection.
- Assessment of explanation quality and usefulness.

Potential evaluation metrics include Spearman's rank correlation, Kendall's Tau, Precision\@K, and precision/recall for duplicate detection.

## Project Status

**Current stage:** Initial prototype development.

The application currently supports basic backlog management. AI integration, prioritization, and evaluation are planned development activities.

## Academic Context

Developed as part of the MSc Professional IT Business and Digitalization programme at HTW Berlin, Germany.

**Project:** Development of an AI Prototype for Product Owners
**Focus:** AI-Powered Backlog Prioritization

## Contribution

This is an academic project. Contributions, suggestions, and feedback are welcome.

## Licence

A licence will be selected before public distribution. Until then, all rights are reserved by the project author(s).
