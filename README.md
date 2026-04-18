# 📊 Poll Results Visualizer

An interactive dashboard to analyze and visualize poll/survey data using Python and Streamlit.

---

## 🎯 Objective
To process raw poll data, perform exploratory data analysis, and present results through an interactive web dashboard.

---

## 🚀 Features
- Synthetic poll data generation (200 responses)
- Data cleaning and preprocessing
- 7 visualizations: bar, pie, histogram, stacked bar, line, region chart, word cloud
- Interactive Streamlit dashboard with 3 sidebar filters
- KPI summary cards (total responses, avg satisfaction, top tool, top region)

---

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | Static charts |
| WordCloud | Feedback visualization |
| Streamlit | Interactive dashboard |

---

## 📁 Folder Structure

Poll-Results-Visualizer/

│
├── data/
│   ├── poll_data.csv
│   └── cleaned_poll_data.csv
├── notebooks/
├── src/
│   ├── generate_data.py
│   ├── clean_data.py
│   └── visualize.py
├── outputs/
├── images/
├── app.py
├── requirements.txt
└── README.md

---

## ⚙️ How to Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/Poll-Results-Visualizer.git
cd Poll-Results-Visualizer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate data
```bash
python src/generate_data.py
```

### 4. Clean data
```bash
python src/clean_data.py
```

### 5. Generate charts
```bash
python src/visualize.py
```

### 6. Launch dashboard
```bash
streamlit run app.py
```

---

## 📸 Screenshots

### 📊 Dashboard Overview
![Dashboard](images/dashboard.png)

### 🔧 Tool Preference Chart
![Bar Chart](images/bar_charts.png)

### 🥧 Tool Share Pie Chart
![Pie Chart](images/pie_chart.png)

### 💬 Feedback Word Cloud
![Word Cloud](images/wordcloud.png)

---

## 📊 Sample Insights
- Python is the most preferred tool (~35% votes)
- Average satisfaction rating: ~2.87 / 5
- South region has the highest satisfaction score
- Most common feedback keywords: useful, helpful, recommended

---

## 🔮 Future Improvements
- Live polling integration via Google Forms API
- Sentiment analysis on open-ended feedback
- Power BI dashboard version
- Real-time data updates
- Deploy on Streamlit Cloud

---

## 👤 Author
NEHA JOSHI 
Data Science Student | Aspiring Data Analyst  
[GitHub] https://github.com/Neha-Joshi05/Poll-Results-Visualizer.git |
[LinkedIn] 
https://www.linkedin.com/in/neha-joshi-0851a2322?utm_source=share_via&utm_content=profile&utm_medium=member_android
