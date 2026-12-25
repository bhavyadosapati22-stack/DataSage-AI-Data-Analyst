
import streamlit as st
import pandas as pd
import ollama

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="DataSage | AI Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1b, #11152b);
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #10152b;
    border-right: 1px solid #29234f;
}

h1, h2, h3 {
    color: #f1f5f9 !important;
}

p, label {
    color: #cbd5e1;
}

.metric-card {
    background: linear-gradient(135deg, #191d3d, #27204b);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #5141a5;
    text-align: center;
}

.metric-title {
    color: #a5b4fc;
    font-size: 14px;
}

.metric-value {
    color: #ffffff;
    font-size: 30px;
    font-weight: bold;
}

.section-card {
    background-color: #151b32;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #292f50;
}

.stButton button {
    background: linear-gradient(90deg, #6d45d9, #3978e8);
    color: white;
    border: none;
    border-radius: 8px;
}

.stDownloadButton button {
    background: linear-gradient(90deg, #6d45d9, #3978e8);
    color: white;
    border-radius: 8px;
}
/* AI Chat Input Fix */

[data-testid="stChatInput"] textarea {
    color: #111827 !important;
    background-color: #ffffff !important;
    caret-color: #6d45d9 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 2px solid #7655d9 !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("📊 DataSage")
    st.caption("YOUR AI DATA ANALYST")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "📈 Data Analysis",
            "📊 Visualisation",
            "🔍 Data Quality",
            "🤖 AI Assistant"
        ]
    )

    st.divider()
    st.markdown("### About DataSage")
    st.write("An AI-powered platform for analysing datasets.")
    st.caption("Powered by Python, Pandas and Ollama")

# ---------------- MAIN HEADER ----------------

st.title("📊 DataSage")
st.caption("Transform your data into meaningful insights.")

st.divider()

# ---------------- DATASET UPLOAD ----------------

uploaded_file = st.file_uploader(
    "📂 Upload your dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        if df.empty:
            st.warning("The uploaded dataset is empty.")
            st.stop()

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        st.success(f"Dataset loaded: {uploaded_file.name}")

        # ---------------- DASHBOARD ----------------

        if page == "🏠 Dashboard":

            st.subheader("Welcome to your Dashboard")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">TOTAL ROWS</div>
                    <div class="metric-value">{df.shape[0]}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">TOTAL COLUMNS</div>
                    <div class="metric-value">{df.shape[1]}</div>
                </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">MISSING VALUES</div>
                    <div class="metric-value">{int(df.isnull().sum().sum())}</div>
                </div>
                """, unsafe_allow_html=True)

            st.write("")
            st.subheader("📋 Dataset Preview")
            st.dataframe(df.head(), use_container_width=True)

            st.subheader("💡 Quick Insights")

            if numeric_columns:
                for column in numeric_columns:
                    st.write(
                        f"**{column}:** Average = "
                        f"{df[column].mean():.2f}"
                    )

            else:
                st.info("No numeric columns found.")

        # ---------------- DATA ANALYSIS ----------------

        elif page == "📈 Data Analysis":

            st.subheader("📈 Statistical Analysis")

            st.dataframe(
                df.describe(include="all").transpose(),
                use_container_width=True
            )

            st.subheader("💡 Automatic Data Insights")

            if numeric_columns:
                for column in numeric_columns:

                    st.write(f"### {column}")
                    st.write(f"Highest value: {df[column].max()}")
                    st.write(f"Lowest value: {df[column].min()}")
                    st.write(f"Average value: {df[column].mean():.2f}")

            else:
                st.info("No numeric columns available.")

        # ---------------- VISUALISATION ----------------

        elif page == "📊 Visualisation":

            st.subheader("📊 Data Visualisation")

            if numeric_columns:

                selected_column = st.selectbox(
                    "Choose a numeric column",
                    numeric_columns
                )

                category_columns = df.select_dtypes(
                    exclude="number"
                ).columns.tolist()

                if category_columns:

                    selected_category = st.selectbox(
                        "Choose a category",
                        category_columns
                    )

                    chart_data = df.groupby(
                        selected_category
                    )[selected_column].sum()

                    st.bar_chart(chart_data)

                else:
                    st.line_chart(df[selected_column])

            else:
                st.info("No numeric columns available for charts.")

        # ---------------- DATA QUALITY ----------------

        elif page == "🔍 Data Quality":

            st.subheader("🔍 Data Quality Checker")

            missing_values = df.isnull().sum()

            quality_report = pd.DataFrame({
                "Column": df.columns,
                "Missing Values": missing_values.values,
                "Data Type": df.dtypes.astype(str).values
            })

            st.dataframe(
                quality_report,
                use_container_width=True
            )

            total_missing = int(missing_values.sum())

            st.metric("Total Missing Values", total_missing)

            if total_missing == 0:
                st.success("No missing values found!")
            else:
                st.warning("Missing values detected in the dataset.")

        # ---------------- AI ASSISTANT ----------------

        elif page == "🤖 AI Assistant":

            st.subheader("🤖 Ask DataSage")
            st.write("Ask questions and get answers from your actual dataset.")

            if "messages" not in st.session_state:
                st.session_state.messages = []

            if st.button("Clear Chat"):
                st.session_state.messages = []
                st.rerun()

            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])

            user_question = st.chat_input(
                "Ask anything about your dataset..."
            )

            if user_question:

                st.session_state.messages.append({
                    "role": "user",
                    "content": user_question
                })

                with st.chat_message("user"):
                    st.write(user_question)

                with st.chat_message("assistant"):

                    with st.spinner("DataSage is analysing your data..."):

                        question = user_question.lower().strip()
                        answer = None

                        # Identify columns mentioned in the question
                        numeric_columns = df.select_dtypes(
                            include="number"
                        ).columns.tolist()

                        text_columns = df.select_dtypes(
                            exclude="number"
                        ).columns.tolist()

                        matched_numeric = next(
                            (
                                col for col in numeric_columns
                                if col.lower() in question
                            ),
                            None
                        )

                        matched_text = next(
                            (
                                col for col in text_columns
                                if col.lower() in question
                            ),
                            None
                        )

                        # 1. Dataset row and column count
                        if any(word in question for word in [
                            "how many rows", "number of rows",
                            "total rows", "how many records"
                        ]):
                            answer = f"Your dataset contains {df.shape[0]} rows."

                        elif any(word in question for word in [
                            "how many columns", "number of columns",
                            "total columns"
                        ]):
                            answer = f"Your dataset contains {df.shape[1]} columns."

                        # 2. Missing values
                        elif "missing" in question or "null" in question:
                            total_missing = int(df.isnull().sum().sum())
                            answer = (
                                f"Your dataset contains {total_missing} missing values.\n\n"
                                f"{df.isnull().sum().to_dict()}"
                            )

                        # 3. Unique values
                        elif "unique" in question or "distinct" in question:
                            if matched_text:
                                count = df[matched_text].nunique()
                                answer = (
                                    f"There are {count} unique values "
                                    f"in {matched_text}."
                                )
                            else:
                                answer = (
                                    "Please mention the category column "
                                    "whose unique values you want to count."
                                )

                        # 4. Count products or categories
                        elif any(word in question for word in [
                            "how many", "count"
                        ]) and any(word in question for word in [
                            "products", "items", "categories"
                        ]):
                            category_column = matched_text

                            if category_column is None and text_columns:
                                category_column = text_columns[0]

                            if category_column:
                                count = df[category_column].nunique()
                                answer = (
                                    f"There are {count} different values "
                                    f"in {category_column}."
                                )
                            else:
                                answer = f"Your dataset has {len(df)} rows."

                        # 5. Highest value
                        elif any(word in question for word in [
                            "highest", "maximum", "largest", "most"
                        ]):
                            column = matched_numeric

                            if column is None and len(numeric_columns) == 1:
                                column = numeric_columns[0]

                            if column:
                                valid_data = df[column].dropna()

                                if not valid_data.empty:
                                    index = valid_data.idxmax()
                                    row = df.loc[index]
                                    answer = (
                                        f"Highest {column}: {row[column]}\n\n"
                                        f"Corresponding record:\n{row.to_dict()}"
                                    )
                                else:
                                    answer = f"No valid values found in {column}."
                            else:
                                answer = (
                                    "Please mention the numeric column "
                                    "you want me to check."
                                )

                        # 6. Lowest value
                        elif any(word in question for word in [
                            "lowest", "minimum", "smallest", "least"
                        ]):
                            column = matched_numeric

                            if column is None and len(numeric_columns) == 1:
                                column = numeric_columns[0]

                            if column:
                                valid_data = df[column].dropna()

                                if not valid_data.empty:
                                    index = valid_data.idxmin()
                                    row = df.loc[index]
                                    answer = (
                                        f"Lowest {column}: {row[column]}\n\n"
                                        f"Corresponding record:\n{row.to_dict()}"
                                    )
                                else:
                                    answer = f"No valid values found in {column}."
                            else:
                                answer = (
                                    "Please mention the numeric column "
                                    "you want me to check."
                                )

                        # 7. Total / sum
                        elif any(word in question for word in [
                            "total", "sum"
                        ]):
                            column = matched_numeric

                            if column is None and len(numeric_columns) == 1:
                                column = numeric_columns[0]

                            if column:
                                answer = (
                                    f"Total {column}: "
                                    f"{df[column].sum():,.2f}"
                                )
                            else:
                                answer = (
                                    "Please mention the numeric column "
                                    "for the total calculation."
                                )

                        # 8. Average
                        elif any(word in question for word in [
                            "average", "mean"
                        ]):
                            column = matched_numeric

                            if column is None and len(numeric_columns) == 1:
                                column = numeric_columns[0]

                            if column:
                                average = df[column].mean()
                                answer = (
                                    f"Average {column}: {average:,.2f}"
                                )
                            else:
                                answer = (
                                    "Please mention the numeric column "
                                    "for the average calculation."
                                )

                        # 9. AI explanation for other questions
                        if answer is None:

                            data_context = f"""
                            Dataset columns: {df.columns.tolist()}

                            Dataset preview:
                            {df.head(10).to_string()}

                            Statistical summary:
                            {df.describe().to_string()
                             if numeric_columns else 'No numeric data available.'}

                            Total rows: {df.shape[0]}
                            Total columns: {df.shape[1]}
                            Total missing values: {int(df.isnull().sum().sum())}
                            """

                            try:
                                response = ollama.chat(
                                    model="llama3.2:1b",
                                    messages=[
                                        {
                                            "role": "system",
                                            "content": (
                                                "You are DataSage, an AI data analyst. "
                                                "Explain the supplied dataset clearly. "
                                                "Do not invent statistics. "
                                                "If information is unavailable, say so."
                                            )
                                        },
                                        {
                                            "role": "user",
                                            "content": (
                                                data_context
                                                + "\n\nQuestion: "
                                                + user_question
                                            )
                                        }
                                    ]
                                )

                                answer = response["message"]["content"]

                            except Exception as e:
                                answer = (
                                    "I couldn't connect to the AI model. "
                                    "Please check whether Ollama is running. "
                                    f"Details: {e}"
                                )

                        st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

        # ---------------- DOWNLOAD REPORT ----------------

        st.divider()
        st.subheader("📥 Download Analysis Report")

        report = df.describe(include="all").to_csv()

        st.download_button(
            label="Download Analysis Report",
            data=report,
            file_name="DataSage_Report.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")

else:
    st.info("👆 Upload a CSV or Excel dataset to get started.")
