
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from app.ai.pipeline import process_emails


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Email Management Agent",
    page_icon="📧",
    layout="wide"
)


# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================

if "emails" not in st.session_state:
    st.session_state.emails = []

if "max_emails_input" not in st.session_state:
    st.session_state.max_emails_input = 5


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("📧 AI Email Management Agent")

st.caption(
    "Your intelligent assistant for organizing, "
    "prioritizing, and understanding emails."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📬 Email Assistant")

    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "Dashboard",
            "Inbox",
            "Settings"
        ]
    )

    st.divider()

    st.caption("Powered by Groq AI")

    st.divider()

    # Fetch and analyze emails
    if st.button("🔄 Fetch & Analyze Emails", use_container_width=True):

        limit = int(st.session_state.max_emails_input)

        try:
            with st.spinner(
                f"Fetching and analyzing up to {limit} emails..."
            ):

                processed_emails = process_emails(
                    max_results=limit
                )

                st.session_state.emails = processed_emails

            successful_count = sum(
                1 for email in processed_emails
                if email["status"] == "success"
            )

            failed_count = sum(
                1 for email in processed_emails
                if email["status"] == "failed"
            )

            st.success(
                f"Processed {len(processed_emails)} emails!"
            )

            st.caption(
                f"Successful: {successful_count} | Failed: {failed_count}"
            )

        except Exception as e:
            st.error(f"Email processing failed: {str(e)}")


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.subheader("Overview")

    emails = st.session_state.emails

    successful_emails = [
        email for email in emails
        if email["status"] == "success"
    ]

    total_emails = len(emails)

    high_priority = sum(
        1 for email in successful_emails
        if email["analysis"]["priority"] == "High"
    )

    medium_priority = sum(
        1 for email in successful_emails
        if email["analysis"]["priority"] == "Medium"
    )

    requires_response = sum(
        1 for email in successful_emails
        if email["analysis"]["requires_response"]
    )

    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Emails", total_emails)
    col2.metric("High Priority", high_priority)
    col3.metric("Medium Priority", medium_priority)
    col4.metric("Requires Response", requires_response)

    st.divider()

    # Recent activity
    st.subheader("Recent Activity")

    if successful_emails:

        for email in successful_emails[:5]:

            analysis = email["analysis"]

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(f"**{email['subject']}**")
                    st.caption(email["sender"])

                with col2:

                    st.write(analysis["category"])

                    st.write(
                        f"Priority: {analysis['priority']}"
                    )

                st.write(analysis["summary"])

                if analysis["requires_response"]:
                    st.warning("Response required")

    elif emails:

        st.warning(
            "Emails were fetched, but none were successfully analyzed."
        )

    else:

        st.info(
            "Click 'Fetch & Analyze Emails' in the sidebar to get started."
        )


# ==========================================
# INBOX PAGE
# ==========================================

elif page == "Inbox":

    st.subheader("📬 Email Inbox")

    successful_emails = [
        email for email in st.session_state.emails
        if email["status"] == "success"
    ]

    if not successful_emails:

        st.info(
            "No analyzed emails available. Fetch emails first."
        )

    else:

        # Search emails
        search_query = st.text_input(
            "🔍 Search emails",
            placeholder="Search by sender or subject..."
        )

        # Filter options
        col1, col2 = st.columns(2)

        categories = [
            "All",
            "Work",
            "Personal",
            "Promotions",
            "Notifications",
            "Finance",
            "Other"
        ]

        priorities = [
            "All",
            "High",
            "Medium",
            "Low"
        ]

        with col1:

            selected_category = st.selectbox(
                "Filter by Category",
                categories
            )

        with col2:

            selected_priority = st.selectbox(
                "Filter by Priority",
                priorities
            )

        # Apply category filter
        filtered_emails = successful_emails

        if selected_category != "All":

            filtered_emails = [
                email for email in filtered_emails
                if email["analysis"]["category"] == selected_category
            ]

        # Apply priority filter
        if selected_priority != "All":

            filtered_emails = [
                email for email in filtered_emails
                if email["analysis"]["priority"] == selected_priority
            ]

        # Apply search filter
        if search_query:

            query = search_query.lower()

            filtered_emails = [
                email for email in filtered_emails
                if query in email["subject"].lower()
                or query in email["sender"].lower()
            ]

        st.caption(
            f"{len(filtered_emails)} emails found"
        )

        # Display filtered emails
        for index, email in enumerate(filtered_emails):

            analysis = email["analysis"]

            with st.expander(
                email["subject"],
                expanded=False
            ):

                st.write("### Email Details")

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**Date:** {email['date']}")

                with col2:
                    st.write(
                        f"**Requires Response:** "
                        f"{'Yes' if analysis['requires_response'] else 'No'}"
                    )

                st.divider()

                st.write(f"**Sender:** {email['sender']}")

                st.write(f"**Category:** {analysis['category']}")

                st.write(f"**Priority:** {analysis['priority']}")

                st.write("### AI Summary")

                st.write(analysis["summary"])

                st.divider()

                st.write("### Original Email")

                st.text_area(
                    "Email Body",
                    value=email["body"],
                    height=250,
                    disabled=True,
                    label_visibility="collapsed",
                    key=f"email_body_{email['id']}_{index}"
                )


# ==========================================
# SETTINGS PAGE
# ==========================================

elif page == "Settings":

    st.subheader("⚙️ Settings")

    # Email processing settings
    st.markdown("### Email Processing")

    max_emails = st.number_input(
        "Maximum emails to fetch",
        min_value=1,
        max_value=50,
        step=1,
        key="max_emails_input"
    )

    st.caption(
        f"The application will fetch up to {max_emails} emails."
    )

    st.divider()

    # AI configuration
    st.markdown("### AI Configuration")

    st.text_input(
        "Groq Model",
        value="Configured through .env",
        disabled=True
    )

    st.caption(
        "Your API key is securely loaded from the .env file."
    )

    st.divider()

    # Application information
    st.markdown("### Application Information")

    st.write("Application: AI Email Management Agent")
    st.write("LLM Provider: Groq")
    st.write("Email Provider: Gmail API")
    st.write("Frontend: Streamlit")

    st.divider()

    st.markdown("### Current Configuration")

    st.write(f"Maximum emails per fetch: **{max_emails}**")

    st.write(
        f"Emails currently loaded: "
        f"**{len(st.session_state.emails)}**"
    )
