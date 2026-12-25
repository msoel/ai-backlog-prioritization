import streamlit as st
import pandas as pd
from modules.ai_analysis import analyse_requirement

from modules.backlog import (
    load_backlog,
    add_backlog_item,
    delete_backlog_item
)

st.set_page_config(
    page_title="AI Backlog Prioritization",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Backlog Prioritization Assistant")

st.caption(
    "AI-powered decision support for Product Owners"
)

# Initialize session state
if "backlog" not in st.session_state:
    st.session_state.backlog = load_backlog(
        "data/sample_backlog.csv"
    )

backlog = st.session_state.backlog

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Dashboard", "Manage Backlog", "AI Analysis"]
)

if page == "Dashboard":

    st.subheader("Backlog Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Items", len(backlog))

    col2.metric(
        "Features",
        len(backlog[backlog["type"] == "Feature"])
    )

    col3.metric(
        "Bugs",
        len(backlog[backlog["type"] == "Bug"])
    )

    st.subheader("Current Backlog")

    st.dataframe(
        backlog,
        use_container_width=True,
        hide_index=True
    )

elif page == "Manage Backlog":

    st.subheader("Manage Backlog Items")

    with st.form("add_backlog_form"):

        title = st.text_input("Requirement Title")

        description = st.text_area(
            "Requirement Description"
        )

        item_type = st.selectbox(
            "Requirement Type",
            ["Feature", "Bug", "Improvement", "Technical Task"]
        )

        submitted = st.form_submit_button(
            "Add Requirement"
        )

        if submitted:

            if title.strip() and description.strip():

                st.session_state.backlog = add_backlog_item(
                    st.session_state.backlog,
                    title,
                    description,
                    item_type
                )

                st.success("Requirement added successfully!")
                st.rerun()

            else:
                st.error(
                    "Please provide both title and description."
                )

    st.divider()

    st.subheader("Existing Requirements")

    st.dataframe(
        st.session_state.backlog,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Delete Requirement")

    if not st.session_state.backlog.empty:

        item_id = st.selectbox(
            "Select requirement ID",
            st.session_state.backlog["id"].tolist()
        )

        if st.button("Delete Selected Requirement"):

            st.session_state.backlog = delete_backlog_item(
                st.session_state.backlog,
                item_id
            )

            st.success("Requirement deleted.")
            st.rerun()

        
elif page == "AI Analysis":

    st.subheader("AI Requirement Analysis")

    st.write(
        "Analyse backlog requirements using "
        "your locally running Qwen AI model."
    )

    backlog = st.session_state.backlog

    if backlog.empty:

        st.warning("No backlog items available.")

    else:

        selected_id = st.selectbox(
            "Select a backlog requirement",
            backlog["id"].tolist()
        )

        selected_item = backlog[
            backlog["id"] == selected_id
        ].iloc[0]

        st.markdown("### Selected Requirement")

        st.write("**Title:**", selected_item["title"])

        st.write(
            "**Description:**",
            selected_item["description"]
        )

        st.write(
            "**Type:**",
            selected_item["type"]
        )

        if st.button("Analyse with AI"):

            with st.spinner(
                "Qwen is analysing the requirement..."
            ):

                try:

                    result = analyse_requirement(
                        title=selected_item["title"],
                        description=selected_item["description"],
                        item_type=selected_item["type"]
                    )

                    st.session_state.ai_result = result

                except Exception as error:

                    st.error(
                        f"AI analysis failed: {error}"
                    )

        if "ai_result" in st.session_state:

            result = st.session_state.ai_result

            st.divider()

            st.markdown("### AI Analysis Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "Business Value",
                result["business_value"]
            )

            col2.metric(
                "Urgency",
                result["urgency"]
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Customer Impact",
                result["customer_impact"]
            )

            col4.metric(
                "Development Effort",
                result["development_effort"]
            )

            st.write(
                "**Requirement Type:**",
                result["requirement_type"]
            )

            st.markdown("### AI Explanation")

            st.write(result["explanation"])

            st.markdown("### Missing Information")

            for item in result["missing_information"]:
                st.write(f"- {item}")
