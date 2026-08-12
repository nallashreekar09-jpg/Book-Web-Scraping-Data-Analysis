import streamlit as st
import pandas as pd

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Book Analytics Dashboard",
    page_icon="📚",
    layout="wide"
)

# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv("books_dataset.csv")

# ============================================================
# DATA QUALITY CALCULATIONS
# ============================================================

total_records = len(df)

missing_values = int(df.isnull().sum().sum())

duplicate_records = int(df.duplicated().sum())

complete_records = total_records - duplicate_records

# ============================================================
# PREMIUM DASHBOARD STYLE
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        opacity: 0.75;
        margin-bottom: 25px;
    }

    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
    }

    div[data-testid="stMetricLabel"] {
        font-size: 15px;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        font-size: 30px;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("📚 Book Analytics")

page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "Book Data",
        "Top Rated Books",
        "About Project"
    ]
)

# ============================================================
# DASHBOARD PAGE
# ============================================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">📚 Book Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Interactive analysis of books collected through web scraping.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "📚 Total Books",
            len(df)
        )

    with col2:
        st.metric(
            "💰 Average Price",
            f"£{df['Price'].mean():.2f}"
        )

    with col3:
        st.metric(
            "⭐ Average Rating",
            f"{df['Rating'].mean():.2f}/5"
        )

    with col4:
        st.metric(
            "🏆 Highest Rating",
            f"{df['Rating'].max()}/5"
        )

    st.divider()

    # PROJECT OVERVIEW

    st.subheader("📊 Project Overview")

    overview_col1, overview_col2 = st.columns(2)

    with overview_col1:
        st.info(
            """
            **📚 Dataset**

            This dashboard analyzes books collected
            through web scraping.

            The dataset contains book titles, prices,
            availability, ratings, and price categories.
            """
        )

    with overview_col2:
        st.success(
            """
            **🎯 Analysis Features**

            • Price analysis
            • Rating distribution
            • Price category analysis
            • Interactive filtering
            • Book search
            • Top-rated books
            """
        )

    st.divider()

    # PRICE CATEGORY ANALYSIS

    st.subheader("💰 Price Category Analysis")

    price_counts = df["Price Category"].value_counts()

    st.bar_chart(price_counts)

    # CATEGORY SUMMARY

    st.subheader("🏷️ Price Category Summary")

    category_summary = (
        df["Price Category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Number of Books")
    )

    st.dataframe(
        category_summary,
        width="stretch"
    )

    # PRICE DISTRIBUTION

    st.subheader("💷 Book Price Distribution")

    price_distribution = (
        df["Price"]
        .round(0)
        .value_counts()
        .sort_index()
    )

    st.line_chart(price_distribution)

    # PRICE SUMMARY

    st.subheader("💵 Price Summary")

    price_summary = pd.DataFrame(
        {
            "Statistic": [
                "Minimum Price",
                "Average Price",
                "Maximum Price"
            ],
            "Value": [
                f"£{df['Price'].min():.2f}",
                f"£{df['Price'].mean():.2f}",
                f"£{df['Price'].max():.2f}"
            ]
        }
    )

    st.dataframe(
        price_summary,
        width="stretch"
    )

    # RATING DISTRIBUTION

    st.subheader("⭐ Rating Distribution")

    rating_counts = (
        df["Rating"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(rating_counts)

    # RATING SUMMARY

    st.subheader("⭐ Rating Summary")

    rating_summary = (
        df["Rating"]
        .value_counts()
        .sort_index()
        .rename_axis("Rating")
        .reset_index(name="Number of Books")
    )

    st.dataframe(
        rating_summary,
        width="stretch"
    )

    # TOP RATED PREVIEW

    st.subheader("🏆 Top Rated Books Preview")

    top_books_preview = (
        df.sort_values(
            by=["Rating", "Price"],
            ascending=[False, True]
        )
        .head(5)
    )

    st.dataframe(
        top_books_preview[
            [
                "Title",
                "Price",
                "Rating",
                "Price Category"
            ]
        ],
        width="stretch"
    )

# ============================================================
# BOOK DATA PAGE
# ============================================================

elif page == "Book Data":

    st.title("📖 Book Data")

    st.write(
        "Search and filter the complete book dataset."
    )

    # DOWNLOAD DATASET

    st.subheader("📥 Download Dataset")

    complete_csv = df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Complete Dataset",
        data=complete_csv,
        file_name="books_dataset.csv",
        mime="text/csv"
    )

    st.divider()

    # SEARCH

    search = st.text_input(
        "🔎 Search for a book",
        placeholder="Type a book title..."
    )

    # PRICE CATEGORY

    price_category = st.selectbox(
        "🏷️ Price Category",
        [
            "All Categories",
            "Budget",
            "Moderate",
            "Expensive"
        ]
    )

    # RATING FILTER

    rating_filter = st.multiselect(
        "⭐ Rating",
        options=sorted(df["Rating"].unique()),
        default=sorted(df["Rating"].unique())
    )

    # PRICE RANGE

    price_range = st.slider(
        "💰 Price Range",
        min_value=0.0,
        max_value=float(df["Price"].max()),
        value=(
            0.0,
            float(df["Price"].max())
        ),
        step=1.0
    )

    min_price = price_range[0]
    max_price = price_range[1]

    # APPLY FILTERS

    filtered_df = df[
        (df["Price"] >= min_price) &
        (df["Price"] <= max_price) &
        (df["Rating"].isin(rating_filter))
    ]

    if price_category != "All Categories":

        filtered_df = filtered_df[
            filtered_df["Price Category"] == price_category
        ]

    if search:

        filtered_df = filtered_df[
            filtered_df["Title"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # FILTERED STATISTICS

    stat1, stat2, stat3 = st.columns(3)

    with stat1:

        if len(filtered_df) > 0:
            st.metric(
                "💰 Minimum Price",
                f"£{filtered_df['Price'].min():.2f}"
            )
        else:
            st.metric(
                "💰 Minimum Price",
                "N/A"
            )

    with stat2:

        if len(filtered_df) > 0:
            st.metric(
                "📈 Average Price",
                f"£{filtered_df['Price'].mean():.2f}"
            )
        else:
            st.metric(
                "📈 Average Price",
                "N/A"
            )

    with stat3:

        if len(filtered_df) > 0:
            st.metric(
                "💎 Maximum Price",
                f"£{filtered_df['Price'].max():.2f}"
            )
        else:
            st.metric(
                "💎 Maximum Price",
                "N/A"
            )

    st.write(
        f"Showing {len(filtered_df)} of {len(df)} books"
    )

    # FILTERED RATING CHART

    st.subheader("📊 Filtered Rating Distribution")

    if len(filtered_df) > 0:

        filtered_rating_counts = (
            filtered_df["Rating"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(
            filtered_rating_counts
        )

    else:

        st.warning(
            "No books match the selected filters."
        )

    # FILTERED DATA

    st.subheader("📖 Filtered Book Data")

    st.dataframe(
        filtered_df,
        width="stretch"
    )

    # DOWNLOAD FILTERED DATA

    st.subheader("📥 Download Filtered Data")

    csv_data = filtered_df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Filtered Data",
        data=csv_data,
        file_name="filtered_books.csv",
        mime="text/csv"
    )

# ============================================================
# TOP RATED BOOKS PAGE
# ============================================================

elif page == "Top Rated Books":

    st.title("🏆 Top 10 Rated Books")

    st.write(
        "The highest-rated books in the dataset."
    )

    # CREATE TOP RATED DATA

    top_rated = (
        df.sort_values(
            by=["Rating", "Price"],
            ascending=[False, True]
        )
        .head(10)
    )

    # DISPLAY

    st.dataframe(
        top_rated[
            [
                "Title",
                "Price",
                "Rating",
                "Price Category"
            ]
        ],
        width="stretch"
    )

    # DOWNLOAD

    st.subheader("📥 Download Top Rated Books")

    top_rated_csv = top_rated.to_csv(
        index=False
    )

    st.download_button(
        label="⬇️ Download Top Rated Books",
        data=top_rated_csv,
        file_name="top_rated_books.csv",
        mime="text/csv"
    )

# ============================================================
# ABOUT PROJECT PAGE
# ============================================================

elif page == "About Project":

    st.title("ℹ️ About This Project")

    st.write(
        """
        This project is a complete **Web Scraping and Data Analysis
        Dashboard** built using Python.
        """
    )

    st.divider()

    # PROJECT DESCRIPTION

    st.subheader("📚 Project Description")

    st.write(
        """
        The project collects book information from an online
        bookstore using web scraping techniques.

        The collected information is cleaned, organized,
        analyzed and displayed through an interactive
        Streamlit dashboard.
        """
    )

    # ========================================================
    # PROJECT STATISTICS
    # ========================================================

    st.subheader("📊 Project Statistics")

    stat_col1, stat_col2, stat_col3 = st.columns(3)

    with stat_col1:
        st.metric(
            "📚 Total Books",
            len(df)
        )

    with stat_col2:
        st.metric(
            "📋 Total Columns",
            len(df.columns)
        )

    with stat_col3:
        st.metric(
            "💰 Average Price",
            f"£{df['Price'].mean():.2f}"
        )

    stat_col4, stat_col5 = st.columns(2)

    with stat_col4:
        st.metric(
            "⭐ Average Rating",
            f"{df['Rating'].mean():.2f}/5"
        )

    with stat_col5:
        st.metric(
            "🏆 Highest Rating",
            f"{df['Rating'].max()}/5"
        )

    st.divider()

    # ========================================================
    # DATA QUALITY
    # ========================================================

    st.subheader("🔍 Data Quality")

    quality_col1, quality_col2 = st.columns(2)

    with quality_col1:

        st.metric(
            "📚 Total Records",
            total_records
        )

        st.metric(
            "⚠️ Missing Values",
            missing_values
        )

    with quality_col2:

        st.metric(
            "🔁 Duplicate Records",
            duplicate_records
        )

        st.metric(
            "✅ Complete Records",
            complete_records
        )

    # DATA QUALITY STATUS

    if missing_values == 0 and duplicate_records == 0:

        st.success(
            "✅ Excellent! The dataset contains no missing "
            "values or duplicate records."
        )

    elif missing_values == 0:

        st.info(
            f"ℹ️ No missing values were found, but "
            f"{duplicate_records} duplicate record(s) exist."
        )

    elif duplicate_records == 0:

        st.warning(
            f"⚠️ {missing_values} missing value(s) were found."
        )

    else:

        st.warning(
            f"⚠️ The dataset contains {missing_values} "
            f"missing value(s) and {duplicate_records} "
            f"duplicate record(s)."
        )

    st.divider()

    # ========================================================
    # TECHNOLOGIES
    # ========================================================

    st.subheader("🛠️ Technologies Used")

    tech_col1, tech_col2, tech_col3 = st.columns(3)

    with tech_col1:
        st.info(
            """
            **🐍 Python**

            Main programming language
            used for scraping and analysis.
            """
        )

    with tech_col2:
        st.info(
            """
            **🌐 BeautifulSoup**

            Used to extract book information
            from HTML pages.
            """
        )

    with tech_col3:
        st.info(
            """
            **📊 Pandas**

            Used for data cleaning,
            processing and analysis.
            """
        )

    tech_col4, tech_col5, tech_col6 = st.columns(3)

    with tech_col4:
        st.info(
            """
            **📡 Requests**

            Used to send HTTP requests
            and collect webpage content.
            """
        )

    with tech_col5:
        st.info(
            """
            **📈 Streamlit**

            Used to create the interactive
            analytics dashboard.
            """
        )

    with tech_col6:
        st.info(
            """
            **📁 CSV**

            Used to store and manage
            the scraped book dataset.
            """
        )

    st.divider()

    # ========================================================
    # DATASET INFORMATION
    # ========================================================

    st.subheader("📁 Dataset Information")

    info_col1, info_col2, info_col3 = st.columns(3)

    with info_col1:
        st.metric(
            "📚 Total Records",
            len(df)
        )

    with info_col2:
        st.metric(
            "📋 Total Columns",
            len(df.columns)
        )

    with info_col3:
        st.metric(
            "⭐ Highest Rating",
            f"{df['Rating'].max()}/5"
        )

    st.divider()

    # ========================================================
    # PROJECT OBJECTIVES
    # ========================================================

    st.subheader("🎯 Project Objectives")

    st.markdown(
        """
        1. 🕷️ Collect book data using web scraping.

        2. 🧹 Clean and organize the collected data.

        3. 📊 Perform exploratory data analysis.

        4. 💰 Analyze book prices and price categories.

        5. ⭐ Analyze book ratings.

        6. 🏆 Identify the highest-rated books.

        7. 🔎 Provide interactive search and filtering.

        8. 📥 Allow users to download the analyzed data.

        9. 📈 Present the results through an interactive dashboard.
        """
    )

    st.divider()

    # ========================================================
    # PROJECT WORKFLOW
    # ========================================================

    st.subheader("🔄 Project Workflow")

    st.success(
        """
        **Web Scraping**
        ↓
        **Data Collection**
        ↓
        **Data Cleaning**
        ↓
        **Excel / CSV Storage**
        ↓
        **Data Analysis**
        ↓
        **Visualization**
        ↓
        **Streamlit Dashboard**
        """
    )

    st.divider()

    # ========================================================
    # PROJECT REPORT
    # ========================================================

    st.subheader("📥 Project Report")

    report_text = f"""
BOOK ANALYTICS PROJECT REPORT
==============================

PROJECT
-------
Book Analytics Dashboard

DATASET
-------
Total Records: {len(df)}
Total Columns: {len(df.columns)}

PRICE ANALYSIS
--------------
Minimum Price: £{df['Price'].min():.2f}
Average Price: £{df['Price'].mean():.2f}
Maximum Price: £{df['Price'].max():.2f}

RATING ANALYSIS
---------------
Average Rating: {df['Rating'].mean():.2f}/5
Highest Rating: {df['Rating'].max()}/5

DATA QUALITY
------------
Missing Values: {missing_values}
Duplicate Records: {duplicate_records}
Complete Records: {complete_records}

TOP RATED BOOKS
---------------
"""

    # IMPORTANT:
    # Create top-rated books here as well.
    # This fixes the previous "top_rated is not defined" error.

    top_rated_report = (
        df.sort_values(
            by=["Rating", "Price"],
            ascending=[False, True]
        )
        .head(10)
    )

    for index, row in top_rated_report.iterrows():

        report_text += (
            f"{row['Title']} | "
            f"Rating: {row['Rating']}/5 | "
            f"Price: £{row['Price']:.2f}\n"
        )

    report_text += """
TECHNOLOGIES USED
-----------------
Python
Requests
BeautifulSoup
Pandas
Matplotlib
OpenPyXL
Streamlit

PROJECT OBJECTIVES
------------------
1. Web scraping
2. Data collection
3. Data cleaning
4. Data analysis
5. Data visualization
6. Interactive dashboard development

PROJECT STATUS
--------------
Completed Successfully
"""

    st.download_button(
        label="📥 Download Project Report",
        data=report_text,
        file_name="book_analytics_project_report.txt",
        mime="text/plain"
    )

    st.divider()

    # ========================================================
    # PROJECT OUTCOME
    # ========================================================

    st.subheader("🎓 Project Outcome")

    st.write(
        """
        This project demonstrates practical skills in:

        • Python programming
        • Web scraping
        • Data cleaning
        • Data analysis
        • Data visualization
        • Interactive dashboard development
        • Working with real-world datasets
        """
    )

    st.success(
        "✅ Web Scraping & Book Analytics Project completed successfully!"
    )

# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        padding: 20px 0;
        opacity: 0.7;
        font-size: 14px;
    ">
        📚 Book Analytics Dashboard
        <br>
        Built with Python • Pandas • Streamlit
        <br>
        Web Scraping & Data Analysis Project
    </div>
    """,
    unsafe_allow_html=True
)