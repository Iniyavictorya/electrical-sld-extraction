
import streamlit as st
import pandas as pd

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="ElectroScan | EYE HOSPITAL",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #14213D;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] hr {
    border-color: #40516D;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #14213D;
    margin-bottom: 0px;
}

.subtitle {
    font-size: 15px;
    color: #64748B;
    margin-bottom: 25px;
}

.section-title {
    color: #14213D;
    font-size: 25px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 20px;
}

.metric-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0px 3px 12px rgba(15, 23, 42, 0.05);
    margin-bottom: 15px;
}

.metric-label {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #14213D;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.info-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #2563EB;
    margin-top: 15px;
    box-shadow: 0px 3px 10px rgba(15, 23, 42, 0.05);
}

.stButton button,
.stDownloadButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #1D4ED8;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}
/* Main page text */
.stApp,
.stApp p,
.stApp label,
.stApp li,
.stMarkdown,
.stMarkdown p,
.stMarkdown li {
    color: #334155 !important;
}

/* Information card */
.info-card {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    padding: 24px !important;
    border-radius: 12px !important;
    border: 1px solid #E2E8F0 !important;
    border-left: 5px solid #2563EB !important;
    line-height: 1.8 !important;
}

/* Information card headings and descriptions */
.info-card h3,
.info-card b,
.info-card p {
    color: #14213D !important;
}

/* Section headings */
.section-title {
    color: #14213D !important;
}

/* Sidebar remains dark */
[data-testid="stSidebar"] {
    background-color: #14213D !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# LOAD EXCEL DATA
# ----------------------------------

file_path = "Electrical_SLD_Extraction (1).xlsx"

try:
    components = pd.read_excel(
        file_path,
        sheet_name="Components"
    )

    attributes = pd.read_excel(
        file_path,
        sheet_name="Attributes"
    )

    relationships = pd.read_excel(
        file_path,
        sheet_name="Relationships"
    )

    relationship_attributes = pd.read_excel(
        file_path,
        sheet_name="Relationship_Attributes"
    )

except Exception as e:
    st.error("Unable to load Excel data.")
    st.code(str(e))
    st.stop()


# ----------------------------------
# HEADER
# ----------------------------------

st.markdown(
    '<div class="main-title">⚡ ElectroScan</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Electrical Component Extraction & Relationship Analysis System'
    '</div>',
    unsafe_allow_html=True
)

# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.markdown(
    "<h1 style='color:white;'>⚡ ElectroScan</h1>",
    unsafe_allow_html=True
)

st.sidebar.markdown(
    "<p style='color:#CBD5E1;'>EYE HOSPITAL</p>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Components",
        "Attributes",
        "Relationships",
        "Relationship Flowchart",
        "Relationship Attributes",
        "Reports"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption("Electrical SLD Analysis Platform")


# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">📊 Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Monitor extracted electrical components, "
        "attributes and their relationships."
    )

    # METRIC CARDS

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("🔌", "Total Components", len(components)),
        ("📋", "Total Attributes", len(attributes)),
        ("🔗", "Total Relationships", len(relationships)),
        ("⚙️", "Relationship Attributes", len(relationship_attributes))
    ]

    for col, metric in zip(
        [col1, col2, col3, col4],
        metrics
    ):

        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">
                        {metric[0]} {metric[1]}
                    </div>
                    <div class="metric-value">
                        {metric[2]}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.success("Excel data connected successfully!")

    # COMPONENT TYPE CHART

    st.markdown(
        '<div class="section-title">📈 Component Analysis</div>',
        unsafe_allow_html=True
    )

    if "Component_Type" in components.columns:

        type_counts = (
            components["Component_Type"]
            .fillna("Unknown")
            .value_counts()
        )

        st.bar_chart(type_counts)

    else:
        st.info("Component type information is unavailable.")

    # VERIFICATION STATUS

    if "Verification_Status" in components.columns:

        st.markdown(
            '<div class="section-title">Verification Status</div>',
            unsafe_allow_html=True
        )

        status_counts = (
            components["Verification_Status"]
            .fillna("Not Specified")
            .value_counts()
        )

        st.bar_chart(status_counts)

    st.markdown(
        """
        <div class="info-card">
            <b>About ElectroScan</b><br><br>
            ElectroScan is an automated system designed to
            extract electrical components, identify their
            attributes and organize electrical connections
            from Single Line Diagrams.
        </div>
        """,
        unsafe_allow_html=True
    )


# ----------------------------------
# COMPONENTS
# ----------------------------------


# ----------------------------------
# COMPONENTS
# ----------------------------------

elif page == "Components":

    st.markdown(
        '<div class="section-title">🔌 Components Details</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Search, filter and explore electrical components "
        "identified from the Single Line Diagram."
    )

    # SEARCH
    search = st.text_input(
        "🔍 Search Component",
        placeholder="Search by component name or ID..."
    )

    # FILTER OPTIONS
    col1, col2, col3 = st.columns(3)

    with col1:
        component_types = ["All"] + sorted(
            components["Component_Type"].dropna().unique().tolist()
        )

        selected_type = st.selectbox(
            "Component Type",
            component_types
        )

    with col2:
        locations = ["All"] + sorted(
            components["Location"].dropna().unique().tolist()
        )

        selected_location = st.selectbox(
            "Location / Floor",
            locations
        )

    with col3:
        statuses = ["All"] + sorted(
            components["Verification_Status"].dropna().unique().tolist()
        )

        selected_status = st.selectbox(
            "Verification Status",
            statuses
        )

    # FILTER DATA
    filtered_components = components.copy()

    if search:
        filtered_components = filtered_components[
            filtered_components.astype(str).apply(
                lambda row: row.str.contains(
                    search,
                    case=False,
                    na=False
                ).any(),
                axis=1
            )
        ]

    if selected_type != "All":
        filtered_components = filtered_components[
            filtered_components["Component_Type"] == selected_type
        ]

    if selected_location != "All":
        filtered_components = filtered_components[
            filtered_components["Location"] == selected_location
        ]

    if selected_status != "All":
        filtered_components = filtered_components[
            filtered_components["Verification_Status"] == selected_status
        ]

    # RESULT SUMMARY
    st.markdown("---")

    col1, col2 = st.columns(2)

    col1.metric(
        "Matching Components",
        len(filtered_components)
    )

    col2.metric(
        "Total Components",
        len(components)
    )

    # DISPLAY TABLE
    st.markdown("### 📋 Component Records")

    if not filtered_components.empty:

        st.dataframe(
            filtered_components,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("No matching components found. Try different filters.")


# ----------------------------------

elif page == "Attributes":

    st.markdown(
        '<div class="section-title">📋 Attributes Details</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Electrical attributes extracted from the SLD."
    )

    st.dataframe(
        attributes,
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------

# ----------------------------------
# RELATIONSHIPS
# ----------------------------------

elif page == "Relationships":

    st.markdown(
        '<div class="section-title">🔗 Electrical Relationships</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Search and explore electrical connections "
        "between components."
    )

    # SEARCH
    search = st.text_input(
        "🔍 Search Relationship",
        placeholder="Search by Relationship ID or Component ID..."
    )

    # FILTER OPTIONS
    col1, col2 = st.columns(2)

    with col1:

        relationship_types = ["All"] + sorted(
            relationships["Relationship_Type"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_type = st.selectbox(
            "Relationship Type",
            relationship_types
        )

    with col2:

        statuses = ["All"] + sorted(
            relationships["Verification_Status"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_status = st.selectbox(
            "Verification Status",
            statuses
        )

    # FILTER DATA
    filtered_relationships = relationships.copy()

    if search:

        filtered_relationships = filtered_relationships[
            filtered_relationships.astype(str).apply(
                lambda row: row.str.contains(
                    search,
                    case=False,
                    na=False
                ).any(),
                axis=1
            )
        ]

    if selected_type != "All":

        filtered_relationships = filtered_relationships[
            filtered_relationships["Relationship_Type"]
            == selected_type
        ]

    if selected_status != "All":

        filtered_relationships = filtered_relationships[
            filtered_relationships["Verification_Status"]
            == selected_status
        ]

    # SUMMARY
    st.markdown("---")

    col1, col2 = st.columns(2)

    col1.metric(
        "Matching Relationships",
        len(filtered_relationships)
    )

    col2.metric(
        "Total Relationships",
        len(relationships)
    )

    # CONNECTION DETAILS
    st.markdown("### 🔌 Connection Details")

    if not filtered_relationships.empty:

        display_data = filtered_relationships.copy()

        # Convert component IDs into readable names
        component_names = dict(
            zip(
                components["Component_ID"],
                components["Component_Name"]
            )
        )

        display_data["From Component"] = (
            display_data["From_Component_ID"]
            .map(component_names)
            .fillna(display_data["From_Component_ID"])
        )

        display_data["To Component"] = (
            display_data["To_Component_ID"]
            .map(component_names)
            .fillna(display_data["To_Component_ID"])
        )

        st.dataframe(
            display_data[
                [
                    "Relationship_ID",
                    "From Component",
                    "To Component",
                    "Relationship_Type",
                    "Connection_Details",
                    "Verification_Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "No matching relationships found. "
            "Try different search terms or filters."
        )



# ----------------------------------
# RELATIONSHIP ATTRIBUTES
# ----------------------------------

elif page == "Relationship Attributes":

    st.markdown(
        '<div class="section-title">⚙️ Relationship Attributes</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Additional details and specifications associated "
        "with electrical connections."
    )

    st.dataframe(
        relationship_attributes,
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------
# REPORTS
# ----------------------------------

elif page == "Reports":

    st.markdown(
        '<div class="section-title">📥 Reports & Downloads</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Download the extracted electrical SLD data "
        "for further analysis and documentation."
    )

    st.markdown(
        """
        <div class="info-card">
            <h3>📊 ElectroScan Excel Report</h3>
            <p>
                Contains four worksheets:
                Components, Attributes, Relationships
                and Relationship Attributes.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    with open(file_path, "rb") as file:

        st.download_button(
            label="⬇️ Download Excel Report",
            data=file,
            file_name="ElectroScan_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    st.success("Your Excel report is ready to download!")
