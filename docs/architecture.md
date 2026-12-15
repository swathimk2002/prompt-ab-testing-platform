# PromptOps – System Architecture

## 1. Project Overview

PromptOps is an LLM Prompt Versioning and A/B Testing Platform.

It allows developers to create and manage prompt versions, run experiments using two different prompt versions, evaluate generated responses, perform statistical analysis, and compare experiment results.

The project follows the architecture finalized with the professor.

## 2. System Components

### 2.1 Developer

The developer interacts with the application through the Streamlit dashboard.

### 2.2 Streamlit Dashboard (Frontend)

**Technology:** Streamlit

Responsibilities:
- Create prompts.
- Manage prompt versions.
- Run experiments.
- View generated responses.
- View evaluation results.
- View statistical analysis.
- View comparison charts.

Streamlit communicates with FastAPI through HTTP requests and displays the returned results.

### 2.3 FastAPI (Backend / API)

**Technology:** FastAPI

Responsibilities:
- Validate incoming requests.
- Manage prompts and experiments.
- Communicate with PostgreSQL.
- Coordinate with the Groq API.
- Coordinate experiment execution.
- Perform evaluation and statistical analysis.
- Return experiment results to Streamlit.

FastAPI acts as the central backend of the application.

### 2.4 PostgreSQL (Database)

**Technology:** PostgreSQL

Stores:
- Prompts and prompt versions.
- Experiments.
- Test inputs.
- Generated responses.
- Evaluation results and metrics.

### 2.5 Experiment and Evaluation Flow

This workflow is coordinated by FastAPI and contains three components.

#### A. Experiment Engine

Responsibilities:
- Take two prompt versions (Prompt A and Prompt B).
- Use exactly the same test inputs for both versions.
- Execute the experiment.
- Collect generated responses.
- Organize responses for comparison.

Using identical test inputs ensures a fair comparison.

#### B. Groq API (LLM Inference)

**Technology:** Groq API

Responsibilities:
- Generate responses for Prompt A.
- Generate responses for Prompt B.
- Receive the same test inputs for both versions.
- Return generated responses to FastAPI.

The Groq API key will be stored securely using an environment variable.

#### C. Evaluation and Analysis

Responsibilities:
- Measure response quality.
- Calculate evaluation scores.
- Compare Prompt A and Prompt B.
- Formulate statistical hypotheses.
- Perform appropriate statistical tests.
- Calculate p-values.
- Interpret statistical results.

Hypothesis formulation and statistical testing remain within this component.

**Hypothesis formulation:**

- Research question: What are we trying to discover by comparing Prompt A and Prompt B?
- Null Hypothesis (H0): There is no difference in performance between Prompt A and Prompt B for the selected metric.
- Alternative Hypothesis (H1): There is a difference in performance between Prompt A and Prompt B for the selected metric.
- Default significance level (alpha): 0.05.

**Statistical tests:**
- McNemar's test for paired binary outcomes.
- Paired t-test for appropriate paired numerical scores.

The appropriate test will be selected according to the evaluation data.

### 2.6 Experiment Results

FastAPI returns experiment results to the Streamlit dashboard.

The results include:
- Generated responses.
- Evaluation scores.
- Comparison of Prompt A and Prompt B.
- Statistical test results.
- P-values.
- Statistical conclusions.
- Comparison charts.

## 3. System Workflow

1. Developer creates prompts through Streamlit.
2. Developer creates and manages prompt versions.
3. Developer creates an experiment.
4. Developer selects Prompt A and Prompt B.
5. Developer selects test inputs and defines hypotheses.
6. Streamlit sends an HTTP request to FastAPI.
7. FastAPI validates the request.
8. FastAPI coordinates the Experiment Engine.
9. Experiment Engine sends identical test inputs to both prompt versions.
10. Groq generates responses for both versions.
11. Evaluation and Analysis measures response quality.
12. Statistical analysis compares the results.
13. P-values and statistical conclusions are calculated.
14. Results and metrics are stored in PostgreSQL.
15. FastAPI returns experiment results to Streamlit.
16. Streamlit displays responses, scores, statistical results and charts.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | PostgreSQL |
| LLM Provider | Groq API |
| Statistical Analysis | scipy.stats |
| HTTP Communication | Python requests |
| Version Control | Git and GitHub |
| IDE | VS Code |

## 5. Architecture Principles

- Follow the architecture.
- Use Groq as the only LLM provider.
- Use identical test inputs for both prompt versions.
- Keep backend logic inside FastAPI.
- Keep frontend and backend responsibilities separate.
- Store project data in PostgreSQL.
- Keep the implementation simple and beginner-friendly.
- Do not introduce additional architectural components or unnecessary technologies.

## 6. Project Scope

This documentation describes the finalized base-version architecture of PromptOps.

Advanced features and additional technologies are outside the current project scope.