
# Agentic AI Data Analyst

An intelligent statistical analysis assistant that
integrates large language models, LangGraph,
statistical computing and automated report generation.

## Author

Dr. Taiwo Adetunji Famuyiwa
Ph.D. in Applied Statistics

## Business Problem

Organizations require efficient and reliable methods
for transforming raw datasets into actionable
statistical insights.

This project develops an AI-powered analytical
assistant capable of selecting statistical tools,
executing analyses and generating interpretable reports.

## Key Features

- Automated dataset inspection
- Missing value analysis
- Descriptive statistics
- IQR-based outlier detection
- Pearson correlation analysis
- Welch's independent samples t-test
- Chi-square tests of independence
- Statistical confidence intervals
- LLM-driven analytical planning
- LangGraph workflow orchestration
- Reflection and report revision
- Automated visualizations
- Downloadable statistical reports
- Interactive Streamlit application

## Agent Architecture

```mermaid
flowchart TD
    A[Start] --> B[Dataset Inspection]
    B --> C[LLM Planning]
    C --> D[Statistical Tool Execution]
    D --> E[Report Generation]
    E --> F[Reflection and Review]
    F -->|Revision required| E
    F -->|Approved or revision limit reached| G[Final Report]
