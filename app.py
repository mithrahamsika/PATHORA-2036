

import streamlit as st
import pandas as pd
from datetime import datetime

from database import get_all_patients, get_all_barriers


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PATHORA | TRACE-Care",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F8FA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #176B68;
    margin-bottom: 0px;
}

.subtitle {
    color: #657786;
    font-size: 15px;
    margin-top: 5px;
}

.section-title {
    color: #176B68;
    font-size: 22px;
    font-weight: 700;
    margin-top: 15px;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E4ECEF;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.04);
    min-height: 125px;
}

.metric-label {
    color: #657786;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #176B68;
    font-size: 31px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-icon {
    font-size: 22px;
}

.insight-card {
    background-color: #EAF5F3;
    border-left: 5px solid #269B91;
    padding: 18px;
    border-radius: 10px;
    color: #234B49;
}

.alert-card {
    background-color: #FFF5E8;
    border-left: 5px solid #E6A23C;
    padding: 16px;
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border: 1px solid #E4ECEF;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# RETRIEVE DATABASE RECORDS
# --------------------------------------------------

patients = get_all_patients()
barriers = get_all_barriers()

patients = patients or []
barriers = barriers or []


# --------------------------------------------------
# CALCULATE PATIENT METRICS
# --------------------------------------------------

total_patients = len(patients)

completed_followups = sum(
    1 for p in patients if p[6] == "Completed"
)

pending_followups = total_patients - completed_followups

completion_rate = (
    completed_followups / total_patients
    if total_patients else 0
)

total_barriers = len(barriers)


# --------------------------------------------------
# CALCULATE INTERVENTION METRICS
# --------------------------------------------------

approved_cases = sum(
    1 for b in barriers if b[7] == "Approve"
)

pending_approvals = sum(
    1 for b in barriers if b[7] == "Pending"
)

rejected_cases = sum(
    1 for b in barriers if b[7] == "Reject"
)

assigned_cases = sum(
    1 for b in barriers if b[8]
)

completed_interventions = sum(
    1 for b in barriers if b[9] == "Completed"
)

unassigned_cases = sum(
    1 for b in barriers if not b[8]
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">PATHORA</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-POWERED HEALTHCARE COORDINATION | TRACE-Care'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

st.title("Care Overview")

st.write(
    "A connected view of patient barriers, care interventions "
    "and follow-up progress."
)

st.caption(
    f"Dashboard last refreshed: {datetime.now().strftime('%d %b %Y, %I:%M %p')}"
)

st.divider()


# --------------------------------------------------
# PATIENT OVERVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-title">📊 Patient Care Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Total Patients",
        total_patients
    )

with c2:
    st.metric(
        "Incomplete Follow-ups",
        pending_followups
    )

with c3:
    st.metric(
        "Identified Barriers",
        total_barriers
    )

with c4:
    st.metric(
        "Completed Follow-ups",
        completed_followups
    )

st.write("")


# --------------------------------------------------
# CARE COMPLETION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🎯 Care Completion Progress</div>',
    unsafe_allow_html=True
)

progress_col, summary_col = st.columns([2, 1])

with progress_col:

    st.write(
        f"**{completed_followups} out of {total_patients} "
        "patients have completed follow-up care.**"
    )

    st.progress(completion_rate)

    st.caption(
        f"Overall care completion: {completion_rate * 100:.1f}%"
    )

with summary_col:

    st.metric(
        "Care Completion Rate",
        f"{completion_rate * 100:.1f}%"
    )

    st.caption("Based on recorded patient follow-up status.")

st.divider()


# --------------------------------------------------
# INTERVENTION WORKFLOW
# --------------------------------------------------

st.markdown(
    '<div class="section-title">⚙️ Intervention Workflow</div>',
    unsafe_allow_html=True
)

w1, w2, w3, w4 = st.columns(4)

with w1:
    st.metric("Approved", approved_cases)

with w2:
    st.metric("Awaiting Approval", pending_approvals)

with w3:
    st.metric("Staff Assigned", assigned_cases)

with w4:
    st.metric("Interventions Completed", completed_interventions)

st.write("")


# --------------------------------------------------
# WORKFLOW STATUS CHART
# --------------------------------------------------

chart_col, insight_col = st.columns([1.2, 1])

with chart_col:

    st.markdown("#### 📈 Intervention Status Distribution")

    status_data = pd.DataFrame({
        "Status": [
            "Approved",
            "Pending Approval",
            "Rejected",
            "Completed"
        ],
        "Cases": [
            approved_cases,
            pending_approvals,
            rejected_cases,
            completed_interventions
        ]
    })

    st.bar_chart(
        status_data.set_index("Status"),
        use_container_width=True
    )

with insight_col:

    st.markdown("#### 🧠 Care Intelligence Snapshot")

    if pending_approvals > 0:
        st.warning(
            f"{pending_approvals} recommendation(s) "
            "are awaiting staff approval."
        )

    if unassigned_cases > 0:
        st.info(
            f"{unassigned_cases} barrier case(s) "
            "have not yet been assigned to staff."
        )

    if pending_followups > 0:
        st.warning(
            f"{pending_followups} patient(s) "
            "still have incomplete follow-up care."
        )

    if (
        pending_approvals == 0
        and unassigned_cases == 0
        and pending_followups == 0
    ):
        st.success(
            "No outstanding workflow items detected "
            "from the current dashboard records."
        )

    st.caption(
        "These are automated operational observations "
        "based on database records, not clinical AI decisions."
    )

st.divider()


# --------------------------------------------------
# PATIENT RECORDS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">👥 Patient Records</div>',
    unsafe_allow_html=True
)

if patients:

    patient_data = []

    for p in patients:
        patient_data.append({
            "Patient ID": p[1],
            "Patient Name": p[2],
            "Screening Type": p[3],
            "Follow-up Status": p[6],
            "Follow-up Date": p[7] or "Not Scheduled"
        })

    patient_df = pd.DataFrame(patient_data)

    search_patient = st.text_input(
        "🔍 Search patients",
        placeholder="Enter patient ID or name..."
    )

    if search_patient:
        patient_df = patient_df[
            patient_df.apply(
                lambda row: search_patient.lower() in
                " ".join(row.astype(str)).lower(),
                axis=1
            )
        ]

    st.dataframe(
        patient_df,
        use_container_width=True,
        hide_index=True
    )

    if patient_df.empty:
        st.info("No matching patient records found.")

else:
    st.info("No patients registered yet.")

st.divider()


# --------------------------------------------------
# BARRIER CASE MONITORING
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🔍 Barrier Case Monitoring</div>',
    unsafe_allow_html=True
)

if barriers:

    barrier_data = []

    for b in barriers:
        barrier_data.append({
            "Case ID": b[0],
            "Patient ID": b[1],
            "Barrier": b[2],
            "Approval Status": b[7],
            "Assigned To": b[8] or "Not Assigned",
            "Action Status": b[9] or "Not Started"
        })

    barrier_df = pd.DataFrame(barrier_data)

    approval_filter = st.selectbox(
        "Filter by approval status",
        [
            "All",
            "Pending",
            "Approve",
            "Reject"
        ]
    )

    if approval_filter != "All":
        barrier_df = barrier_df[
            barrier_df["Approval Status"] == approval_filter
        ]

    st.dataframe(
        barrier_df,
        use_container_width=True,
        hide_index=True
    )

    if barrier_df.empty:
        st.info("No barrier cases match this filter.")

else:
    st.info("No barriers identified yet.")

st.divider()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.caption(
    "PATHORA | TRACE-Care | Healthcare Follow-up "
    "Coordination Prototype | 2026"
)

st.caption(
    "Demonstration prototype using recorded data. "
    "Not intended for independent clinical decision-making."
)
