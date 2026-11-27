# TipInsight: Restaurant Tips Analysis (BDA Mini Project)

Simple data analysis project: load -> clean -> analyze -> visualize -> insights.

## Folder structure
```
TipInsight/
├── main.py            # run this
├── requirements.txt
├── README.md
├── data/tips.csv      # dataset (244 restaurant bills)
└── output/            # chart + cleaned data are saved here
```

## How to run in VS Code
1. File > Open Folder > select `TipInsight`
2. Open terminal (Ctrl + `) and run:
   ```
   pip install -r requirements.txt
   python main.py
   ```
3. Results print in the terminal. The chart opens in a window and is saved to `output/tips_analysis.png`.

## Dataset
Tips dataset (seaborn-data): total_bill, tip, sex, smoker, day, time, size.

## Tools
Python, Pandas, Matplotlib

## Website (dashboard)
Open `index.html` in VS Code, right-click > "Open with Live Server" (or just double-click the file to open in a browser).
It shows the same analysis as an interactive dashboard with filters (day, meal, smoker), KPI cards, 5 charts and insights.
Needs internet once for the Chart.js library.
