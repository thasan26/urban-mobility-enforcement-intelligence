"""
Urban Mobility & Curbside Enforcement Intelligence Platform
Author: Tasfia Hasan

This script analyzes NYC parking violation records to identify violation patterns
by type, street location, time of day, and day of week.

Place the raw dataset in:
data/parking_violations.csv

Then run:
python src/analysis.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt


DATA_PATH = "data/parking_violations.csv"
OUTPUT_DIR = "outputs"


def create_output_folder():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Dataset not found at {path}. "
            "Download the NYC Open Data parking violations dataset and save it as data/parking_violations.csv"
        )
    return pd.read_csv(path, low_memory=False)


def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )
    return df


def find_column(df, possible_names):
    for name in possible_names:
        if name in df.columns:
            return name
    return None


def extract_hour(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()

    try:
        period = value[-1]
        numeric_part = value[:-1]

        if not numeric_part.isdigit() or len(numeric_part) < 3:
            return None

        hour = int(numeric_part[:-2])

        if period == "P" and hour != 12:
            hour += 12
        elif period == "A" and hour == 12:
            hour = 0

        if 0 <= hour <= 23:
            return hour

    except Exception:
        return None

    return None


def prepare_data(df):
    df = clean_column_names(df)

    issue_date_col = find_column(df, ["issue_date", "summons_image_issue_date"])
    violation_code_col = find_column(df, ["violation_code"])
    violation_desc_col = find_column(df, ["violation_description", "violation"])
    violation_time_col = find_column(df, ["violation_time"])
    street_col = find_column(df, ["street_name", "street_name_clean"])
    county_col = find_column(df, ["violation_county", "county"])

    if issue_date_col:
        df["issue_date_clean"] = pd.to_datetime(df[issue_date_col], errors="coerce")
        df["weekday"] = df["issue_date_clean"].dt.day_name()
        df["year"] = df["issue_date_clean"].dt.year

    if violation_time_col:
        df["violation_hour"] = df[violation_time_col].apply(extract_hour)

    if street_col:
        df["street_name_clean"] = (
            df[street_col]
            .astype(str)
            .str.upper()
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    if county_col:
        df["county_clean"] = df[county_col].astype(str).str.upper().str.strip()

    if violation_desc_col:
        df["violation_description_clean"] = (
            df[violation_desc_col].astype(str).str.upper().str.strip()
        )
    elif violation_code_col:
        df["violation_description_clean"] = "CODE " + df[violation_code_col].astype(str)

    return df


def plot_bar(series, title, xlabel, ylabel, filename, rotation=45):
    plt.figure(figsize=(12, 6))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotation, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename))
    plt.close()


def analyze_top_violations(df):
    if "violation_description_clean" not in df.columns:
        print("Violation description column not found.")
        return

    top_violations = df["violation_description_clean"].value_counts().head(10)
    print("\nTop 10 Violation Types:")
    print(top_violations)

    plot_bar(
        top_violations,
        "Top 10 NYC Curbside Enforcement Violation Types",
        "Violation Type",
        "Number of Violations",
        "top_violation_types.png"
    )

import pandas as pd

url = "https://data.cityofnewyork.us/resource/pvqr-7yc4.csv?$limit=50000"

df = pd.read_csv(url)

print(df.head())
print(df.shape)
def analyze_top_streets(df):
    if "street_name_clean" not in df.columns:
        print("Street name column not found.")
        return

    top_streets = df["street_name_clean"].replace("NAN", pd.NA).dropna().value_counts().head(10)
    print("\nTop 10 Streets by Violation Volume:")
    print(top_streets)

    plot_bar(
        top_streets,
        "Top 10 NYC Streets by Parking Violation Volume",
        "Street Name",
        "Number of Violations",
        "top_violation_streets.png"
    )


def analyze_hourly_patterns(df):
    if "violation_hour" not in df.columns:
        print("Violation hour column not found.")
        return

    hourly_counts = df["violation_hour"].dropna().astype(int).value_counts().sort_index()
    print("\nViolations by Hour:")
    print(hourly_counts)

    plt.figure(figsize=(12, 6))
    hourly_counts.plot(kind="line", marker="o")
    plt.title("NYC Parking Violations by Hour of Day")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Violations")
    plt.xticks(range(0, 24))
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "violations_by_hour.png"))
    plt.close()


def analyze_weekday_patterns(df):
    if "weekday" not in df.columns:
        print("Weekday column not found.")
        return

    weekday_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekday_counts = df["weekday"].value_counts().reindex(weekday_order)
    print("\nViolations by Day of Week:")
    print(weekday_counts)

    plot_bar(
        weekday_counts,
        "NYC Parking Violations by Day of Week",
        "Day of Week",
        "Number of Violations",
        "violations_by_weekday.png",
        rotation=30
    )


def analyze_borough_patterns(df):
    if "county_clean" not in df.columns:
        print("County column not found.")
        return

    borough_counts = df["county_clean"].replace("NAN", pd.NA).dropna().value_counts().head(10)
    print("\nViolations by County/Borough:")
    print(borough_counts)

    plot_bar(
        borough_counts,
        "Parking Violations by County / Borough Code",
        "County / Borough Code",
        "Number of Violations",
        "violations_by_county.png",
        rotation=30
    )


def export_summary(df):
    summary_path = os.path.join(OUTPUT_DIR, "project_summary.txt")

    with open(summary_path, "w", encoding="utf-8") as file:
        file.write("Urban Mobility & Curbside Enforcement Intelligence Platform\n")
        file.write("=" * 65 + "\n\n")
        file.write(f"Total records analyzed: {len(df):,}\n")

        if "issue_date_clean" in df.columns:
            file.write(f"Date range: {df['issue_date_clean'].min()} to {df['issue_date_clean'].max()}\n")

        if "violation_description_clean" in df.columns:
            file.write("\nTop violation types:\n")
            file.write(str(df["violation_description_clean"].value_counts().head(10)))

        if "street_name_clean" in df.columns:
            file.write("\n\nTop streets:\n")
            file.write(str(df["street_name_clean"].replace("NAN", pd.NA).dropna().value_counts().head(10)))

    print(f"\nSummary exported to {summary_path}")


def main():
    create_output_folder()
    df = load_data(DATA_PATH)
    df = prepare_data(df)

    print("Dataset loaded successfully.")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    analyze_top_violations(df)
    analyze_top_streets(df)
    analyze_hourly_patterns(df)
    analyze_weekday_patterns(df)
    analyze_borough_patterns(df)
    export_summary(df)

    print("\nAnalysis complete. Charts saved in the outputs folder.")


if __name__ == "__main__":
    main()
