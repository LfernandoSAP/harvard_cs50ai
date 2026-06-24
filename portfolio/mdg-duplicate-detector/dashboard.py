"""
Streamlit dashboard for the MDG Duplicate Detector.

Simulates the screen a data steward might use to review likely duplicate
Business Partner records before creating a Cleansing Case in SAP MDG -
every flagged pair shows exactly which fields drove the score, instead of
a single opaque number.

Run with:
    pip install -r requirements.txt
    streamlit run dashboard.py
"""

import csv
import io

import pandas as pd
import streamlit as st

from detector import THRESHOLD, duplicate_score, find_duplicates, full_name, pair_features

st.set_page_config(page_title="MDG Duplicate Detector", page_icon="🔎", layout="wide")

st.title("🔎 MDG Duplicate Detector")
st.caption(
    "Explainable duplicate detection for SAP MDG Business Partner master "
    "data — inspired by a real duplicate pair found in SAP's MDG100 "
    "training system."
)

with st.sidebar:
    st.header("Settings")
    threshold = st.slider(
        "Duplicate score threshold", min_value=0.5, max_value=1.0,
        value=THRESHOLD, step=0.01,
    )
    uploaded = st.file_uploader(
        "Upload a Business Partner CSV (optional)", type="csv"
    )
    st.caption(
        "Expected columns: id, title, first_name, last_name, sex, street, "
        "postal_code, city, country, region, phone, email"
    )

if uploaded is not None:
    text = io.StringIO(uploaded.getvalue().decode("utf-8"))
    records = list(csv.DictReader(text))
    source_label = uploaded.name
else:
    with open("data/business_partners.csv", newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    source_label = "data/business_partners.csv (bundled sample)"

st.subheader("Master Data")
st.caption(f"Source: {source_label} — {len(records)} records loaded")
st.dataframe(pd.DataFrame(records), use_container_width=True, hide_index=True)

st.subheader("Likely Duplicates")
candidates = find_duplicates(records, threshold)

if not candidates:
    st.success("No likely duplicates found at this threshold.")
else:
    st.warning(f"Found {len(candidates)} likely duplicate pair(s).")

    summary_rows = [
        {
            "Record A": f"{a['id']} — {full_name(a)}",
            "Record B": f"{b['id']} — {full_name(b)}",
            "Score": round(score, 2),
            "Needs Review": "⚠️" if (
                features["sex_conflict"] or features["title_conflict"]
            ) else "",
        }
        for a, b, features, score in candidates
    ]
    st.dataframe(
        pd.DataFrame(summary_rows).sort_values("Score", ascending=False),
        use_container_width=True, hide_index=True,
    )

    st.subheader("Details")
    for a, b, features, score in sorted(candidates, key=lambda c: -c[3]):
        with st.expander(
            f"{a['id']} ({full_name(a)})  vs  {b['id']} ({full_name(b)}) "
            f"— score {score:.2f}"
        ):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**{a['id']} — {full_name(a)}**")
                st.json(a)
            with col2:
                st.markdown(f"**{b['id']} — {full_name(b)}**")
                st.json(b)

            st.markdown("**Why this pair was flagged:**")
            st.metric("Name similarity", f"{features['name_sim']:.2f}")
            st.metric("Street similarity", f"{features['street_sim']:.2f}")
            st.write(
                f"- City match: {'✅' if features['city_match'] else '❌'}"
            )
            st.write(
                f"- Postal code match: "
                f"{'✅' if features['postal_match'] else '❌'}"
            )
            if features["corroborated"]:
                st.write("- ✅ Corroborated by matching phone/email")
            if features["sex_conflict"] or features["title_conflict"]:
                st.error(
                    "⚠️ Conflicting sex/title fields — review manually "
                    "before merging (possible data entry error in one "
                    "record)."
                )
