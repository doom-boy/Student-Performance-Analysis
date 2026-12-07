# streamlit dashboard

from pathlib import Path

import streamlit as st

from analysis.load_data import DataLoadError, load_uci_csv


DATA_DIR = Path(__file__).parent / "data"
BUILT_IN_FILES = {
    "Math": DATA_DIR / "student-mat.csv",
    "Portuguese": DATA_DIR / "student-por.csv",
}


st.set_page_config(page_title="Student Performance Analysis", layout="wide")
st.title("Student Performance Analysis")
st.caption("Choose a UCI student dataset to explore. Analysis tools are coming soon.")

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
    st.info("Coming soon: average grades and passing rates.")

with charts_tab:
    st.subheader("Charts")
    st.info("Coming soon: grade charts and filters.")

with rankings_tab:
    st.subheader("Rankings")
    st.info("Coming soon: student rankings.")
