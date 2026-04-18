import streamlit as st
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# ── Page Config ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Poll Results Visualizer",
    page_icon="📊",
    layout="wide"
)

# ── Load Data ─────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('data/cleaned_poll_data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# ── Header ────────────────────────────────────────────────────────
st.title("📊 Poll Results Visualizer")
st.markdown("Interactive dashboard for analyzing poll and survey data.")
st.markdown("---")

# ── Sidebar Filters ───────────────────────────────────────────────
st.sidebar.header("🔍 Filter Responses")

selected_tools = st.sidebar.multiselect(
    "Preferred Tool:",
    options=df['Preferred Tool'].unique(),
    default=df['Preferred Tool'].unique()
)

selected_regions = st.sidebar.multiselect(
    "Region:",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

selected_age = st.sidebar.multiselect(
    "Age Group:",
    options=df['Age Group'].unique(),
    default=df['Age Group'].unique()
)

# Apply filters
filtered = df[
    (df['Preferred Tool'].isin(selected_tools)) &
    (df['Region'].isin(selected_regions)) &
    (df['Age Group'].isin(selected_age))
]

# ── KPI Cards ─────────────────────────────────────────────────────
st.subheader("📌 Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Responses", len(filtered))
col2.metric("Avg Satisfaction", f"{filtered['Satisfaction (1-5)'].mean():.2f} / 5")
col3.metric("Most Popular Tool", filtered['Preferred Tool'].mode()[0])
col4.metric("Top Region", filtered['Region'].mode()[0])

st.markdown("---")

# ── Row 1: Bar + Pie ──────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🔧 Tool Preference")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(x='Preferred Tool', data=filtered, palette='Set2',
                  order=filtered['Preferred Tool'].value_counts().index, ax=ax)
    ax.set_xlabel('Tool')
    ax.set_ylabel('Votes')
    plt.xticks(rotation=30)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("🥧 Tool Share")
    fig, ax = plt.subplots(figsize=(6, 4))
    tool_counts = filtered['Preferred Tool'].value_counts()
    ax.pie(tool_counts, labels=tool_counts.index, autopct='%1.1f%%',
           colors=sns.color_palette('Set2'), startangle=140)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ── Row 2: Histogram + Region ─────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("⭐ Satisfaction Distribution")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(filtered['Satisfaction (1-5)'], bins=5, kde=True, color='skyblue', ax=ax)
    ax.set_xlabel('Rating')
    ax.set_ylabel('Frequency')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("🌍 Avg Satisfaction by Region")
    fig, ax = plt.subplots(figsize=(6, 4))
    region_avg = filtered.groupby('Region')['Satisfaction (1-5)'].mean().sort_values(ascending=False)
    sns.barplot(x=region_avg.index, y=region_avg.values, palette='coolwarm', ax=ax)
    ax.set_ylim(0, 5)
    ax.set_xlabel('Region')
    ax.set_ylabel('Avg Satisfaction')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ── Row 3: Stacked Bar + Line Chart ──────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("👥 Tool Preference by Age Group")
    age_tool = filtered.groupby(['Age Group', 'Preferred Tool']).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(6, 4))
    age_tool.plot(kind='bar', stacked=True, colormap='Set2', ax=ax)
    plt.xticks(rotation=30)
    plt.legend(title='Tool', bbox_to_anchor=(1.05, 1))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("📅 Daily Submissions")
    daily = filtered.groupby('Date').size()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(daily.index, daily.values, marker='o', color='steelblue')
    ax.set_xlabel('Date')
    ax.set_ylabel('Responses')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ── Word Cloud ────────────────────────────────────────────────────
st.subheader("💬 Feedback Word Cloud")
text = ' '.join(filtered['Feedback'].dropna().astype(str))
if text:
    wordcloud = WordCloud(width=800, height=400,
                          background_color='white', colormap='tab10').generate(text)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ── Raw Data ──────────────────────────────────────────────────────
if st.checkbox("📋 Show Raw Data"):
    st.dataframe(filtered)