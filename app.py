# streamlit dashboard

from pathlib import Path

import streamlit as st

from analysis.load_data import DataLoadError, load_uci_csv
from analysis.rankings import calculate_rankings
from analysis.statistics import StatisticsError, calculate_statistics


DATA_DIR = Path(__file__).parent / "data"
BUILT_IN_FILES = {
    "Math": DATA_DIR / "student-mat.csv",
    "Portuguese": DATA_DIR / "student-por.csv",
}


st.set_page_config(page_title="Student Performance Analysis", layout="wide")
st.title("Student Performance Analysis")
st.caption("Choose a UCI student dataset to explore.")

with st.sidebar:
    st.header("Data source")
    source = st.radio("Choose a file", [*BUILT_IN_FILES, "Upload CSV"])
    uploaded_file = None
    if source == "Upload CSV":
        uploaded_file = st.file_uploader(
            "Upload a UCI-format CSV", type="csv", help="Use the same columns and semicolon separator as the included files."
        )

overview_tab, charts_tab, rankings_tab = st.tabs(["Overview", "Charts", "Rankings"])

data = None
if source != "Upload CSV" or uploaded_file is not None:
    try:
        data = load_uci_csv(uploaded_file if source == "Upload CSV" else BUILT_IN_FILES[source])
    except DataLoadError as error:
        st.error(str(error))

with overview_tab:
    st.subheader("Data preview")
    if data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to see a preview.")
    else:
        st.write(f"Source: {uploaded_file.name if uploaded_file is not None else source}")
        st.dataframe(data.head(10), width="stretch")
    st.subheader("Statistics")
    if data is not None:
        try:
            results = calculate_statistics(data)
        except StatisticsError as error:
            st.error(str(error))
        else:
            average_columns = st.columns(3)
            for column, period in zip(average_columns, ("G1", "G2", "G3")):
                column.metric(f"Average {period}", f"{results[f'average_{period.lower()}']:.1f} / 20")

            result_columns = st.columns(3)
            result_columns[0].metric("Pass rate", f"{results['pass_rate']:.1f}%")
            result_columns[1].metric("Passed", results["passed"])
            result_columns[2].metric("Failed", results["failed"])
            st.caption("Passing means a final grade (G3) of 10 or higher. Grades 0–9 fail.")

with charts_tab:
    st.subheader("Charts")
    st.info("Coming soon: grade charts and filters.")

with rankings_tab:
    st.subheader("Rankings")
    if data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to see rankings.")
    else:
        try:
            rankings = calculate_rankings(data)
        except StatisticsError as error:
            st.error(str(error))
        else:
            st.caption("Ranked by final grade (G3). Equal grades share a rank. Student row is the row in the selected CSV, below the header.")
            view = st.selectbox("Show", ["Top 10", "All students"])
            st.dataframe(rankings.head(10) if view == "Top 10" else rankings,
                         hide_index=True, width="stretch")
