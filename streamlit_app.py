

import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------------------
# Function to load the uploaded CSV file
# -----------------------------------------------
def load_data(uploaded_file):
    """
    Loads data from the uploaded file object using Pandas.
    """
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            return df
        except Exception as e:
            st.error(f"Error reading the file. Ensure it is a valid CSV. Details: {e}")
            return None
    return None


# -----------------------------------------------
# Function to display summary, charts, and tables
# -----------------------------------------------
def preprocess_and_analyze(df):
    st.subheader("📋 Data Preview")
    st.dataframe(df)

    # Show basic statistics
    st.subheader("📊 Column Statistics")
    numeric_cols = df.select_dtypes(include=['number'])
    if not numeric_cols.empty:
        st.dataframe(numeric_cols.describe().T)
    else:
        st.info("No numeric columns found for summary statistics.")

    # Sidebar controls for chart selection
    st.sidebar.header("🎨 Chart Controls")

    # Column selection for visualization
    all_columns = df.columns.tolist()
    if len(all_columns) >= 2:
        x_axis = st.sidebar.selectbox("Select X-axis:", options=all_columns)
        y_axis = st.sidebar.selectbox("Select Y-axis:", options=all_columns)
        chart_type = st.sidebar.selectbox(
            "Select Chart Type:",
            ["Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart"]
        )

        st.subheader(f"📈 {chart_type}")

        # Dynamic chart generation
        try:
            if chart_type == "Bar Chart":
                fig = px.bar(df, x=x_axis, y=y_axis, color=x_axis, title=f"{y_axis} by {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

            elif chart_type == "Line Chart":
                fig = px.line(df, x=x_axis, y=y_axis, title=f"{y_axis} over {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

            elif chart_type == "Scatter Plot":
                fig = px.scatter(df, x=x_axis, y=y_axis, color=x_axis, title=f"{y_axis} vs {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

            elif chart_type == "Pie Chart":
                fig = px.pie(df, names=x_axis, values=y_axis, title=f"{y_axis} Distribution by {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Could not create chart: {e}")
    else:
        st.warning("Upload a dataset with at least two columns to generate charts.")


# -----------------------------------------------
# Main Streamlit App
# -----------------------------------------------
st.set_page_config(page_title="Interactive Data Dashboard", layout="wide")
st.title("📊 Interactive Data Dashboard")

st.sidebar.header("📁 Upload Your Dataset")
uploaded_file = st.sidebar.file_uploader("Upload your CSV file here", type=["csv"])

# Load Data
data_frame = load_data(uploaded_file)

# Run analysis only if data is uploaded successfully
if data_frame is not None:
    preprocess_and_analyze(data_frame)
else:
    st.info("👆 Please upload a CSV file to start exploring your data.")
