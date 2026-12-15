
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Electrical SLD Extraction",
    page_icon="⚡",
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
st.title("⚡ Electrical SLD Component Extraction")
st.subheader("EYE HOSPITAL")

st.write(
    "An automated electrical component extraction "
    "and relationship identification system."
)

# Dashboard
st.header("Project Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Components", len(components))
col2.metric("Total Attributes", len(attributes))
col3.metric("Total Relationships", len(relationships))
col4.metric("Relationship Attributes", len(relationship_attributes))

st.success("Excel data connected successfully!")
