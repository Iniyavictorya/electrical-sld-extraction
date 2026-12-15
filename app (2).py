
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="ElectroScan",
    page_icon="📈",
    layout="wide"
)

# Load Excel workbook
file_path = "Electrical_SLD_Extraction (1).xlsx"

components = pd.read_excel(file_path, sheet_name="Components")
attributes = pd.read_excel(file_path, sheet_name="Attributes")
relationships = pd.read_excel(file_path, sheet_name="Relationships")
relationship_attributes = pd.read_excel(
    file_path,
    sheet_name="Relationship_Attributes"
)

# Website heading
st.title(" 📈 ElectroScan")
st.subheader("EYE HOSPITAL")

st.write(
    "An automated electrical component extraction "
    "and relationship identification system."
)

# Dashboard
st.header("ElectroScan Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Components", len(components))
col2.metric("Total Attributes", len(attributes))
col3.metric("Total Relationships", len(relationships))
col4.metric("Relationship Attributes", len(relationship_attributes))

st.success("Excel data connected successfully!")
# Components Details
st.header("🔌 Components Details")
# Attributes Details
st.header("📋 Attributes Details")

st.write("Electrical attributes extracted from the SLD.")

st.dataframe(attributes, use_container_width=True)
# Electrical Relationships
st.header("🔗 Electrical Relationships")

st.write("Connections between electrical components (From → To).")

st.dataframe(relationships, use_container_width=True)
st.write("List of all identified electrical components.")
# Relationship Attributes
st.header("⚙️ Relationship Attributes")

st.write("Additional details and specifications associated with electrical connections.")

st.dataframe(
    relationship_attributes,
    use_container_width=True
)

# Search components
search = st.text_input("Search by Component Name or ID")

if search:
    filtered_components = components[
        components.astype(str).apply(
            lambda row: row.str.contains(
                search, case=False
            ).any(),
            axis=1
        )
    ]
    st.dataframe(filtered_components, use_container_width=True)
else:
    st.dataframe(components, use_container_width=True)
    # Download Excel File
st.header("📥 Download Extracted Data")

with open(file_path, "rb") as file:
    st.download_button(
        label="Download Excel Report",
        data=file,
        file_name="ElectroScan_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
