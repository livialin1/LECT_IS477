import pandas as pd
import matplotlib.pyplot as plt

met = pd.read_csv("results/met_fused.csv")
chicago = pd.read_csv("results/chicago_fused.csv")

museums = {
    "The Met": met,
    "Art Institute of Chicago": chicago,
}

# Question 1: How does the distribution of artists across historical periods differ between museums?

historical_periods = {
    "Before 500": (None, 499),
    "Medieval (500-1499)": (500, 1499),
    "Early Modern (1500-1799)": (1500, 1799),
    "19th Century (1800-1899)": (1800, 1899),
    "Early 20th Century (1900-1945)": (1900, 1945),
    "Contemporary (1946 onward)": (1946, None)
}

period_rows = {}

for label, (start, end) in historical_periods.items():
    period_rows[label] = {}

    for name, df in museums.items():
        birth = pd.to_numeric(df["born"], errors="coerce")
        death = pd.to_numeric(df["died"], errors="coerce")

        midpoint = (birth + death) / 2

        if start is None:
            matches = midpoint <= end
        elif end is None:
            matches = midpoint >= start
        else:
            matches = (midpoint >= start) & (midpoint <= end)

        period_rows[label][name] = int(matches.sum())

period_counts = pd.DataFrame(period_rows).T

period_percent = pd.DataFrame({
    name: (period_counts[name] / len(df) * 100).round(2)
    for name, df in museums.items()
})

with open("results/question1_results.txt", "wt") as f:
    f.write(f"How does the distribution of artists across historical periods differ between museums?\n" +
            "\nHistorical Period Count\n" + period_counts.to_string() + 
            "\n\nHistorical Period Percentage\n" + period_percent.to_string())

# print("Historical Period Count")
# print(period_counts)

# print("\nHistorical Period Percentage")
# print(period_percent)

ax = period_percent.plot(
    kind="bar",
    figsize=(12, 6),
    width=0.8
)

plt.title("Distribution of Artists Across Historical Periods by Museum")
plt.xlabel("Historical Period")
plt.ylabel("Percentage of Artists (%)")
plt.xticks(rotation=30, ha="right")
plt.legend(title="Museum", loc = "upper left")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("results/historicalperiodbreakdown.png")
