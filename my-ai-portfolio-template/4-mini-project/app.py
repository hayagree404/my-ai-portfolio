import pandas as pd
import streamlit as st
import altair as alt
from pathlib import Path

DATA_FILE = Path(__file__).parent / "insurance_claims_synthetic.csv"

# DATA_FILE = "insurance_claims_synthetic.csv"




@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    data["incident_date"] = pd.to_datetime(data["incident_date"])
    data["filed_date"] = pd.to_datetime(data["filed_date"])
    data["filing_delay_days"] = (data["filed_date"] - data["incident_date"]).dt.days
    data["document_count"] = data["documents"].fillna("").apply(
        lambda value: len([item for item in value.split(";") if item])
    )
    return data


data = load_data()

st.set_page_config(
    page_title="Insurance Claims Dashboard",
    page_icon="",
    layout="wide",
)

st.title("Insurance Claims Dashboard")
st.caption("Explore synthetic insurance claim activity, amounts, timing, and documents.")

st.sidebar.header("Filters")

policy_types = sorted(data["policy_type"].dropna().unique())
selected_policies = st.sidebar.multiselect(
    "Policy type",
    policy_types,
    default=policy_types,
)

min_amount = int(data["claim_amount"].min())
max_amount = int(data["claim_amount"].max())
selected_amount = st.sidebar.slider(
    "Claim amount",
    min_amount,
    max_amount,
    (min_amount, max_amount),
    step=1000,
    format="%,d",
)

min_date = data["incident_date"].min().date()
max_date = data["incident_date"].max().date()
selected_date = st.sidebar.date_input(
    "Incident date",
    (min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if not selected_policies:
    st.info("Select at least one policy type to view claims.")
    st.stop()

if len(selected_date) != 2:
    st.info("Select both a start and end incident date.")
    st.stop()

start_date, end_date = selected_date

filtered = data[
    data["policy_type"].isin(selected_policies)
    & data["claim_amount"].between(selected_amount[0], selected_amount[1])
    & data["incident_date"].dt.date.between(start_date, end_date)
].copy()

if filtered.empty:
    st.warning("No claims match the selected filters.")
    st.stop()

total_claims = len(filtered)
total_amount = int(filtered["claim_amount"].sum())
average_amount = int(filtered["claim_amount"].mean())
average_delay = round(filtered["filing_delay_days"].mean(), 1)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Claims", f"{total_claims:,}")
col2.metric("Total claim amount", f"{total_amount:,}")
col3.metric("Average claim amount", f"{average_amount:,}")
col4.metric("Avg. filing delay", f"{average_delay} days")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Claims by policy type")
    policy_summary = (
        filtered.groupby("policy_type", as_index=False)
        .agg(claim_count=("claim_id", "count"), total_amount=("claim_amount", "sum"))
    )
    policy_chart = (
        alt.Chart(policy_summary)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("policy_type:N", title="Policy type"),
            y=alt.Y("claim_count:Q", title="Number of claims"),
            color=alt.Color("policy_type:N", legend=None),
            tooltip=[
                alt.Tooltip("policy_type:N"),
                alt.Tooltip("claim_count:Q", title="Claims"),
                alt.Tooltip("total_amount:Q", title="Total amount", format=",.0f"),
            ],
        )
    )
    st.altair_chart(policy_chart, use_container_width=True)

with right:
    st.subheader("Claim amount distribution")
    amount_chart = (
        alt.Chart(filtered)
        .mark_bar(opacity=0.8)
        .encode(
            x=alt.X("claim_amount:Q", bin=alt.Bin(maxbins=20), title="Claim amount"),
            y=alt.Y("count():Q", title="Number of claims"),
            tooltip=[
                alt.Tooltip("claim_amount:Q", bin=alt.Bin(maxbins=20), title="Amount range"),
                alt.Tooltip("count():Q", title="Claims"),
            ],
        )
    )
    st.altair_chart(amount_chart, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Claims over time")
    timeline = (
        filtered.assign(month=filtered["incident_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(claim_count=("claim_id", "count"), claim_amount=("claim_amount", "sum"))
    )
    timeline_chart = (
        alt.Chart(timeline)
        .mark_line(point=True)
        .encode(
            x=alt.X("month:N", title="Incident month"),
            y=alt.Y("claim_count:Q", title="Number of claims"),
            tooltip=[
                alt.Tooltip("month:N", title="Month"),
                alt.Tooltip("claim_count:Q", title="Claims"),
                alt.Tooltip("claim_amount:Q", title="Total amount", format=",.0f"),
            ],
        )
    )
    st.altair_chart(timeline_chart, use_container_width=True)

with right:
    st.subheader("Filing delay")
    delay_chart = (
        alt.Chart(filtered)
        .mark_boxplot(extent="min-max")
        .encode(
            x=alt.X("policy_type:N", title="Policy type"),
            y=alt.Y("filing_delay_days:Q", title="Days"),
            color=alt.Color("policy_type:N", legend=None),
        )
    )
    st.altair_chart(delay_chart, use_container_width=True)

st.divider()

st.subheader("Claim explorer")

search = st.text_input("Search claim ID or description", placeholder="e.g. flood, CLM00001")
table = filtered.copy()
if search:
    needle = search.lower()
    table = table[
        table["claim_id"].str.lower().str.contains(needle, na=False)
        | table["description"].str.lower().str.contains(needle, na=False)
    ]

display_columns = [
    "claim_id",
    "policy_type",
    "claim_amount",
    "incident_date",
    "filed_date",
    "filing_delay_days",
    "document_count",
]
st.dataframe(
    table.sort_values("incident_date", ascending=False)[display_columns],
    use_container_width=True,
    hide_index=True,
    column_config={
        "claim_id": "Claim ID",
        "policy_type": "Policy type",
        "claim_amount": st.column_config.NumberColumn("Claim amount", format="%,d"),
        "incident_date": st.column_config.DateColumn("Incident date", format="YYYY-MM-DD"),
        "filed_date": st.column_config.DateColumn("Filed date", format="YYYY-MM-DD"),
        "filing_delay_days": "Filing delay (days)",
        "document_count": "Documents",
    },
)

if not table.empty:
    st.subheader("Claim details")
    claim_id = st.selectbox(
        "Select a claim",
        options=table["claim_id"].tolist(),
    )
    claim = table.loc[table["claim_id"] == claim_id].iloc[0]

    detail1, detail2 = st.columns(2)
    with detail1:
        st.write("**Policy type:**", claim["policy_type"])
        st.write("**Claim amount:**", f"{claim['claim_amount']:,.0f}")
        st.write("**Incident date:**", claim["incident_date"].strftime("%Y-%m-%d"))
    with detail2:
        st.write("**Filed date:**", claim["filed_date"].strftime("%Y-%m-%d"))
        st.write("**Filing delay:**", f"{claim['filing_delay_days']} days")
        st.write("**Document count:**", claim["document_count"])

    st.write("**Description:**")
    st.write(claim["description"])
    st.write("**Documents:**")
    st.write(claim["documents"].replace(";", ", "))
