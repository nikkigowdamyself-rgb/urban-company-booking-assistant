from datetime import date

if "deadline" not in st.session_state:
    st.session_state.deadline = date.today()

if "time_window" not in st.session_state:
    st.session_state.time_window = "Any time"

import streamlit as st

st.set_page_config(
    page_title="Booking Confidence Assistant",
    page_icon="🏠",
    layout="centered"
)

# ---------- SESSION STATE ----------
if "step" not in st.session_state:
    st.session_state.step = 1

if "service" not in st.session_state:
    st.session_state.service = "Home cleaning"

if "problem" not in st.session_state:
    st.session_state.problem = ""

if "urgency" not in st.session_state:
    st.session_state.urgency = "Within a week"

if "last_service" not in st.session_state:
    st.session_state.last_service = "Not sure"

# ---------- DESIGN ----------
st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.block-container {
    max-width: 760px;
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #163b70;
}
.stButton button {
    border-radius: 10px;
    min-height: 44px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

def next_step():
    st.session_state.step += 1

def previous_step():
    st.session_state.step -= 1

def restart():
    for key in ["service", "problem", "urgency", "last_service"]:
        if key in st.session_state:
            del st.session_state[key]
    st.session_state.step = 1

# ---------- HEADER ----------
st.title("🏠 Booking Confidence Assistant")
st.caption("An independent student prototype for the Urban Company product management project.")
st.progress(st.session_state.step / 5)
st.caption(f"Step {st.session_state.step} of 5")

# ---------- STEP 1: WELCOME ----------
if st.session_state.step == 1:
    st.title("Make your next home-service decision with confidence.")
    st.write(
        "Understand what you need, identify what is still unclear, "
        "and prepare the right questions before choosing a service provider."
    )

    st.info(
        "This assistant helps you make an informed decision. "
        "It does not force you to book or recommend unnecessary services."
    )

    st.subheader("Why use this assistant?")
    st.write("✓ Understand your service requirement")
    st.write("✓ Identify information you may be missing")
    st.write("✓ Prepare questions before choosing a provider")
    st.write("✓ Make your own informed decision")

    if st.button("Get started", type="primary", use_container_width=True):
        next_step()
        st.rerun()

# ---------- STEP 2: REQUIREMENT ----------
elif st.session_state.step == 2:
    st.header("Understand your service requirement")

    st.session_state.service = st.selectbox(
        "Which service do you need?",
        ["Home cleaning", "Plumbing", "Electrician", "AC service"],
        index=[
            "Home cleaning", "Plumbing", "Electrician", "AC service"
        ].index(st.session_state.service)
    )

    st.session_state.problem = st.text_area(
        "Tell us what you need help with",
        value=st.session_state.problem,
        placeholder="Example: My bathroom needs deep cleaning..."
    )

    st.session_state.urgency = st.selectbox(
        "When do you need this service?",
        ["As soon as possible", "Within a week", "Within a month", "Just exploring"],
        index=[
            "As soon as possible", "Within a week",
            "Within a month", "Just exploring"
        ].index(st.session_state.urgency)
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Back"):
            previous_step()
            st.rerun()
    with col2:
        if st.button("Continue", type="primary"):
            if not st.session_state.problem.strip():
                st.warning("Please describe what you need help with.")
            else:
                next_step()
                st.rerun()

# ---------- STEP 3: CLARIFICATION ----------
elif st.session_state.step == 3:
    st.header("Let's clarify your requirement")
    st.write("A few more details can help you prepare for the service.")

    st.write(f"**Your selected service:** {st.session_state.service}")
    st.write(f"**Your requirement:** {st.session_state.problem}")

    st.session_state.last_service = st.radio(
        "Have you used this service before?",
        ["Yes", "No", "Not sure"],
        index=["Yes", "No", "Not sure"].index(
            st.session_state.last_service
        )
    )

    st.info(
        "You don't need to share personal or sensitive information. "
        "If something is unknown, you can say so."
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Back"):
            previous_step()
            st.rerun()
    with col2:
        if st.button("Create my checklist", type="primary"):
            next_step()
            st.rerun() 
            st.subheader("When do you need the service?")

st.session_state.deadline = st.date_input(
    "Latest date by which you need the service"
)

st.session_state.time_window = st.selectbox(
    "Preferred arrival time",
    [
        "Any time",
        "8 AM – 11 AM",
        "11 AM – 2 PM",
        "2 PM – 5 PM",
        "5 PM – 8 PM"
    ]
)

# ---------- STEP 4: CHECKLIST ----------
elif st.session_state.step == 4:
    st.header("Your pre-booking confidence checklist")
    st.write("Use these points to check whether your requirement is clear.")

    service_questions = {
        "Home cleaning": [
            "Which rooms or areas need cleaning?",
            "Is this regular cleaning or deep cleaning?",
            "Are there any specific areas that need extra attention?",
            "What should be included in the service?"
        ],
        "Plumbing": [
            "Where exactly is the plumbing issue?",
            "When did you first notice the issue?",
            "Is there active water leakage?",
            "What should be inspected before any repair is agreed?"
        ],
        "Electrician": [
            "Which appliance, switch or electrical point is affected?",
            "When does the issue occur?",
            "Does the issue affect one point or multiple areas?",
            "What inspection and work are included in the service?"
        ],
        "AC service": [
            "What issue are you noticing with the AC?",
            "When did you first notice the issue?",
            "When was it last serviced, if you know?",
            "What inspection is included before any repair is agreed?"
        ]
    }

    st.subheader("Things to clarify")
    for question in service_questions[st.session_state.service]:
        st.checkbox(question, key=f"check_{question}")

    st.subheader("Questions to ask the service provider")
    st.write("- What exactly is included in this service?")
    st.write("- Are there any additional tasks that require separate approval?")
    st.write("- How will the work be checked after completion?")
    st.write("- What should I prepare before the visit?")

    st.warning(
        "This is general preparation guidance, not a technical diagnosis. "
        "For electrical or other safety concerns, consult a qualified professional."
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Back"):
            previous_step()
            st.rerun()
    with col2:
        if st.button("View my summary", type="primary"):
            next_step()
            st.rerun()

# ---------- STEP 5: SUMMARY ----------
elif st.session_state.step == 5:
    st.header("Your decision summary")

    st.success("Your requirement summary is ready.")

    st.subheader("Your details")
    st.write(f"**Service:** {st.session_state.service}")
    st.write(f"**Requirement:** {st.session_state.problem}")
    st.write(f"**Urgency:** {st.session_state.urgency}")
    st.write(f"**Previous experience:** {st.session_state.last_service}")

    st.subheader("Your next steps")
    st.write("1. Review the checklist.")
    st.write("2. Clarify any unanswered questions.")
    st.write("3. Compare suitable providers using verified information.")
    st.write("4. Decide whether to book, explore another option, or wait.")

    st.info(
        "You are in control of the decision. This prototype does not "
        "verify live Urban Company availability, prices, ratings or bookings."
    )

    st.button("Start again", on_click=restart)

st.divider()
st.caption("Independent student prototype | Not an official Urban Company application")
st.write(
    f"**Your deadline:** {st.session_state.deadline}"
)

st.write(
    f"**Preferred arrival time:** {st.session_state.time_window}"
)

st.subheader("Availability")

st.warning(
    "Live professional availability has not been verified. "
    "Please check the Urban Company app for available slots "
    "and confirmed arrival timing."
)

st.subheader("Your next action")

st.write(
    "Open Urban Company, select your service, "
    "check available slots, and confirm your booking."
)
