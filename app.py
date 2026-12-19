
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json
import hashlib

from agent import build_agent

st.set_page_config(
    page_title="Agentic AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("Agentic AI Data Analyst")

st.caption(
    "Intelligent statistical analysis using "
    "Python, LangGraph and Large Language Models"
)

st.sidebar.header("Application Information")

st.sidebar.write(
    "Developed by Dr. Taiwo Adetunji Famuyiwa"
)

st.sidebar.write(
    "Ph.D. in Applied Statistics"
)

st.sidebar.info(
    "Upload a CSV dataset or use the "
    "Palmer Penguins demonstration dataset."
)

st.warning(
    "Research demonstration only. Do not upload "
    "confidential, personal or sensitive data. "
    "Dataset metadata and statistical summaries "
    "are sent to an external LLM provider."
)

# Retrieve API key securely

try:
    api_key = st.secrets["OPENAI_API_KEY"]

except Exception:
    api_key = None

# Dataset selection

source = st.radio(
    "Select dataset source",
    [
        "Use demonstration dataset",
        "Upload CSV dataset"
    ]
)

df = None

if source == "Use demonstration dataset":

    url = (
        "https://raw.githubusercontent.com/"
        "allisonhorst/palmerpenguins/main/"
        "inst/extdata/penguins.csv"
    )

    try:
        df = pd.read_csv(url)

    except Exception:
        st.error("Unable to load demonstration dataset.")

else:

    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        if uploaded_file.size > 5 * 1024 * 1024:
            st.error("Maximum file size is 5 MB.")
            st.stop()

        try:
            df = pd.read_csv(uploaded_file)

        except Exception:
            st.error("Unable to read CSV file.")
            st.stop()

if df is None:
    st.stop()

if df.empty:
    st.error("The dataset is empty.")
    st.stop()

if df.shape[1] > 30:
    st.error("Use a dataset with at most 30 columns.")
    st.stop()

if len(df) > 50000:
    st.error("Use a dataset with at most 50,000 rows.")
    st.stop()

# Dataset identifier prevents displaying old results
# for a newly uploaded dataset.

dataset_id = hashlib.sha256(
    df.to_csv(index=False).encode()
).hexdigest()

# Dataset overview

st.header("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Observations", len(df))

col2.metric("Variables", df.shape[1])

col3.metric(
    "Missing Values",
    int(df.isna().sum().sum())
)

col4.metric(
    "Duplicate Rows",
    int(df.duplicated().sum())
)

st.dataframe(
    df.head(20),
    use_container_width=True
)

# Statistical visualization

st.header("Exploratory Data Analysis")

numeric = df.select_dtypes(
    include=np.number
).replace([np.inf, -np.inf], np.nan)

if not numeric.empty:

    selected = st.selectbox(
        "Select a numerical variable",
        numeric.columns
    )

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.histplot(
        numeric[selected].dropna(),
        bins=20,
        ax=ax
    )

    ax.set_title(
        f"Distribution of {selected}"
    )

    st.pyplot(fig)

    plt.close(fig)

if numeric.shape[1] >= 2:

    fig, ax = plt.subplots(figsize=(9, 6))

    sns.heatmap(
        numeric.iloc[:, :20].corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
        ax=ax
    )

    st.pyplot(fig)

    plt.close(fig)

# AI Analysis

st.header("Ask Your AI Data Analyst")

question = st.text_area(
    "Enter your statistical question",
    placeholder=(
        "Analyze the relationship between "
        "two numerical variables."
    ),
    max_chars=1000,
    height=120
)

if st.button(
    "Run Agentic Analysis",
    type="primary"
):

    if not api_key:

        st.error(
            "The application owner has not "
            "configured the API key."
        )

    elif not question.strip():

        st.warning("Please enter a question.")

    else:

        st.session_state.pop(
            "analysis_result", None
        )

        try:

            with st.spinner(
                "Planning, executing and reviewing analysis..."
            ):

                agent = build_agent(api_key)

                result = agent.invoke({
                    "dataframe": df,
                    "question": question
                })

                st.session_state["analysis_result"] = {
                    "dataset_id": dataset_id,
                    "question": question,
                    "result": result
                }

        except Exception:

            st.error(
                "Analysis failed. Check API availability, "
                "billing and application configuration."
            )

# Display and download the saved results

saved = st.session_state.get("analysis_result")

if saved and saved["dataset_id"] == dataset_id:

    result = saved["result"]

    st.caption(
        f"Analyzed question: {saved['question']}"
    )

    if result["approved"]:

        st.success("Analysis completed and passed LLM review.")

    else:

        st.warning(
            "Analysis completed but requires further review."
        )

    with st.expander("Agent Analysis Plan"):

        st.dataframe(
            pd.DataFrame(result["plan"])
        )

    with st.expander("Computed Statistical Results"):

        st.json(result["results"])

    with st.expander("Review Agent Feedback"):

        st.write(result["feedback"])

    st.header("Statistical Analysis Report")

    st.markdown(result["report"])

    report = result["report"]

    if not result["approved"]:

        report = (
            "# WARNING: Report requires further review\n\n"
            + report
        )

    st.download_button(
        label="Download Statistical Report",
        data=report,
        file_name="statistical_report.md",
        mime="text/markdown"
    )

    st.download_button(
        label="Download Statistical Results",
        data=json.dumps(
            result["results"],
            indent=4,
            default=str
        ),
        file_name="statistical_results.json",
        mime="application/json"
    )

st.divider()

st.caption(
    "Portfolio demonstration | Python | LangGraph | "
    "OpenAI | Streamlit | Statistical Computing"
)
