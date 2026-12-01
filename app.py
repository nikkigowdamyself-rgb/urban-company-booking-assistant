
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Booking Confidence Assistant",
    page_icon="🏠",
    layout="centered"
)

# SESSION STATE
defaults = {
    "step": 1,
    "service": "Home cleaning",
    "problem": "",
    "urgency": "Within a week",
    "last_service": "Not sure",
    "deadline": date.today(),
    "time_window": "Any time",
    "selected_professional": "Ananya Services",
    "selected_slot": "10 AM – 11 AM",
    "booking_confirmed": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# DESIGN
st.markdown("""
<style>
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


def restart():
    for key, value in defaults.items():
        st.session_state[key] = value


# HEADER
st.title("🏠 Booking Confidence Assistant")
st.caption("Independent student prototype | Urban Company product project")
st.progress(st.session_state.step / 7)
st.caption(f"Step {st.session_state.step} of 7")

# STEP 1: WELCOME
if st.session_state.step == 1:

    st.header("Plan your next home service with confidence")

    st.write(
        "Understand your service needs, prepare the right questions "
        "and make an informed decision before booking."
    )

    st.info(
        "This assistant helps you plan. It does not force you to book."
    )

    st.subheader("What you can do")
    st.write("✓ Explain your service requirement")
    st.write("✓ Clarify important details")
    st.write("✓ Prepare a personalised checklist")
    st.write("✓ Set your preferred service deadline")

    if st.button("Get started", type="primary"):
        st.session_state.step = 2
        st.rerun()


# STEP 2: REQUIREMENT
elif st.session_state.step == 2:

    st.header("Understand your requirement")

    services = [
        "Home cleaning",
        "Plumbing",
        "Electrician",
        "AC service"
    ]

    st.session_state.service = st.selectbox(
        "Which service do you need?",
        services,
        index=services.index(st.session_state.service)
    )

    st.session_state.problem = st.text_area(
        "Describe what you need help with",
        value=st.session_state.problem,
        placeholder="Example: I need deep cleaning for my bathroom."
    )

    st.session_state.urgency = st.selectbox(
        "How soon do you need the service?",
        [
            "As soon as possible",
            "Within a week",
            "Within a month",
            "Just exploring"
        ]
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Back"):
            st.session_state.step = 1
            st.rerun()

    with col2:
        if st.button("Continue", type="primary"):
            if not st.session_state.problem.strip():
                st.warning("Please describe your requirement.")
            else:
                st.session_state.step = 3
                st.rerun()


# STEP 3: CLARIFICATION AND DEADLINE
elif st.session_state.step == 3:

    st.header("Let's clarify your requirement")

    st.write(f"**Service:** {st.session_state.service}")
    st.write(f"**Your requirement:** {st.session_state.problem}")

    st.session_state.last_service = st.radio(
        "Have you used this service before?",
        ["Yes", "No", "Not sure"],
        index=["Yes", "No", "Not sure"].index(
            st.session_state.last_service
        )
    )

    st.divider()

    st.subheader("When do you need the service?")

    st.session_state.deadline = st.date_input(
        "Your preferred service date",
        value=st.session_state.deadline,
        min_value=date.today()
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

    st.caption(
        "These are your preferences, not a confirmed appointment."
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Back"):
            st.session_state.step = 2
            st.rerun()

    with col2:
        if st.button("Create my checklist", type="primary"):
            st.session_state.step = 4
            st.rerun()


# STEP 4: CHECKLIST
elif st.session_state.step == 4:

    st.header("Your confidence checklist")

    questions = {
        "Home cleaning": [
            "Which rooms or areas need cleaning?",
            "Is this regular cleaning or deep cleaning?",
            "Are there specific areas needing extra attention?",
            "What exactly is included in the service?"
        ],
        "Plumbing": [
            "Where exactly is the plumbing issue?",
            "When did you first notice it?",
            "Is there active water leakage?",
            "What inspection is required before repair?"
        ],
        "Electrician": [
            "Which electrical point or appliance is affected?",
            "When does the issue occur?",
            "Does it affect one point or multiple areas?",
            "What work is included in the service?"
        ],
        "AC service": [
            "What issue are you noticing with the AC?",
            "When did you first notice it?",
            "When was it last serviced, if known?",
            "What inspection is included?"
        ]
    }

    st.write("Review these questions before choosing a provider.")

    for i, question in enumerate(questions[st.session_state.service]):
        st.checkbox(question, key=f"check_{i}")

    st.subheader("Questions to ask your provider")

    st.write("- What exactly is included?")
    st.write("- Are additional tasks charged separately?")
    st.write("- How will the completed work be checked?")
    st.write("- What should I prepare before the visit?")

    st.warning(
        "This is general preparation guidance, not a technical diagnosis."
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Back"):
            st.session_state.step = 3
            st.rerun()

    with col2:
        if st.button("View my service plan", type="primary"):
            st.session_state.step = 5
            st.rerun()


# STEP 5: SERVICE PLAN
elif st.session_state.step == 5:

    st.header("Your service booking plan")

    st.success("Your service preferences have been prepared.")

    st.subheader("Your requirement")

    st.write(f"**Service:** {st.session_state.service}")
    st.write(f"**Requirement:** {st.session_state.problem}")
    st.write(f"**Urgency:** {st.session_state.urgency}")
    st.write(f"**Previous experience:** {st.session_state.last_service}")

    st.divider()

    st.subheader("Your preferred schedule")

    st.write(f"**Preferred date:** {st.session_state.deadline}")
    st.write(f"**Preferred arrival time:** {st.session_state.time_window}")

    st.divider()

    st.subheader("Professional availability")

    st.warning(
        "Live professional availability has not been checked."
    )

    st.write(
        "Your preferred date and time are not a confirmed booking. "
        "Check the Urban Company app for actual available slots "
        "and confirmed arrival timing."
    )

    st.subheader("Your next steps")

    st.write("1. Open the Urban Company app.")
    st.write("2. Select your required service.")
    st.write("3. Check available professionals and time slots.")
    st.write("4. Review the booking details before confirming.")

    st.info(
        "You remain in control. You can book, explore another date, "
        "choose another provider or wait."
    )

    st.caption(
        "This independent prototype does not access live Urban Company "
        "availability, prices, ratings or booking systems."
    )

    if st.button("Choose a professional", type="primary"):
        st.session_state.step = 6
        st.rerun()

    st.button("Start again", on_click=restart)
    
# STEP 6: PROFESSIONAL SELECTION
elif st.session_state.step == 6:

    st.header("Choose your service professional")
    st.write("Explore these sample professionals for your selected service.")

    st.info(
        "Demonstration only: these are fictional profiles "
        "and mock appointment slots, not actual Urban Company listings."
    )

    professionals = {
        "Ananya Services": {
            "rating": "4.8 / 5 (sample)",
            "experience": "5 years (sample)",
            "description": "Specialises in detailed home cleaning."
        },
        "Ravi Home Experts": {
            "rating": "4.7 / 5 (sample)",
            "experience": "4 years (sample)",
            "description": "Focuses on reliable home services."
        },
        "Priya Professional Services": {
            "rating": "4.9 / 5 (sample)",
            "experience": "6 years (sample)",
            "description": "Offers detailed service preparation."
        }
    }

    for name, details in professionals.items():
        with st.container(border=True):
            st.subheader(name)
            st.write("⭐", details["rating"])
            st.write("Experience:", details["experience"])
            st.write(details["description"])

    selected = st.selectbox(
        "Select a professional",
        list(professionals.keys()),
        index=list(professionals.keys()).index(
            st.session_state.selected_professional
        )
    )

    st.session_state.selected_professional = selected

    st.subheader("Choose an appointment slot")

    slots = [
        "10 AM – 11 AM",
        "11 AM – 12 PM",
        "2 PM – 3 PM",
        "4 PM – 5 PM"
    ]

    st.session_state.selected_slot = st.radio(
        "Available sample slots",
        slots,
        index=slots.index(st.session_state.selected_slot)
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Back"):
            st.session_state.step = 5
            st.rerun()

    with col2:
        if st.button("Review booking", type="primary"):
            st.session_state.step = 7
            st.rerun()


# STEP 7: BOOKING CONFIRMATION
elif st.session_state.step == 7:

    st.header("Review your booking")

    st.write("Please review your selected details.")

    st.subheader("Booking details")
    st.write("**Service:**", st.session_state.service)
    st.write("**Requirement:**", st.session_state.problem)
    st.write("**Professional:**", st.session_state.selected_professional)
    st.write("**Preferred date:**", st.session_state.deadline)
    st.write("**Selected time:**", st.session_state.selected_slot)

    st.warning(
        "This is a simulated booking. No actual professional "
        "has been assigned and no payment has been collected."
    )

    if not st.session_state.booking_confirmed:
        if st.button("Confirm demo booking", type="primary"):
            st.session_state.booking_confirmed = True
            st.rerun()
    else:
        st.success("Demo booking confirmed!")

        st.subheader("Your demo booking reference")
        st.code("DEMO-UC-001")

        st.write("Your selected professional:")
        st.write(st.session_state.selected_professional)

        st.write("Your selected appointment:")
        st.write(
            f"{st.session_state.deadline} | "
            f"{st.session_state.selected_slot}"
        )

        st.caption(
            "This confirmation is for prototype testing only. "
            "It is not an actual Urban Company appointment."
        )

    if st.button("Start again"):
        restart()
        st.rerun()

st.divider()
st.caption("Independent student prototype | Not an official Urban Company app")

