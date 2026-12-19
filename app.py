
import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

from database import (
    create_database,
    get_all_emails,
    save_email,
    email_exists,
    create_applications_table,
    add_application,
    get_all_applications,
    update_application_status,
    delete_application,
)
from gmail_service import fetch_recent_emails
from ai_classifier import classify_email

st.set_page_config(
    page_title="MailMonitor AI",
    page_icon="📧",
    layout="wide"
)

refresh_count = st_autorefresh(interval=300000, key="mail_refresh")
st.write("Refresh count:", refresh_count)
if "last_refresh_count" not in st.session_state:
    st.session_state.last_refresh_count = 0

auto_sync = refresh_count > st.session_state.last_refresh_count

if auto_sync:
    st.session_state.last_refresh_count = refresh_count

create_applications_table()

st.title("📧 MailMonitor AI")
st.caption("AI-powered Gmail monitoring and job application tracker")

# Email synchronization
st.subheader("📩 Gmail Synchronization")

if st.button("Sync Emails") or auto_sync:
    try:
        with st.spinner("Fetching and classifying emails..."):
            emails = fetch_recent_emails(max_results=10)

            saved_count = 0

            for email in emails:
                if email_exists(email["gmail_id"]):
                    continue

                result = classify_email(
                    email["subject"],
                    email["snippet"]
                )

                email_data = {
                    "gmail_id": email["gmail_id"],
                    "subject": email["subject"],
                    "sender": email["sender"],
                    "received_date": email["received_date"],
                    "category": result.get("category"),
                    "company": result.get("company"),
                    "role": result.get("role"),
                    "deadline": result.get("deadline"),
                    "summary": result.get("summary"),
                    "priority": result.get("priority")
                }

                save_email(email_data)
                saved_count += 1

        st.success(f"Sync completed! Processed {saved_count} new emails.")

    except Exception as e:
        st.error(f"Sync failed: {e}")

# Dashboard
emails = get_all_emails()




if emails:
    columns = [
        "ID", "Gmail ID", "Subject", "Sender",
        "Received Date", "Category", "Company",
        "Role", "Deadline", "Summary", "Priority"
    ]

    df = pd.DataFrame(emails, columns=columns)

    st.subheader("Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Emails", len(df))
    col2.metric("Internships", (df["Category"] == "Internship").sum())
    col3.metric("Jobs", (df["Category"] == "Job").sum())
    col4.metric("Interviews", (df["Category"] == "Interview").sum())

    st.divider()
    st.subheader("🚨 High Priority Alerts")
    high_priority = df[df["Priority"] == "High"]

    if not high_priority.empty:
        st.dataframe(
            high_priority[["Subject", "Company", "Role", "Deadline"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No high-priority emails yet.")

    st.subheader("📩 Email Records")

    search_query = st.text_input(
        "🔍 Search by Company, Role, or Subject"
    )

    selected_category = st.selectbox(
        "Filter by category",
        ["All"] + sorted(df["Category"].dropna().unique().tolist())
    )

    filtered_df = df

    if selected_category != "All":
        filtered_df = df[df["Category"] == selected_category]

    if search_query:
        search_query = search_query.strip()

        mask = (
            filtered_df["Company"].fillna("").str.contains(search_query, case=False)
            | filtered_df["Role"].fillna("").str.contains(search_query, case=False)
            | filtered_df["Subject"].fillna("").str.contains(search_query, case=False)
        )

        filtered_df = filtered_df[mask]

    st.dataframe(
        filtered_df.drop(columns=["ID", "Gmail ID"]),
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No emails processed yet.")
    st.write("Click Sync Emails to start tracking your applications.")

st.divider()
st.caption("MailMonitor AI | Local Dashboard | Gmail Read-Only Access")

st.divider()

st.title("📋 Application Tracker")

st.subheader("Add New Application")

with st.form("application_form"):
    company = st.text_input("Company Name")
    role = st.text_input("Job Role")

    application_date = st.date_input("Application Date")

    status = st.selectbox(
        "Application Status",
        ["Applied", "Interview", "Selected", "Rejected", "Not Applied"]
    )

    interview_date = st.date_input(
        "Interview Date",
        value=None
    )

    notes = st.text_area("Notes")

    submitted = st.form_submit_button("Save Application")

    if submitted:
        if company.strip() and role.strip():
            add_application(
                company,
                role,
                str(application_date),
                status,
                str(interview_date) if interview_date else None,
                notes
            )

            st.success("Application saved successfully!")
            st.rerun()
        else:
            st.error("Please enter company name and job role.")

st.subheader("Your Applications")

applications = get_all_applications()

if applications:
    app_columns = [
        "ID", "Company", "Role", "Application Date",
        "Status", "Interview Date", "Notes"
    ]

    app_df = pd.DataFrame(applications, columns=app_columns)

    selected_status = st.selectbox(
        "Filter by Application Status",
        ["All", "Applied", "Interview", "Selected", "Rejected", "Not Applied"],
        key="application_status_filter"
    )

    if selected_status != "All":
        app_df = app_df[app_df["Status"] == selected_status]

    st.dataframe(
        app_df.drop(columns=["ID"]),
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No applications added yet. Add your first application above.")
st.subheader("Update Application Status")

applications = get_all_applications()

if applications:
    application_options = {
        f"{app[1]} - {app[2]} (ID: {app[0]})": app[0]
        for app in applications
    }

    selected_application = st.selectbox(
        "Select Application",
        list(application_options.keys())
    )

    new_status = st.selectbox(
        "New Status",
        ["Applied", "Interview", "Selected", "Rejected", "Not Applied"],
        key="new_application_status"
    )

    if st.button("Update Status"):
        application_id = application_options[selected_application]

        update_application_status(application_id, new_status)

        st.success("Application status updated!")
        st.rerun()

else:
    st.info("No applications available to update.")
    st.subheader("Delete Application")

applications = get_all_applications()

if applications:
    delete_options = {
        f"{app[1]} - {app[2]} (ID: {app[0]})": app[0]
        for app in applications
    }

    selected_delete = st.selectbox(
        "Select Application to Delete",
        list(delete_options.keys()),
        key="delete_application_select"
    )

    if st.button("Delete Application"):
        application_id = delete_options[selected_delete]

        delete_application(application_id)

        st.success("Application deleted successfully!")
        st.rerun()

else:
    st.info("No applications available to delete.")