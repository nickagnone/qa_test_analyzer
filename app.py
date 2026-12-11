from pathlib import Path
import sys

import streamlit as st
import pandas as pd


# Add test-data directory to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "test-data"))


# Imports
from testlink_data import get_test_results
from defect_data import defect_data
from main import calculate_metrics


st.set_page_config(layout="wide")

st.title("QA Test Case Explorer")

st.write("Welcome to our QA Test Case Explorer.")
st.write("Explore test cases, execution results, and test steps.")


# Test Execution Summary
st.subheader("Test Execution Summary")

test_results = get_test_results()
metrics = calculate_metrics(test_results)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Passed", metrics["passed_count"])

with col2:
    st.metric("Failed", metrics["failed_count"])

with col3:
    st.metric("Skipped", metrics["skipped_count"])


col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Unknown", metrics["unknown_count"])

with col5:
    st.metric("Pass Rate", metrics["pass_rate"])

with col6:
    st.metric("Fail Rate", metrics["fail_rate"])


# Test Case Overview
st.subheader("Test Case Overview")

overview_data = []

for test in test_results:

    test_name = test["name"]

    if len(test_name) > 70:
        test_name = test_name[:70] + "..."

    overview_data.append(
        {
            "ID": test["id"],
            "Test Case": test_name,
            "Module": test["module"],
            "Priority": test["priority"],
            "Severity": test["severity"],
            "Status": test["status"],
            "Duration": test["duration"]
        }
    )


def highlight_status(status):
    colors = {
        "PASS": "background-color: #90EE90; color: #000000",
        "FAIL": "background-color: #FF7F7F; color: #000000",
        "SKIP": "background-color: #FFFF99; color: #000000",
        "BLOCKED": "background-color: #D3D3D3; color: #000000"
    }

    return colors.get(status, "")


overview_df = pd.DataFrame(overview_data)

styled_df = overview_df.style.map(
    highlight_status,
    subset=["Status"]
)

st.dataframe(
    styled_df,
    column_config={
        "Test Case": st.column_config.TextColumn(
            "Test Case",
            width=400
        )
    },
    use_container_width=True,
    hide_index=True
)


# Defect Overview
defect_overview_data = [
    {
        "Defect ID": defect_test["defect-id"],
        "Defect Name": defect_test["name"],
        "Associated Test Case": defect_test["associated_tc"],
        "Severity": defect_test["severity"],
        "Assignee": defect_test["assignee"],
        "Status": defect_test["status"]
    }
    for defect_test in defect_data
]


st.subheader("Defect Overview")


def highlight_defect_status(status):
    colors = {
        "Closed": "background-color: #90EE90; color: #000000",
        "Active": "background-color: #FF7F7F; color: #000000",
        "Blocked": "background-color: #D3D3D3; color: #000000"
    }

    return colors.get(status, "")


defect_df = pd.DataFrame(defect_overview_data)

styled_defect_df = defect_df.style.map(
    highlight_defect_status,
    subset=["Status"]
)

st.dataframe(
    styled_defect_df,
    use_container_width=True,
    hide_index=True
)
