import streamlit as st
from google import genai
from google.genai import types

from database import (
    add_barrier,
    get_all_patients,
    get_all_barriers,
    update_approval
)
from engine import recommend_action


st.set_page_config(
    page_title="Barrier Identification | TRACE-Care",
    page_icon="🔍",
    layout="wide"
)

BARRIERS = [
    "Transport Difficulty",
    "Financial Difficulty",
    "Language Barrier",
    "Appointment Unavailable",
    "Unable to Contact Patient",
    "Unclear Instructions",
    "Fear or Anxiety",
    "Other / Unknown"
]

MODEL_NAME = "gemini-3.5-flash-lite"


def fallback_barrier(description):
    """Basic keyword suggestion used when Gemini is unavailable."""
    text = description.lower()

    keyword_rules = [
        (
            ["transport", "bus", "travel", "fare", "ride"],
            "Transport Difficulty"
        ),
        (
            ["cost", "expensive", "money", "afford", "financial"],
            "Financial Difficulty"
        ),
        (
            ["language", "interpreter", "translate"],
            "Language Barrier"
        ),
        (
            ["appointment", "booking", "slot", "availability", "no date"],
            "Appointment Unavailable"
        ),
        (
            ["phone", "contact", "call", "reach the patient"],
            "Unable to Contact Patient"
        ),
        (
            ["instructions", "unclear", "confusing", "what to do"],
            "Unclear Instructions"
        ),
        (
            ["fear", "anxious", "anxiety", "scared", "nervous"],
            "Fear or Anxiety"
        ),
    ]

    for keywords, category in keyword_rules:
        if any(keyword in text for keyword in keywords):
            return (
                category,
                "Suggested by a basic keyword fallback because AI analysis "
                "was unavailable. Please verify the barrier."
            )

    return (
        "Other / Unknown",
        "AI was unavailable and the description did not match a clear "
        "keyword rule. Please review and select the correct barrier."
    )


def analyse_barrier_with_ai(description):
    """Classify a non-identifying barrier description with Gemini."""

    api_key = st.secrets.get("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing from .streamlit/secrets.toml."
        )

    prompt = f"""
You are an assistant for a healthcare follow-up coordination prototype.

Classify the description into exactly ONE category from this list:
{", ".join(BARRIERS)}

Return exactly two lines:
CATEGORY: [one exact category]
REASON: [one short explanation based only on the description]

If unclear, use Other / Unknown.
Do not diagnose, infer medical conditions, or invent facts.

If the description mentions more than one barrier, classify the main
obstacle that prevents the patient from completing follow-up care.
For example, if the patient cannot attend because transport is too
expensive, choose Transport Difficulty and mention the financial aspect
in the reason.

Description:
{description}
"""

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=15_000)
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    result = (response.text or "").strip()

    category = None
    reason = "AI classification requires staff review."

    for line in result.splitlines():
        if line.upper().startswith("CATEGORY:"):
            candidate = line.split(":", 1)[1].strip()

            if candidate in BARRIERS:
                category = candidate

        elif line.upper().startswith("REASON:"):
            reason = line.split(":", 1)[1].strip()

    if not category:
        raise ValueError("AI returned an invalid barrier category.")

    return category, reason


st.title("🔍 Barrier Identification")
st.write(
    "Identify follow-up barriers and generate explainable "
    "recommendations for healthcare staff."
)

st.markdown("---")

patients = get_all_patients()

if not patients:
    st.warning("Please register a patient first.")

else:
    patient_options = {
        f"{patient[1]} - {patient[2]}": patient[1]
        for patient in patients
    }

    st.subheader("Patient Details")

    selected_patient = st.selectbox(
        "Select Patient",
        list(patient_options.keys())
    )

    patient_id = patient_options[selected_patient]

    st.markdown("---")
    st.subheader("🤖 AI-Assisted Barrier Identification")

    st.caption(
        "Enter a non-identifying description. "
        "For this prototype, use synthetic demonstration data only."
    )

    description = st.text_area(
        "Describe the reported follow-up difficulty",
        placeholder=(
            "Example: The patient cannot attend the follow-up "
            "appointment because transport is too expensive."
        ),
        key="barrier_description"
    )

    if st.button("✨ Analyse Barrier with AI", type="primary"):

        if not description.strip():
            st.warning("Please enter a barrier description first.")

        else:
            try:
                with st.spinner(
                    "Trying Gemini. If it does not respond promptly, "
                    "a fallback suggestion will be shown."
                ):
                    category, reason = analyse_barrier_with_ai(
                        description.strip()
                    )

                source = "Gemini AI"

            except Exception as error:
                st.warning(
                    "Gemini could not complete the request. "
                    "A basic keyword suggestion is shown for staff review."
                )
                st.caption(
                    f"Gemini error: {type(error).__name__}: {error}"
                )

                category, reason = fallback_barrier(
                    description.strip()
                )
                source = "Keyword fallback"

            st.session_state["ai_barrier"] = category
            st.session_state["ai_reason"] = reason
            st.session_state["analysis_source"] = source
            st.session_state["barrier_choice"] = category

            if source == "Gemini AI":
                st.success("AI analysis completed.")

    if st.session_state.get("ai_barrier"):
        st.markdown("#### Analysis Result")

        st.info(
            f"**Suggested Barrier:** "
            f"{st.session_state['ai_barrier']}"
        )

        st.write(
            "**Explanation:**",
            st.session_state.get("ai_reason", "")
        )

        st.caption(
            "Analysis method: "
            + st.session_state.get(
                "analysis_source", "Not recorded"
            )
        )

        st.caption(
            "This is a suggestion, not a confirmed finding. "
            "Please review it before saving."
        )

    st.markdown("---")
    st.subheader("📋 Staff Review")

    options = ["Select a barrier"] + BARRIERS

    default_barrier = st.session_state.get(
        "barrier_choice",
        "Select a barrier"
    )

    if default_barrier not in options:
        default_barrier = "Select a barrier"

    barrier = st.selectbox(
        "Confirm or change the identified barrier",
        options,
        index=options.index(default_barrier),
        key="barrier_choice"
    )

    barrier_status = st.selectbox(
        "Barrier Status",
        ["Unresolved", "In Progress", "Resolved"]
    )

    recommendation = None

    if barrier != "Select a barrier":
        recommendation = recommend_action(barrier)

        st.markdown("---")
        st.subheader("💡 TRACE-Care Recommendation")

        st.info(
            f"**Recommended Action:** {recommendation['action']}"
        )

        st.write("**Reason:**", recommendation["reason"])

    if st.button("Save Barrier & Recommendation", type="primary"):

        if barrier == "Select a barrier":
            st.error("Please select a barrier.")

        elif not description.strip():
            st.error("Please enter a barrier description.")

        else:
            add_barrier(
                patient_id,
                barrier,
                description.strip(),
                barrier_status,
                recommendation["action"],
                recommendation["reason"]
            )

            st.success(
                "Barrier and recommendation saved! "
                "Approval status: Pending."
            )

            # Clear only the non-widget AI result values.
            # Do not modify widget keys after those widgets are created.
            st.session_state.pop("ai_barrier", None)
            st.session_state.pop("ai_reason", None)
            st.session_state.pop("analysis_source", None)

            st.rerun()


st.markdown("---")
st.header("👨‍⚕️ Human Approval Workflow")
st.write(
    "Staff must review recommendations before allowing them to proceed."
)

all_barriers = get_all_barriers()

pending_barriers = [
    record for record in all_barriers
    if record[7] == "Pending"
]

if not pending_barriers:
    st.info("No recommendations are waiting for approval.")

else:
    approval_options = {
        f"Case #{record[0]} | {record[1]} | {record[2]}": record
        for record in pending_barriers
    }

    selected_case = st.selectbox(
        "Select a recommendation to review",
        list(approval_options.keys())
    )

    record = approval_options[selected_case]

    st.write("**Patient ID:**", record[1])
    st.write("**Barrier:**", record[2])
    st.write("**Recommended Action:**", record[5])
    st.write("**Reason:**", record[6])

    decision = st.radio(
        "Staff Decision",
        ["Approve", "Reject"],
        horizontal=True
    )

    if st.button("Submit Staff Decision"):
        update_approval(record[0], decision)

        st.success(
            f"Recommendation {decision.lower()}d successfully!"
        )

        st.rerun()


st.markdown("---")
st.subheader("📋 Saved Barrier Records")

if all_barriers:
    for record in all_barriers:
        with st.expander(
            f"Case #{record[0]} | {record[1]} | {record[2]}"
        ):
            st.write("**Description:**", record[3])
            st.write("**Barrier Status:**", record[4])
            st.write("**Recommended Action:**", record[5])
            st.write("**Reason:**", record[6])
            st.write("**Approval Status:**", record[7])
else:
    st.info("No barrier records available.")