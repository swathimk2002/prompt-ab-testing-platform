# PromptOps – Testing Plan

## 1. Purpose

This document describes the basic testing approach for PromptOps.

Testing will help verify that the application works correctly and that its main components communicate as expected.

## 2. Testing Areas

### 2.1 PostgreSQL Database Testing

- Verify that the project database can be accessed.
- Verify that required tables are created.
- Verify that records can be inserted and retrieved.
- Verify relationships between related records.

### 2.2 FastAPI Backend Testing

- Verify that the FastAPI application starts correctly.
- Verify that API endpoints return expected responses.
- Verify request validation.
- Verify prompt, prompt version and experiment operations.
- Verify database communication.

### 2.3 Groq API Integration Testing

- Verify that FastAPI can communicate with Groq.
- Verify that Groq generates responses.
- Verify basic API error handling.
- Confirm that the API key is not hardcoded in the source code.

### 2.4 Experiment Engine Testing

- Verify that Prompt A and Prompt B are selected correctly.
- Verify that both prompts receive exactly the same test inputs.
- Verify that generated responses are collected and stored correctly.

### 2.5 Evaluation and Statistical Analysis Testing

- Verify that evaluation scores are calculated.
- Verify that the appropriate statistical test is selected.
- Verify p-value calculation.
- Verify interpretation using the significance level.
- Verify that conclusions follow the statistical results.

### 2.6 Streamlit Dashboard Testing

- Verify that the dashboard starts correctly.
- Verify prompt and prompt version management.
- Verify experiment execution through the dashboard.
- Verify that generated responses and evaluation results are displayed.
- Verify that statistical results and charts are displayed correctly.
- Verify communication with FastAPI.

## 3. End-to-End Testing

Test the complete application workflow:

1. Create a prompt.
2. Create different versions of the prompt.
3. Create an A/B testing experiment.
4. Select Prompt A and Prompt B.
5. Use the same test inputs for both prompts.
6. Generate responses using Groq.
7. Evaluate the generated responses.
8. Perform statistical analysis.
9. Store the results in PostgreSQL.
10. View the experiment results in the Streamlit dashboard.

## 4. Testing Principles

- Test each component before testing the complete application.
- Verify that the same test inputs are used for both prompt versions.
- Check that results are stored correctly.
- Use simple and understandable test cases.
- Fix errors before moving to the next development phase.

## 5. Scope

This testing plan covers the base version of PromptOps.

Tests will be implemented and executed during the relevant development phases.