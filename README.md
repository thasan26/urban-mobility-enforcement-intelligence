# Urban Mobility & Curbside Enforcement Intelligence Platform

## Project Overview
This project analyzes New York City curbside enforcement activity using multi-year parking violation records from NYC Open Data. The goal is to identify where, when, and what types of violations occur most frequently, then translate those findings into operational insights useful for transportation planning, curb management, roadway safety, and public infrastructure decision-making.

This project is designed as a professional data analytics portfolio project using Python, Pandas, Matplotlib, and Jupyter Notebook.

## Business / Policy Question
How can municipal parking violation data be used to identify high-frequency violation patterns, enforcement hotspots, and time-based curbside activity trends across New York City?

## Research Questions
1. Which violation types occur most frequently?
2. Which streets and corridors show the highest concentration of violations?
3. What hours of the day experience the highest enforcement activity?
4. Which days of the week have the most violations?
5. How can these patterns support transportation operations and infrastructure planning?

## Dataset
The dataset comes from NYC Open Data parking violation records.

Because the raw data file is very large, it is not included in this repository. Users can download parking violation records from NYC Open Data by searching for:

`Parking Violations Issued`

Recommended columns:
- Issue Date
- Violation Code
- Violation Description
- Violation Time
- Violation County
- Street Name
- Vehicle Body Type
- Registration State

Place the downloaded CSV file inside the `data/` folder and rename it:

`parking_violations.csv`

## Tools Used
- Python
- Pandas
- Matplotlib
- Jupyter Notebook
- NYC Open Data
- GitHub

## Project Workflow
1. Load raw parking violation records
2. Clean missing and inconsistent values
3. Normalize street, borough, date, and time fields
4. Create derived columns such as hour and weekday
5. Analyze violation types, street hotspots, hourly trends, and weekday trends
6. Generate visualizations
7. Export summary charts to the `outputs/` folder
8. Document findings for portfolio and resume use

## Key Insights
The analysis helps identify:
- High-frequency violation categories
- Streets and corridors with repeated enforcement activity
- Peak enforcement hours during the day
- Weekday vs. weekend enforcement patterns
- Operational patterns relevant to curb management and traffic planning

## Resume Version
**Urban Mobility & Curbside Enforcement Intelligence Platform**  
Python · Pandas · Matplotlib · Jupyter Notebook · NYC Open Data

- Developed a data-driven analytics platform to evaluate NYC curbside enforcement activity using multi-year municipal parking violation records.
- Performed end-to-end data preprocessing, including missing-value handling, date/time normalization, borough and street-name standardization, and violation-category grouping.
- Conducted temporal and geographic trend analysis to identify high-frequency violation patterns, peak enforcement windows, and recurring hotspot corridors across the city.
- Built executive-style visualizations highlighting top violation codes, heavily cited streets, weekday enforcement trends, and hour-by-hour violation distribution.
- Translated raw municipal datasets into operational insights relevant to transportation planning, curb management, roadway safety, and public infrastructure decision-making.

## How to Run
1. Clone the repository.
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Add your dataset to the `data/` folder:
```bash
data/parking_violations.csv
```
4. Run the analysis:
```bash
python src/analysis.py
```
5. View generated charts in the `outputs/` folder.

## Folder Structure
```text
urban_mobility_enforcement_intelligence/
├── data/
│   └── parking_violations.csv
├── outputs/
│   └── generated charts
├── src/
│   └── analysis.py
├── notebooks/
│   └── project_notebook_template.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Author
Tasfia Hasan  
Computer Science Student  
The City College of New York
