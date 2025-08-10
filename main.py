# Pasted_Text_1753394133680_corrected.txt

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from wordcloud import WordCloud
import numpy as np

# Set page config as the first command
st.set_page_config(page_title="Healthcare Insights Dashboard",
                   page_icon="⚕️",
                   layout="wide",
                   initial_sidebar_state="expanded")

# - Header Banner -
st.markdown("""
<div style="background: linear-gradient(90deg, #2C3E50 0%, #3498DB 100%);color: white;padding: 1.5rem;border-radius: 16px;text-align: center;font-size: 2em;font-weight: bold;box-shadow: 0 6px 18px rgba(0,0,0,0.1);
margin-bottom: 1.5rem;text-shadow: 0px 1px 3px rgba(0,0,0,0.3);">⚕️ Healthcare Insights Dashboard</div>
""", unsafe_allow_html=True)

# - Enhanced Custom CSS for Better Styling -
st.markdown("""
<style>
/* Background and font */
.main {
    background: linear-gradient(135deg, #f5f7fa 0%, #e4edf5 100%);
    color: #2C3E50;
    font-family: 'Segoe UI', sans-serif;
}
/* Container padding */
.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 1.5rem;
    max-width: 100%;
}
/* Headings */
h1, h2, h3, h4 {
    color: #2C3E50;
    font-weight: 700;
    letter-spacing: -0.5px;
    text-shadow: 0px 1px 1px rgba(0,0,0,0.05);
    text-align: center;
    margin-bottom: 1rem;
}
/* Metric Cards - Glassmorphism Style with reduced opacity */
.stMetric {
    background: rgba(255, 255, 255, 0.4); /* Reduced opacity from 0.7 to 0.4 */
    backdrop-filter: blur(10px);
    border-radius: 16px;
    border: 1px solid rgba(224, 230, 237, 0.7); /* Slightly transparent border */
    padding: 16px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.stMetric:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}
.stMetric-label {
    color: #2C3E50;
    font-weight: 600;
}
.stMetric-value {
    color: #1A365D;
    font-weight: 700;
    font-size: 1.8rem;
}
/* Plotly charts container */
.js-plotly-plot .plotly .modebar {
    background-color: rgba(255, 255, 255, 0.9) !important;
    border-radius: 8px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
}
/* Sidebar Styling */
.sidebar .sidebar-content {
    background: linear-gradient(to bottom, #2C3E50, #1a2530) !important;
    color: white;
    padding-top: 1rem;
}
.sidebar-title {
    font-size: 1.3em;
    font-weight: 600;
    color: #ECF0F1;
    margin-bottom: 0.8rem;
    text-align: center;
    border-bottom: 2px solid #3498DB;
    padding-bottom: 0.5rem;
}
.css-1lcbmhc, .css-1d391kg {
    padding: 1rem 1rem 2rem;
}
/* Selectbox & Uploaders */
.stSelectbox > div > div {
    border: 1.5px solid #3498DB;
    border-radius: 10px;
    background-color: rgba(248, 249, 250, 0.9); /* Slightly transparent background */
    font-weight: 500;
}
.stFileUploader label {
    font-weight: 600;
    color: #ECF0F1; /* Light color for better contrast on dark sidebar */
}
/* Button Styling */
.stButton>button {
    background-color: #3498DB;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 0.6em 1.2em;
    font-weight: 600;
    box-shadow: 0 4px 14px rgba(52, 152, 219, 0.3);
    transition: all 0.2s ease;
}
.stButton>button:hover {
    background-color: #2980B9;
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(52, 152, 219, 0.4);
}
/* Footer */
.footer {
    font-size: 14px;
    color: #7F8C8D;
    text-align: center;
    margin-top: 2.5rem;
    padding: 1.2rem 0;
    border-top: 1px solid #ECF0F1;
}
.footer a {
    color: #3498DB;
    text-decoration: none;
    font-weight: 600;
}
.footer a:hover {
    text-decoration: underline;
}
/* Info/Warn boxes */
.stAlert {
    border-radius: 12px;
    border: none;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
    background-color: rgba(255, 255, 255, 0.6); /* Semi-transparent background */
}
/* Accordion / Expander */
.streamlit-expanderHeader {
    background-color: rgba(255, 255, 255, 0.5); /* Semi-transparent header */
    border-radius: 12px 12px 0 0;
}
.streamlit-expanderContent {
    background-color: rgba(255, 255, 255, 0.3); /* More transparent content */
    border-radius: 0 0 12px 12px;
}
.streamlit-expander {
    border: 1px solid rgba(214, 219, 223, 0.7); /* Semi-transparent border */
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    margin-bottom: 1rem;
}
/* Columns gap */
.css-1v3fvcr {
    gap: 1.5rem !important;
}
/* Divider */
hr {
    border: 0;
    height: 1px;
    background: linear-gradient(to right, rgba(0,0,0,0), rgba(127, 140, 141, 0.3), rgba(0,0,0,0));
    margin: 1.5rem 0;
}
/* Slider styling */
.stSlider .st-bq {
    background-color: #CBD5E0;
}
.stSlider .st-br {
    background-color: #3498DB;
}
</style>
""", unsafe_allow_html=True)

# - Data Handling Functions -
@st.cache_data(show_spinner=False)
def clean_data(data):
    """Cleans and validates the healthcare dataset."""
    try:
        required_columns = [
            "Date of Admission", "Discharge Date", "Age",
            "Gender", "Medical Condition", "Medication"
        ]
        missing_cols = [col for col in required_columns if col not in data.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {', '.join(missing_cols)}")

        # --- NEW: Clean and convert Age column ---
        # Attempt to convert 'Age' to numeric, coercing errors to NaN
        initial_age_rows = len(data)
        data['Age'] = pd.to_numeric(data['Age'], errors='coerce')
        # Drop rows where Age is NaN after conversion
        data = data.dropna(subset=['Age'])
        # Optional: Drop rows with negative ages if they are considered invalid
        # data = data[data['Age'] >= 0]
        # Optional: Inform user about dropped rows due to Age
        age_dropped = initial_age_rows - len(data)
        if age_dropped > 0:
            st.warning(f"🧹 Dropped {age_dropped} rows due to invalid or missing Age values.")

        # Convert dates
        data['Date of Admission'] = pd.to_datetime(data['Date of Admission'], errors='coerce')
        data['Discharge Date'] = pd.to_datetime(data['Discharge Date'], errors='coerce')

        # Drop invalid date rows
        initial_rows = len(data)
        data = data.dropna(subset=['Date of Admission', 'Discharge Date'])
        if (dropped := initial_rows - len(data)) > 0:
            st.warning(f"🧹 Dropped {dropped} rows due to invalid dates.")

        # Calculate Length of Stay
        data['Length of Stay (Days)'] = (data['Discharge Date'] - data['Date of Admission']).dt.days

        # Filter non-negative stays
        initial_rows = len(data)
        data = data[data['Length of Stay (Days)'] >= 0]
        if (dropped := initial_rows - len(data)) > 0:
            st.warning(f"🧹 Dropped {dropped} rows due to negative length of stay.")

        # Clean string columns
        for col in ['Medical Condition', 'Medication']:
            data[col] = data[col].fillna("Unknown").astype(str).str.strip()
        data['Gender'] = data['Gender'].astype(str).str.strip()

        if 'Test Results' in data.columns:
            data['Test Results'] = data['Test Results'].fillna("Unknown").astype(str).str.strip()

        return data.reset_index(drop=True)
    except Exception as e:
        st.error(f"❌ Error during data cleaning: {e}")
        return None


@st.cache_data(show_spinner=False)
def load_data(uploaded_file):
    """Loads data from uploaded file or fallback to default."""
    if uploaded_file is not None:
        try:
            with st.spinner("🔄 Processing uploaded file..."):
                data = pd.read_csv(uploaded_file)
                cleaned_data = clean_data(data)
                if cleaned_data is not None:
                    st.success("✅ File uploaded and cleaned successfully!")
                    return cleaned_data
        except Exception as e:
            st.error(f"❗ Error reading uploaded file: {e}")
            return None
    else:
        # Try loading default dataset
        try:
            with st.spinner("📦 Loading default dataset..."):
                data = pd.read_csv("cleaned_healthcare_data.csv")
                cleaned_data = clean_data(data)
                if cleaned_data is not None:
                    st.info("ℹ️ Loaded default dataset for demonstration.")
                    return cleaned_data
        except FileNotFoundError:
            st.warning("📁 No file uploaded and default `cleaned_healthcare_data.csv` not found.")
            return None
        except Exception as e:
            st.error(f"❗ Error loading default file: {e}")
            return None

# - Sidebar Configuration -
st.sidebar.markdown("<div class='sidebar-title'>⚙️ Dashboard Setup</div>", unsafe_allow_html=True)
with st.sidebar:
    st.markdown("Upload your healthcare dataset to begin analysis.")
    uploaded_file = st.file_uploader("📁 Upload CSV", type=["csv"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### 🔍 Navigate Analysis")
    analysis_option = st.selectbox(
        "Choose Module",
        options=[
            "Overview", "Patient Demographics", "Medical Conditions",
            "Timeline Analysis", "Treatment Analysis", "Length of Stay Analysis"
        ],
        label_visibility="collapsed"
    )
    st.markdown("---")

# - Main Dashboard Logic -
data = load_data(uploaded_file)

if data is not None:
    # 1. Overview Dashboard
    if analysis_option == "Overview":
        st.markdown("## 📊 Overview Dashboard")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(label="🫀 Total Patients", value=f"{len(data):,}")
        with col2:
            # This line should now work if Age is correctly cleaned
            st.metric(label="🧓 Avg Age", value=f"{data['Age'].mean():.1f} yrs")
        with col3:
            st.metric(label="🛏️ Avg Stay", value=f"{data['Length of Stay (Days)'].mean():.1f} days")
        with col4:
            st.metric(label="🩺 Unique Conditions", value=data['Medical Condition'].nunique())

        st.markdown("### 📈 Distribution Summary")
        fig = go.Figure()
        fig.add_trace(go.Box(
            y=data['Age'],
            name="Age",
            boxmean='sd',
            marker_color='#3498DB',
            boxpoints='outliers'
        ))
        fig.add_trace(go.Box(
            y=data['Length of Stay (Days)'],
            name="Length of Stay",
            boxmean='sd',
            marker_color='#E74C3C',
            boxpoints='outliers'
        ))
        fig.update_layout(
            title="Age and Length of Stay: Distribution & Outliers",
            yaxis_title="Value",
            height=500,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    # 2. Patient Demographics
    elif analysis_option == "Patient Demographics":
        st.markdown("## 👥 Patient Demographics")
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("### 🎂 Age Distribution")
            fig_hist = px.histogram(
                data,
                x='Age',
                nbins=min(40, int(np.sqrt(len(data)))),
                color_discrete_sequence=['#2ECC71'],
                marginal='box'
            )
            fig_hist.update_layout(bargap=0.1, yaxis_title="Count")
            st.plotly_chart(fig_hist, use_container_width=True)
        with col2:
            st.markdown("### 👤 Gender Distribution")
            gender_counts = data['Gender'].value_counts()
            fig_pie = px.pie(
                values=gender_counts.values,
                names=gender_counts.index,
                color_discrete_sequence=px.colors.qualitative.Set2,
                hole=0.4
            )
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_pie, use_container_width=True)

    # 3. Medical Conditions
    elif analysis_option == "Medical Conditions":
        st.markdown("## 🦠 Medical Conditions Insights")
        top_n = st.slider("Top N Conditions to Display", min_value=5, max_value=20,
                          value=min(10, data['Medical Condition'].nunique()))
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"### 📋 Top {top_n} Medical Conditions")
            condition_counts = data['Medical Condition'].value_counts().head(top_n)
            fig_bar = px.bar(
                x=condition_counts.values,
                y=condition_counts.index,
                orientation='h',
                color_discrete_sequence=['#9B59B6']
            )
            fig_bar.update_layout(
                xaxis_title="Count",
                yaxis_title="Condition",
                yaxis=dict(autorange="reversed")
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        with col2:
            st.markdown("### ☁️ Condition Word Cloud")
            text = ' '.join([c for c in data['Medical Condition'] if c.lower() != 'unknown'])
            if text.strip():
                wc = WordCloud(width=600, height=300, background_color='white',
                               colormap='plasma', max_words=100).generate(text)
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.imshow(wc, interpolation='bilinear')
                ax.axis("off")
                st.pyplot(fig)
            else:
                st.info("No valid conditions to display in word cloud.")

    # 4. Timeline Analysis
    elif analysis_option == "Timeline Analysis":
        st.markdown("## 📅 Timeline & Trends")
        data_sorted = data.sort_values("Date of Admission")
        monthly_admissions = data_sorted['Date of Admission'].dt.to_period('M').value_counts().sort_index()
        monthly_admissions.index = monthly_admissions.index.astype(str)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Monthly Admissions")
            if not monthly_admissions.empty:
                fig_line1 = px.line(
                    x=monthly_admissions.index,
                    y=monthly_admissions.values,
                    markers=True,
                    line_shape='spline'
                )
                fig_line1.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Admissions",
                    hovermode='x unified'
                )
                st.plotly_chart(fig_line1, use_container_width=True)
            else:
                st.info("No admission timeline data.")
        with col2:
            st.markdown("### Admissions by Day of Week")
            day_counts = data_sorted['Date of Admission'].dt.day_name().value_counts()
            # Ensure all days are present
            all_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            day_counts = day_counts.reindex(all_days, fill_value=0)
            fig_bar_day = px.bar(
                x=day_counts.index,
                y=day_counts.values,
                color_discrete_sequence=['#1ABC9C']
            )
            fig_bar_day.update_layout(xaxis_title="Day of Week", yaxis_title="Admissions")
            st.plotly_chart(fig_bar_day, use_container_width=True)

    # 5. Treatment Analysis
    elif analysis_option == "Treatment Analysis":
        st.markdown("## 💊 Treatment & Medication Insights")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Top Prescribed Medications")
            med_counts = data['Medication'].value_counts().head(10)
            if not med_counts.empty:
                fig_med = px.bar(
                    x=med_counts.values,
                    y=med_counts.index,
                    orientation='h',
                    color_discrete_sequence=['#F39C12']
                )
                fig_med.update_layout(
                    xaxis_title="Prescriptions",
                    yaxis_title="Medication",
                    yaxis=dict(autorange="reversed")
                )
                st.plotly_chart(fig_med, use_container_width=True)
            else:
                st.info("No medication data.")
        with col2:
            st.markdown("### Treatment Outcome (by Medication)")
            if 'Treatment Outcome' in data.columns:
                outcome_pivot = data.groupby(['Medication', 'Treatment Outcome']).size().unstack(fill_value=0)
                top_meds = data['Medication'].value_counts().head(8).index
                outcome_pivot = outcome_pivot.loc[outcome_pivot.index.isin(top_meds)]
                if not outcome_pivot.empty:
                    fig_outcome = px.bar(
                        outcome_pivot,
                        barmode='stack',
                        color_discrete_sequence=px.colors.qualitative.T10
                    )
                    fig_outcome.update_layout(
                        xaxis_title="Medication",
                        yaxis_title="Count",
                        xaxis_tickangle=45
                    )
                    st.plotly_chart(fig_outcome, use_container_width=True)
                else:
                    st.info("No outcome data for top medications.")
            else:
                st.info("⚠️ `Treatment Outcome` column missing. Cannot analyze effectiveness.")

        st.markdown("### Common Medications per Condition")
        unique_conditions = sorted(data['Medical Condition'].dropna().unique())
        if unique_conditions:
            selected_cond = st.selectbox("🩺 Select Condition", unique_conditions)
            cond_data = data[data['Medical Condition'] == selected_cond]
            med_by_cond = cond_data['Medication'].value_counts().head(8)
            if not med_by_cond.empty:
                fig_cond = px.bar(
                    x=med_by_cond.values,
                    y=med_by_cond.index,
                    orientation='h',
                    title=f"Top Medications for '{selected_cond}'",
                    color_discrete_sequence=['#34495E']
                )
                fig_cond.update_layout(
                    yaxis=dict(autorange="reversed"),
                    xaxis_title="Count"
                )
                st.plotly_chart(fig_cond, use_container_width=True)
            else:
                st.info(f"No medication prescribed for {selected_cond}.")
        else:
            st.info("No conditions available for analysis.")

    # 6. Length of Stay Analysis
    elif analysis_option == "Length of Stay Analysis":
        st.markdown("## 🛌 Length of Stay Analysis")
        st.markdown("### Distribution of Stay Duration")
        fig_hist = px.histogram(
            data,
            x='Length of Stay (Days)',
            nbins=min(50, int(np.sqrt(len(data)))),
            marginal='box',
            color_discrete_sequence=['#1ABC9C']
        )
        fig_hist.update_layout(bargap=0.1, yaxis_title="Count", xaxis_title="Days")
        st.plotly_chart(fig_hist, use_container_width=True)

        # LOS over time
        data_sorted = data.sort_values("Date of Admission")
        avg_los_time = data_sorted.groupby(data_sorted['Date of Admission'].dt.to_period('M'))['Length of Stay (Days)'].mean()
        avg_los_time.index = avg_los_time.index.astype(str)
        st.markdown("### 🛏️ Avg Length of Stay Over Time")
        if not avg_los_time.empty:
            fig_line2 = px.line(
                x=avg_los_time.index,
                y=avg_los_time.values,
                markers=True,
                color_discrete_sequence=['#E67E22'],
                line_shape='spline'
            )
            fig_line2.update_layout(
                xaxis_title="Month",
                yaxis_title="Avg Stay (Days)",
                hovermode='x unified'
            )
            st.plotly_chart(fig_line2, use_container_width=True)
        else:
            st.info("No LOS trend data.")

# - Footer -
st.markdown("---")
st.markdown("""
<div class='footer'>
    Created with ❤️ by <a href='https://github.com/KRYP71CGH057' target='_blank'>KRYP71C GH057</a> |
    <em>Healthcare Analytics Dashboard v1.1</em>
</div>
""", unsafe_allow_html=True)