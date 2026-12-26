import streamlit as st
import pandas as pd


from modules.ai_analysis import analyse_requirement
from modules.prioritization import calculate_rice
from modules.comparison import compare_priorities
from modules.duplicate_detection import detect_duplicates


from modules.backlog import (
    load_backlog,
    add_backlog_item,
    delete_backlog_item
)

from modules.wsjf import calculate_wsjf

from modules.database import (
    save_wsjf_estimate,
    get_all_wsjf_estimates
)

from modules.database import (
    initialize_database,
    save_rice_estimate,
    get_all_rice_estimates,
    sync_backlog_items
)
initialize_database()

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
    ["Dashboard", 
     "Manage Backlog", 
     "AI Analysis", 
     "RICE Prioritization", 
     "WSJF Prioritization", 
     "RICE vs WSJF Comparison",
     "Semantic Duplicate Detection"
     ]
)

DATA_FILE = "data/sample_backlog.csv"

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

elif page == "RICE Prioritization":

    st.title("RICE Backlog Prioritization")

    st.write(
        "Calculate and compare backlog priorities "
        "using the RICE framework."
    )

    
    # backlog = load_backlog("data/sample_backlog.csv")
    backlog = load_backlog(DATA_FILE)
    
    sync_backlog_items(backlog)

    if backlog.empty:

        st.warning("No backlog items available.")

    else:

        selected_id = st.selectbox(
            "Select backlog item",
            backlog["id"],
            format_func=lambda x: (
                f"{x} - "
                f"{backlog.loc[backlog['id'] == x, 'title'].iloc[0]}"
            )
        )

        item = backlog[backlog["id"] == selected_id].iloc[0]

        st.subheader(item["title"])
        st.write(item["description"])

        st.divider()

        st.subheader("RICE Estimation")

        reach = st.number_input(
            "Reach (number of users)",
            min_value=0,
            value=100,
            step=10
        )

        impact = st.selectbox(
            "Impact",
            options=[0.25, 0.5, 1, 2, 3],
            index=2
        )

        confidence = st.slider(
            "Confidence (%)",
            min_value=0,
            max_value=100,
            value=80
        )

        effort = st.number_input(
            "Effort (person-months)",
            min_value=0.1,
            value=2.0,
            step=0.5
        )

        # if st.button("Calculate RICE Score"):

        #     score = calculate_rice(
        #         reach,
        #         impact,
        #         confidence,
        #         effort
        #     )

        #     st.success("RICE calculation completed!")

        #     st.metric(
        #         label="RICE Score",
        #         value=score
        #     )

        st.divider()

        st.subheader("Backlog Priority Ranking")

        st.write(
            "Compare backlog items based on their RICE scores."
        )

        if "rice_estimates" not in st.session_state:
            st.session_state.rice_estimates = {}

        if st.button("Save RICE Estimate"):

            score = calculate_rice(
                reach,
                impact,
                confidence,
                effort
            )

            # Save the RICE estimate to the database
            save_rice_estimate(
                backlog_item_id=int(selected_id),
                reach=reach,
                impact=impact,
                confidence=confidence,
                effort=effort,
                rice_score=score
            )

            st.success(
                f"RICE estimate saved for {item['title']}!"
            )

            # Save the RICE estimate in session state for immediate ranking display
            # This is optional and can be removed if you want to always fetch from the database
            # st.session_state.rice_estimates[str(selected_id)] = {
            #     "id": selected_id,
            #     "title": item["title"],
            #     "reach": reach,
            #     "impact": impact,
            #     "confidence": confidence,
            #     "effort": effort,
            #     "rice_score": score
            # }

            # st.success("RICE estimate saved!")

        # if st.session_state.rice_estimates:

        #     ranking = sorted(
        #         st.session_state.rice_estimates.values(),
        #         key=lambda x: x["rice_score"],
        #         reverse=True
        #     )

        #     ranking_df = pd.DataFrame(ranking)

        #     ranking_df.insert(
        #         0,
        #         "Rank",
        #         range(1, len(ranking_df) + 1)
        #     )

        #     st.dataframe(
        #         ranking_df[
        #             [
        #                 "Rank",
        #                 "id",
        #                 "title",
        #                 "reach",
        #                 "impact",
        #                 "confidence",
        #                 "effort",
        #                 "rice_score"
        #             ]
        #         ],
        #         use_container_width=True,
        #         hide_index=True
        #     )

        rice_ranking_df = get_all_rice_estimates()

        if not rice_ranking_df.empty:

            rice_ranking_df.insert(
                0,
                "Rank",
                range(1, len(rice_ranking_df) + 1)
            )

            st.dataframe(
                rice_ranking_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No RICE estimates saved yet.")

elif page == "WSJF Prioritization":

    st.title("WSJF Backlog Prioritization")

    st.write(
        "Prioritize backlog items using "
        "Weighted Shortest Job First."
    )

    backlog = load_backlog(DATA_FILE)

    if backlog.empty:

        st.warning("No backlog items available.")

    else:

        sync_backlog_items(backlog)

        selected_id = st.selectbox(
            "Select backlog item",
            backlog["id"],
            format_func=lambda x: (
                f"{x} - "
                f"{backlog.loc[backlog['id'] == x, 'title'].iloc[0]}"
            )
        )

        item = backlog[
            backlog["id"] == selected_id
        ].iloc[0]

        st.subheader(item["title"])
        st.write(item["description"])

        st.divider()

        st.subheader("WSJF Estimation")

        user_business_value = st.slider(
            "User-Business Value",
            1, 10, 5
        )

        time_criticality = st.slider(
            "Time Criticality",
            1, 10, 5
        )

        risk_reduction = st.slider(
            "Risk Reduction / Opportunity Enablement",
            1, 10, 5
        )

        job_size = st.slider(
            "Job Size",
            1, 10, 5
        )

        if st.button("Save WSJF Estimate"):

            score = calculate_wsjf(
                user_business_value,
                time_criticality,
                risk_reduction,
                job_size
            )

            save_wsjf_estimate(
                int(selected_id),
                user_business_value,
                time_criticality,
                risk_reduction,
                job_size,
                score
            )

            st.success(
                f"WSJF estimate saved for {item['title']}!"
            )

            st.metric("WSJF Score", score)

        st.divider()

        st.subheader("WSJF Priority Ranking")

        ranking_df = get_all_wsjf_estimates()

        if not ranking_df.empty:

            ranking_df.insert(
                0,
                "Rank",
                range(1, len(ranking_df) + 1)
            )

            st.dataframe(
                ranking_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No WSJF estimates saved yet.")

elif page == "RICE vs WSJF Comparison":

    st.title("RICE vs WSJF Comparison")

    rice_df = get_all_rice_estimates()
    wsjf_df = get_all_wsjf_estimates()

    comparison = compare_priorities(
        rice_df,
        wsjf_df
    )

    if comparison is None or comparison.empty:

        st.info(
            "Save estimates using both methods "
            "for at least one common backlog item."
        )

    else:

        st.write(
            "Compare the relative priority recommendations "
            "from RICE and WSJF."
        )

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

elif page == "Semantic Duplicate Detection":

    st.title("Semantic Duplicate Detection")

    st.write(
        "Identify backlog requirements that may have similar meanings "
        "using AI-powered semantic similarity."
    )

    st.divider()

    # Similarity threshold
    threshold = st.slider(
        "Similarity Threshold",
        min_value=0.50,
        max_value=0.95,
        value=0.70,
        step=0.05,
        help="Higher thresholds show only more semantically similar requirements."
    )

    st.caption(
        "A higher threshold is more restrictive. "
        "The threshold is an experimental setting, not a universal definition of duplicates."
    )

    # Load backlog
    # backlog = load_backlog(DATA_FILE)
    backlog = st.session_state.backlog.copy()

    if backlog.empty:
        st.warning("No backlog items available.")
    elif len(backlog) < 2:
        st.info("At least two backlog requirements are needed.")
    else:

        st.subheader("Backlog Requirements")

        st.write(f"Total requirements: {len(backlog)}")

        # Run semantic duplicate detection
        with st.spinner("Analyzing requirements..."):

            try:
                duplicates = detect_duplicates(
                    backlog,
                    threshold=threshold
                )

                st.success("Semantic analysis completed!")

                st.divider()

                st.subheader("Potential Duplicate Requirements")

                if duplicates.empty:

                    st.info(
                        "No potential duplicates found at this threshold."
                    )

                else:

                    st.metric(
                        "Potential Duplicate Pairs",
                        len(duplicates)
                    )

                    st.dataframe(
                        duplicates,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.warning(
                        "These are suggestions based on semantic similarity. "
                        "A Product Owner should review each pair before "
                        "merging or removing requirements."
                    )

                    # Download results
                    csv_data = duplicates.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        label="Download Duplicate Report",
                        data=csv_data,
                        file_name="semantic_duplicate_report.csv",
                        mime="text/csv"
                    )

            except Exception as e:
                st.error(f"Duplicate detection failed: {e}")