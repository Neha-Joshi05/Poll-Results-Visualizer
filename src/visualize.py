import pandas as pd
import matplotlib
matplotlib.use('Agg')  # prevents popup windows, saves directly to files
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

os.makedirs('outputs', exist_ok=True)
os.makedirs('images', exist_ok=True)

df = pd.read_csv('data/cleaned_poll_data.csv')

# Fix Date column
df['Date'] = pd.to_datetime(df['Date'])

print("📊 Starting visualizations...")

# ── 1. Bar Chart – Preferred Tools ──────────────────────────────
plt.figure(figsize=(8, 5))
sns.countplot(x='Preferred Tool', data=df, palette='Set2',
              order=df['Preferred Tool'].value_counts().index)
plt.title('Most Preferred Tools', fontsize=14)
plt.xlabel('Tool')
plt.ylabel('Number of Votes')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('images/bar_preferred_tools.png')
plt.close()
print("✅ 1/7 bar_preferred_tools.png")

# ── 2. Pie Chart – Tool Share ────────────────────────────────────
plt.figure(figsize=(7, 7))
tool_counts = df['Preferred Tool'].value_counts()
plt.pie(tool_counts, labels=tool_counts.index, autopct='%1.1f%%',
        colors=sns.color_palette('Set2'), startangle=140)
plt.title('Tool Preference Share', fontsize=14)
plt.tight_layout()
plt.savefig('images/pie_tool_share.png')
plt.close()
print("✅ 2/7 pie_tool_share.png")

# ── 3. Histogram – Satisfaction Ratings ─────────────────────────
plt.figure(figsize=(7, 4))
sns.histplot(df['Satisfaction (1-5)'], bins=5, kde=True, color='skyblue')
plt.title('Satisfaction Rating Distribution', fontsize=14)
plt.xlabel('Rating')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('images/hist_satisfaction.png')
plt.close()
print("✅ 3/7 hist_satisfaction.png")

# ── 4. Region-wise Average Satisfaction ─────────────────────────
plt.figure(figsize=(8, 5))
region_avg = df.groupby('Region')['Satisfaction (1-5)'].mean().sort_values(ascending=False)
sns.barplot(x=region_avg.index, y=region_avg.values, palette='coolwarm')
plt.title('Average Satisfaction by Region', fontsize=14)
plt.xlabel('Region')
plt.ylabel('Avg Satisfaction')
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig('images/bar_region_satisfaction.png')
plt.close()
print("✅ 4/7 bar_region_satisfaction.png")

# ── 5. Stacked Bar – Tool by Age Group ──────────────────────────
age_tool = df.groupby(['Age Group', 'Preferred Tool']).size().unstack(fill_value=0)
age_tool.plot(kind='bar', stacked=True, colormap='Set2', figsize=(10, 6))
plt.title('Tool Preference by Age Group', fontsize=14)
plt.xlabel('Age Group')
plt.ylabel('Count')
plt.xticks(rotation=30)
plt.legend(title='Tool', bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig('images/stacked_age_tool.png')
plt.close()
print("✅ 5/7 stacked_age_tool.png")

# ── 6. Line Chart – Daily Submissions ───────────────────────────
plt.figure(figsize=(10, 4))
daily = df.groupby('Date').size()
plt.plot(daily.index, daily.values, marker='o', color='steelblue')
plt.title('Daily Poll Submissions', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Responses')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig('images/line_daily_submissions.png')
plt.close()
print("✅ 6/7 line_daily_submissions.png")

# ── 7. Word Cloud – Feedback ─────────────────────────────────────
text = ' '.join(df['Feedback'].astype(str).tolist())
wordcloud = WordCloud(width=800, height=400,
                      background_color='white', colormap='tab10').generate(text)
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Common Words in Feedback', fontsize=14)
plt.tight_layout()
plt.savefig('images/wordcloud_feedback.png')
plt.close()
print("✅ 7/7 wordcloud_feedback.png")

print("\n🎉 All 7 charts saved to images/ folder!")