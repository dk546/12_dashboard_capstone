import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re

URL = "https://raw.githubusercontent.com/marcopeix/MachineLearningModelDeploymentwithStreamlit/master/12_dashboard_capstone/data/quarterly_canada_population.csv"

df = pd.read_csv(
    URL,
    dtype={
        'Quarter': str,
        'Canada': np.int32,
        'Newfoundland and Labrador': np.int32,
        'Prince Edward Island': np.int32,
        'Nova Scotia': np.int32,
        'New Brunswick': np.int32,
        'Quebec': np.int32,
        'Ontario': np.int32,
        'Manitoba': np.int32,
        'Saskatchewan': np.int32,
        'Alberta': np.int32,
        'British Columbia': np.int32,
        'Yukon': np.int32,
        'Northwest Territories': np.int32,
        'Nunavut': np.int32
    }
)

# --- Normalize Quarter column to "Q# YYYY" so it matches the UI selections ---
def normalize_quarter(s: str) -> str:
    s = str(s).strip().replace("-", " ").replace("_", " ")
    # cases like "1991Q2"
    m = re.search(r'(?P<y>\d{4})\s*Q?(?P<q>[1-4])', s, flags=re.IGNORECASE)
    if m:
        y = int(m.group("y"))
        q = int(m.group("q"))
        return f"Q{q} {y}"
    # cases like "Q2 1991" or "1991 Q2"
    parts = s.split()
    if len(parts) == 2:
        a, b = parts
        if a.upper().startswith("Q"):
            q = int(a[1:])
            y = int(b)
        else:
            y = int(a)
            q = int(b.lstrip("Qq"))
        return f"Q{q} {y}"
    # fallback: return as-is
    return s

df["Quarter"] = df["Quarter"].map(normalize_quarter)

st.title("Population of Canada")
st.markdown("Source table can be found [here](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710000901)")

with st.expander("See full data table"):
    st.write(df)

with st.form("population-form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("Choose a starting date")
        start_quarter = st.selectbox("Quarter", options=["Q1", "Q2", "Q3", "Q4"], index=2, key="start_q")
        start_year = st.slider("Year", min_value=1991, max_value=2023, value=1991, step=1, key="start_y")

    with col2:
        st.write("Choose an end date")
        end_quarter = st.selectbox("Quarter", options=["Q1", "Q2", "Q3", "Q4"], index=0, key="end_q")
        end_year = st.slider("Year", min_value=1991, max_value=2023, value=2023, step=1, key="end_y")

    with col3:
        st.write("Choose a location")
        target = st.selectbox("Choose a location", options=df.columns[1:], index=0)

    submit_btn = st.form_submit_button("Analyze", type="primary")

start_date = f"{start_quarter} {start_year}"
end_date = f"{end_quarter} {end_year}"

# Robust numeric ordering for "Q# YYYY"
def qnum(s: str) -> float:
    q, y = s.split()  # "Q2 1991"
    return int(y) + (int(q[1]) - 1) / 4.0

def end_before_start(a: str, b: str) -> bool:
    return qnum(a) > qnum(b)

def display_dashboard(start_date: str, end_date: str, target: str):
    # Defensive existence check
    start_idx_list = df.index[df['Quarter'] == start_date].tolist()
    end_idx_list = df.index[df['Quarter'] == end_date].tolist()
    if not start_idx_list or not end_idx_list:
        st.error("Selected dates not found in data.")
        return

    start_idx, end_idx = start_idx_list[0], end_idx_list[0]
    if start_idx > end_idx:
        st.error("Start date must come before end date.")
        return

    filtered_df = df.iloc[start_idx: end_idx + 1]

    tab1, tab2 = st.tabs(["Population change", "Compare"])

    with tab1:
        st.subheader(f"Population change from {start_date} to {end_date}")
        col1, col2 = st.columns(2)

        with col1:
            initial = df.loc[df['Quarter'] == start_date, target].item()
            final = df.loc[df['Quarter'] == end_date, target].item()
            percentage_diff = round((final - initial) / initial * 100, 2)
            st.metric(start_date, value=int(initial))
            st.metric(end_date, value=int(final), delta=f"{percentage_diff}%")

        with col2:
            fig, ax = plt.subplots()
            ax.plot(filtered_df['Quarter'], filtered_df[target])
            ax.set_xlabel('Time')
            ax.set_ylabel('Population')
            ax.set_xticks([filtered_df['Quarter'].iloc[0], filtered_df['Quarter'].iloc[-1]])
            fig.autofmt_xdate()
            st.pyplot(fig)

    with tab2:
        st.subheader('Compare with other locations')
        all_targets = st.multiselect(
            "Choose other locations",
            options=df.columns[1:],
            default=[target]
        )
        fig, ax = plt.subplots()
        for each in all_targets:
            ax.plot(filtered_df['Quarter'], filtered_df[each], label=each)
        ax.set_xlabel('Time')
        ax.set_ylabel('Population')
        ax.set_xticks([filtered_df['Quarter'].iloc[0], filtered_df['Quarter'].iloc[-1]])
        ax.legend()
        fig.autofmt_xdate()
        st.pyplot(fig)

# Only run after button click (optional; comment out if you want live updates)
if submit_btn:
    valid_quarters = set(df['Quarter'])
    if start_date not in valid_quarters or end_date not in valid_quarters:
        st.error("No data available. Check your quarter and year selection.")
    elif end_before_start(start_date, end_date):
        st.error("Dates don't work. Start date must come before end date.")
    else:
        display_dashboard(start_date, end_date, target)



    