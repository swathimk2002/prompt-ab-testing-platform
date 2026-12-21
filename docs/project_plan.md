# PromptOps – Project Development Plan

## Project Overview

This document tracks the development progress of PromptOps – LLM Prompt Versioning and A/B Testing Platform.

The project will be developed in phases, following the architecture finalized with the professor.

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Project Setup | Completed |
| Phase 2 | PostgreSQL Database | Completed |
| Phase 3 | FastAPI Backend | Not Started |
| Phase 4 | Groq API Integration | Not Started |
| Phase 5 | Experiment Engine | Not Started |
| Phase 6 | Evaluation and Statistical Analysis | Not Started |
| Phase 7 | Streamlit Dashboard | Not Started |
| Phase 8 | Complete Integration and Testing | Not Started |

## Phase 1 – Project Setup

Tasks:
- [x] Verify Python installation.
- [x] Verify Git installation.
- [x] Verify PostgreSQL installation.
- [x] Create project directory.
- [x] Open project in VS Code.
- [x] Create and activate virtual environment.
- [x] Create main project folders.
- [x] Create `.gitignore`.
- [x] Create initial `README.md`.
- [x] Verify `README.md`.
- [x] Create and verify `architecture.md`.
- [x] Create and verify `project_plan.md`.
- [x] Create and verify `database_design.md`.
- [x] Create and verify `testing.md`.
- [x] Initialize local Git repository.
- [x] Create GitHub repository.
- [x] Connect local repository to GitHub.
- [x] Create and push `main` and `feature-dev` branches.
- [x] Finalize and install required Python dependencies.

## Phase 2 – PostgreSQL Database

- [x] Create project database.
- [x] Establish Python database connection.
- [x] Design database tables.
- [x] Create required tables.
- [x] Verify database operations.

## Phase 3 – FastAPI Backend

- [ ] Create FastAPI application.
- [ ] Connect FastAPI to PostgreSQL.
- [ ] Implement request validation.
- [ ] Implement prompt management.
- [ ] Implement prompt version management.
- [ ] Implement experiment management.
- [ ] Create and test API endpoints.

## Phase 4 – Groq API Integration

- [ ] Configure Groq API key securely.
- [ ] Connect FastAPI with Groq.
- [ ] Generate responses.
- [ ] Handle basic API errors.
- [ ] Verify integration.

## Phase 5 – Experiment Engine

- [ ] Select two prompt versions.
- [ ] Select test inputs.
- [ ] Ensure identical test inputs for both prompts.
- [ ] Execute Prompt A and Prompt B.
- [ ] Collect and organize generated responses.
- [ ] Store experiment results in PostgreSQL.

## Phase 6 – Evaluation and Statistical Analysis

- [ ] Define research question.
- [ ] Formulate H0 and H1.
- [ ] Define evaluation metric.
- [ ] Set significance level.
- [ ] Measure response quality.
- [ ] Calculate evaluation scores.
- [ ] Perform appropriate statistical tests.
- [ ] Calculate p-values.
- [ ] Interpret statistical results.
- [ ] Store evaluation results in PostgreSQL.

## Phase 7 – Streamlit Dashboard

- [ ] Create Streamlit dashboard.
- [ ] Implement prompt creation.
- [ ] Implement prompt version management.
- [ ] Implement experiment execution.
- [ ] Display generated responses.
- [ ] Display evaluation scores.
- [ ] Display statistical analysis.
- [ ] Display comparison charts.
- [ ] Connect Streamlit with FastAPI.

## Phase 8 – Complete Integration and Testing

- [ ] Test complete application workflow.
- [ ] Verify identical test inputs.
- [ ] Verify Groq response generation.
- [ ] Verify evaluation and statistical analysis.
- [ ] Verify PostgreSQL result storage.
- [ ] Verify dashboard results.
- [ ] Complete project documentation.

## Current Project Status


**Current Phase:** Phase 3 – FastAPI Backend

**Completed:** Initial project structure, virtual environment, README, `.gitignore`, architecture documentation, project plan, database design, testing documentation, local Git repository, GitHub repository, and initial branch pushes. PostgreSQL database `promptops_db` created successfully. All seven database tables, primary keys, foreign keys, constraints, and default values created and verified. Python database connection established and tested successfully using `psycopg` and `.env`.

**Git Branch Strategy:** `main` is the stable branch. All ongoing development will take place on `feature-dev`.

**Next Objective:** Create the FastAPI application and connect it to the existing PostgreSQL database.