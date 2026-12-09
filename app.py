# streamlit dashboard

from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

from analysis.charts import make_average_chart, make_comparison_chart, make_distribution_chart
from analysis.compare import GROUP_FIELDS, compare_groups
from analysis.filters import FilterError, STUDY_TIME_OPTIONS, apply_filters
from analysis.load_data import DataLoadError, load_uci_csv
from analysis.rankings import calculate_rankings
from analysis.statistics import StatisticsError, calculate_statistics


DATA_DIR = Path(__file__).parent / "data"

FILTER_KEYS = ("filter_school", "filter_result", "filter_study", "filter_absences",
               "filter_failures", "filter_support", "filter_change")


def clear_filters():
    for key in FILTER_KEYS:
        st.session_state.pop(key, None)


BUILT_IN_FILES = {
    "Math": DATA_DIR / "student-mat.csv",
    "Portuguese": DATA_DIR / "student-por.csv",
}


st.set_page_config(page_title="Student Performance Analysis", layout="wide")
st.title("Student Performance Analysis")
st.caption("G1 and G2 are earlier period grades; G3 is the final grade. All are out of 20.")
st.caption("Data: [Cortez, P. (2008), Student Performance, UCI](https://archive.ics.uci.edu/dataset/320/student-performance) (CC BY 4.0). Comparisons show patterns, not causes.")

with st.sidebar:
    st.header("Data source")
    source = st.radio("Choose a file", [*BUILT_IN_FILES, "Upload CSV"])
    uploaded_file = None
    if source == "Upload CSV":
        uploaded_file = st.file_uploader(
            "Upload a UCI-format CSV", type="csv",
            help="Use the same columns and semicolon separator as the included files."
        )


data = None
if source != "Upload CSV" or uploaded_file is not None:
    try:
        data = load_uci_csv(uploaded_file if source == "Upload CSV" else BUILT_IN_FILES[source])
    except DataLoadError as error:
        st.error(str(error))

active_data = data
if data is not None:
    with st.sidebar:
        st.header("Filters")
        st.button("Clear filters", on_click=clear_filters)
        school = st.selectbox("School", ["All", *sorted(data["school"].dropna().astype(str).unique())], key="filter_school")
        final_result = st.selectbox("Final result", ["All", "Passed", "Failed"], key="filter_result")
        study_time_label = st.selectbox("Weekly study time", list(STUDY_TIME_OPTIONS), key="filter_study")
        absence_values = pd.to_numeric(data["absences"], errors="coerce")
        max_absences = max(1, int(absence_values.max())) if absence_values.notna().any() else 1
        absences = st.slider("Absences", 0, max_absences, (0, max_absences), key="filter_absences")
        past_failures = st.selectbox("Past class failures", ["All", "No past failures", "One or more"], key="filter_failures")
        school_support = st.selectbox("Extra school support", ["All", "Yes", "No"], key="filter_support")
        grade_change = st.selectbox("Grade change (G1 to G3)", ["All", "Improved", "No change", "Declined"], key="filter_change")

    try:
        active_data = apply_filters(
            data,
            school=school,
            final_result=final_result,
            study_time=STUDY_TIME_OPTIONS[study_time_label],
            absences=absences,
            past_failures=past_failures,
            school_support=school_support,
            grade_change=grade_change,
        )
    except (FilterError, StatisticsError) as error:
        st.error(str(error))
        active_data = None
    else:
        st.caption(f"Showing {len(active_data)} of {len(data)} student rows")






overview_tab, charts_tab, rankings_tab, compare_tab = st.tabs(["Overview", "Charts", "Rankings", "Compare"])
no_match_message = "No students match these filters. Try widening a filter."


#stats

with overview_tab:
    st.subheader("Data preview")
    if active_data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to see a preview.")
    elif active_data.empty:
        st.info(no_match_message)
    else:
        st.write(f"Source: {uploaded_file.name if uploaded_file is not None else source}")
        st.dataframe(active_data.head(10), width="stretch")
    st.subheader("Statistics")
    if active_data is not None and not active_data.empty:
        try:
            results = calculate_statistics(active_data)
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
            st.caption("Passing means a final grade (G3) of 10 or higher. Grades 0-9 fail.")



#for charts


with charts_tab:
    st.subheader("Charts")
    if active_data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to see charts.")
    elif active_data.empty:
        st.info(no_match_message)
    
    else:
        chart_choice = st.selectbox("Chart", ["Average grades by period", "Final grade distribution"])
        try:
            figure = (make_average_chart(active_data) if chart_choice == "Average grades by period"
                      else make_distribution_chart(active_data))
        except StatisticsError as error:
            st.error(str(error))
        else:
            st.pyplot(figure)
            plt.close(figure)








# ranking tab??


with rankings_tab:
    st.subheader("Rankings")
    if active_data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to see rankings.")
    elif active_data.empty:
        st.info(no_match_message)
    else:
        try:
            rankings = calculate_rankings(active_data)
        except StatisticsError as error:
            st.error(str(error))
        else:
            st.caption("Ranked by final grade (G3). Equal grades share a rank. Student row is the row in the selected CSV, below the header.")
            view = st.selectbox("Show", ["Top 10", "All students"])
            st.dataframe(rankings.head(10) if view == "Top 10" else rankings,
                         hide_index=True, width="stretch")




# comparing


with compare_tab:
    st.subheader("Compare groups")
    if active_data is None:
        st.info("Choose a built-in file or upload a UCI-format CSV to compare groups.")
    elif active_data.empty:
        st.info(no_match_message)
    else:
        group_name = st.selectbox("Group by", list(GROUP_FIELDS))
        summary = compare_groups(active_data, group_name)
        st.caption("Each row shows its student count, average final grade, and percentage with G3 of 10 or higher.")
        st.dataframe(summary, hide_index=True, width="stretch")
        metric = st.selectbox("Compare", ["Average G3", "Pass rate"])
        figure = make_comparison_chart(summary, metric)
        st.pyplot(figure)
        plt.close(figure)



