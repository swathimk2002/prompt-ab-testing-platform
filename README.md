# PromptOps – LLM Prompt Versioning and A/B Testing Platform

## 1. Project Overview

PromptOps is a simple platform for managing prompt versions and comparing their performance using A/B testing.

The platform allows developers to:
- Create and manage prompts.
- Maintain different versions of prompts.
- Select two prompt versions for an experiment.
- Test both versions using the same test inputs.
- Generate responses using the Groq API.
- Evaluate and compare the responses.
- Perform statistical analysis to understand whether the observed difference is statistically significant.
- View experiment results through a Streamlit dashboard.

## 2. Project Objectives

The main objectives are:

1. Organize and manage prompt versions.
2. Compare two prompt versions fairly using identical test inputs.
3. Measure and compare their performance.
4. Apply statistical tests to interpret experimental results.
5. Present results through a simple dashboard.

## 3. Technology Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Database:** PostgreSQL
- **LLM Provider:** Groq API
- **Statistical Analysis:** SciPy
- **HTTP Communication:** Requests
- **Version Control:** Git and GitHub

## 4. Architecture Overview

The project follows a frontend-backend-database architecture.

1. **Streamlit Dashboard:** Provides the user interface for prompt management, experiment execution, and result visualization.
2. **FastAPI Backend:** Handles requests, manages application logic, coordinates experiments, and performs evaluation.
3. **PostgreSQL:** Stores prompts, versions, experiments, test inputs, results, and metrics.
4. **Experiment Engine:** Executes two selected prompt versions using the same test inputs.
5. **Groq API:** Generates responses for both prompt versions.
6. **Evaluation and Analysis:** Evaluates responses, compares results, and performs statistical testing.

## 5. Experiment Hypothesis

Each experiment will define:

- **Null Hypothesis (H0):** There is no difference in performance between the two prompt versions for the selected metric.
- **Alternative Hypothesis (H1):** There is a difference in performance between the two prompt versions for the selected metric.

The default significance level is 0.05.

Statistical tests will be selected according to the type of evaluation data.

## 6. Project Scope

This project focuses on building a simple, functional prompt versioning and A/B testing platform.

The implementation will follow the finalized project architecture without introducing unnecessary advanced components.

## 7. Project Status

Currently in Phase 1: Project setup and environment preparation.