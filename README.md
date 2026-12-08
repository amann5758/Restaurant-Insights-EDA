
# 🍽️ Restaurant Insights & Data Analysis

## 📌 Project Overview

This project focuses on analyzing restaurant data using Python to discover meaningful insights and trends.

The analysis covers restaurant ratings, popular cuisines, city-wise distribution, price ranges, online delivery services, geographical distribution, and restaurant chains.

The project uses Python libraries for data analysis and visualization to transform raw data into meaningful insights.

## 🎯 Project Objectives

- Analyze the most popular cuisines.
- Identify cities with the highest number of restaurants.
- Analyze restaurant price ranges.
- Compare ratings of restaurants offering online delivery.
- Understand restaurant rating distributions.
- Explore popular cuisine combinations.
- Analyze geographical restaurant distribution.
- Identify popular restaurant chains.

## 🛠️ Technologies & Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- CSV
- Data Visualization

## 📂 Project Structure

```text
Restaurant-Insights-EDA/
│
├── charts/
│   ├── l1_t1_top_cuisines.png
│   ├── l1_t2_city.png
│   ├── l1_t3_price_range.png
│   ├── l1_t4_online_delivery.png
│   ├── l2_t1_ratings.png
│   ├── l2_t2_cuisine_combos.png
│   ├── l2_t3_delhi_ncr.png
│   ├── l2_t3_india_density.png
│   ├── l2_t3_world_map.png
│   └── l2_t4_chains.png
│
├── level1_analysis.py
├── level2_analysis.py
│
├── level1_output.txt
├── level2_output.txt
│
├── level1_task1_top_cuisines.csv
├── level1_task2_city_avg_rating.csv
├── level1_task3_price_range.csv
├── level1_task4_online_delivery.csv
│
├── level2_task1_rating_distribution.csv
├── level2_task2_pair_ratings.csv
├── level2_task2_top_pairs.csv
├── level2_task4_chains.csv
│
├── Dataset_.csv
│
└── README.md
```

## 📊 Project Tasks

### Level 1: Basic Analysis

**Task 1: Top Cuisines**
- Identified the most popular cuisines.
- Analyzed restaurant counts for different cuisines.

**Task 2: City Analysis**
- Identified cities with the highest number of restaurants.
- Compared average restaurant ratings across cities.

**Task 3: Price Range Distribution**
- Analyzed restaurant price categories.
- Visualized the distribution of different price ranges.

**Task 4: Online Delivery Analysis**
- Identified restaurants offering online delivery.
- Compared average ratings based on delivery availability.

### Level 2: Advanced Analysis

**Task 1: Restaurant Ratings**
- Analyzed restaurant rating distributions.
- Identified the most common rating range.

**Task 2: Cuisine Combination**
- Identified popular cuisine combinations.
- Compared ratings of different cuisine combinations.

**Task 3: Geographic Analysis**
- Analyzed restaurant locations using latitude and longitude.
- Identified restaurant concentration areas.
- Explored restaurant distribution in India and Delhi NCR.

**Task 4: Restaurant Chains**
- Identified restaurant chains.
- Compared outlets, ratings, and popularity.
- Analyzed restaurant chain performance.

## 🔍 Key Insights

- North Indian cuisine is one of the most popular cuisines.
- New Delhi has the highest number of restaurants in the dataset.
- Price range 1 has the largest share of restaurants.
- Around 25.66% of restaurants offer online delivery.
- The most common restaurant rating range is 3.0–3.5.
- Chinese and North Indian is the most common cuisine pair.
- Restaurant locations are heavily concentrated in Delhi NCR.
- Cafe Coffee Day has the highest number of outlets among the identified chains.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Restaurant-Insights-EDA.git
```

### 2. Navigate to Project Folder

```bash
cd Restaurant-Insights-EDA
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Run Level 1 Analysis

```bash
python level1_analysis.py
```

### 5. Run Level 2 Analysis

```bash
python level2_analysis.py
```

## 📈 Visualizations

The project generates charts for:

- Top cuisines
- City-wise restaurant distribution
- Price range distribution
- Online delivery analysis
- Restaurant rating distribution
- Cuisine combinations
- Geographic restaurant distribution
- Restaurant chain performance

All generated charts are available in the `charts/` folder.

⭐ If you find this project interesting, feel free to star this repository!
