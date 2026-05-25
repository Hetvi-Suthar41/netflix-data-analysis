# Netflix Data Analysis Project

## Overview
This project is a data analysis (EDA) of the Netflix dataset using Python.

The goal is to clean the data, analyze Netflix content, and generate meaningful insights using graphs and statistics.


## Objectives
- Analyze Movies vs TV Shows distribution
- Find top content producing countries
- Study rating distribution
- Understand yearly content growth
- Identify popular genres


## Tools & Technologies Used
- Python 🐍
- Pandas 📊
- Matplotlib 📈
- Seaborn 🎨


## Dataset Information
The dataset contains Netflix titles with columns like:
- Type (Movie / TV Show)
- Title
- Director
- Cast
- Country
- Date Added
- Release Year
- Rating
- Duration
- Listed Genres


## Data Cleaning Steps
- Filled missing values in:
  - director → "Unknown"
  - cast → "Not Available"
  - country → "Unknown"
  - rating → "Not Rated"
  - duration → "Unknown"
- Converted `date_added` into datetime format
- Handled missing and incorrect date values


## Analysis Performed

### Movies vs TV Shows
- Compared number of Movies and TV Shows on Netflix

### Top Countries
- Identified top 10 countries producing Netflix content

### Rating Analysis
- Studied content rating distribution (TV-MA, TV-14, etc.)

### Year-wise Analysis
- Analyzed how Netflix content increased over the years

### Genre Analysis
- Found most popular genres on Netflix


## Visualizations
The following graphs were created:
- Bar chart: Movies vs TV Shows
- Bar chart: Top Countries
- Horizontal bar: Ratings Distribution
- Line chart: Year-wise content trend
- Bar chart: Top Genres


## How to Run This Project

### Step 1: Install required libraries
pip install pandas matplotlib seaborn

### Step 2: Run Python file
python analysis.py

## Author
Hetvi Suthar