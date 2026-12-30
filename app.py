import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard Title
st.title("Sales Analytics Dashboard")
st.subheader("Interactive Sales Performance Analysis")

# Welcome Message
st.write("Welcome to the Sales Analytics Dashboard!")

# Upload CSV File
uploaded_file = st.file_uploader(
    "Upload your Sales Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Summary")
    st.write(df.describe())

    # Select numerical columns
    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) > 0:
        selected_column = st.selectbox(
            "Select a column for visualization",
            numeric_columns
        )

        fig = px.histogram(
            df,
            x=selected_column,
            title=f"Distribution of {selected_column}"
        )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Please upload a CSV file to get started.")
