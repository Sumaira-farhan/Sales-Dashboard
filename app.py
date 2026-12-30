import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    layout="wide"
)

st.title("Sales Analytics Dashboard")
st.write("Interactive Business Data Analysis")

uploaded_file = st.file_uploader(
    "Upload Sales Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    required = {"Product", "Region", "Sales"}
    if not required.issubset(df.columns):
        st.error("CSV must contain Product, Region and Sales columns.")
    else:
        df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
        df = df.dropna(subset=["Sales"])

        st.subheader("Dataset Overview")
        st.dataframe(df, use_container_width=True)

        st.sidebar.header("Filters")
        products = st.sidebar.multiselect(
            "Select Products",
            sorted(df["Product"].dropna().unique()),
            default=sorted(df["Product"].dropna().unique())
        )
        regions = st.sidebar.multiselect(
            "Select Regions",
            sorted(df["Region"].dropna().unique()),
            default=sorted(df["Region"].dropna().unique())
        )

        filtered_df = df[
            df["Product"].isin(products) &
            df["Region"].isin(regions)
        ]

        st.subheader("Business Performance")
        col1, col2, col3 = st.columns(3)
        total_sales = filtered_df["Sales"].sum()
        average_sales = (
            filtered_df["Sales"].mean()
            if not filtered_df.empty else 0
        )
        col1.metric("Total Sales", f"{total_sales:,.0f}")
        col2.metric("Average Sales", f"{average_sales:,.0f}")
        col3.metric("Total Records", len(filtered_df))

        if not filtered_df.empty:
            product_sales = (
                filtered_df.groupby("Product", as_index=False)["Sales"]
                .sum()
            )
            fig = px.bar(
                product_sales,
                x="Product",
                y="Sales",
                title="Sales by Product"
            )
            st.plotly_chart(fig, use_container_width=True)

            region_sales = (
                filtered_df.groupby("Region", as_index=False)["Sales"]
                .sum()
            )
            fig2 = px.pie(
                region_sales,
                names="Region",
                values="Sales",
                title="Sales Distribution by Region"
            )
            st.plotly_chart(fig2, use_container_width=True)

            st.subheader("Filtered Sales Records")
            st.dataframe(filtered_df, use_container_width=True)
        else:
            st.warning("No records match the selected filters.")
else:
    st.info("Please upload a CSV file to begin.")
