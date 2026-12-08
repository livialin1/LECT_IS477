import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

met = pd.read_csv("results/met_fused.csv")
chicago = pd.read_csv("results/chicago_fused.csv")

museums = {
    "The Met": met,
    "Art Institute of Chicago": chicago,
}

# Question 3 How does the distribution of artistic mediums, such as painting, sculpture, and photography vary across the institutions?
medium_keywords = {
    "Painting": r"\bpainter\b|\bpainting\b|\bportraitist\b|\bminiaturist\b",
    "Sculpture": r"\bsculptor\b|\bsculpture\b|\bcarver\b",
    "Photography": r"\bphotographer\b|\bphotography\b",
    "Printmaking / Engraving / Etching": r"\bprintmaker\b|\bengraver\b|\betcher\b|\blithographer\b|\bwoodcut\b",
    "Drawing / Illustration": r"\bdraftsman\b|\billustrator\b|\bdrawing\b",
    "Architecture": r"\barchitect\b|\barchitecture\b",
    "Design / Decorative Arts": r"\bdesigner\b|\bceramist\b|\bpotter\b|\bweaver\b|\bsilversmith\b|\bjeweler\b|\bglass\b",
}

medium_rows = {}
for label, pattern in medium_keywords.items():
    medium_rows[label] = {
        name: int(df["artist_bio"].str.contains(pattern, case=False, na=False).sum())
        for name, df in museums.items()
    }

medium_counts = pd.DataFrame(medium_rows).T
medium_percent = pd.DataFrame({
    name: (medium_counts[name] / len(df) * 100).round(2)
    for name, df in museums.items()
})

# print("How does the distribution of artistic mediums, such as painting, sculpture, and photography vary across the institutions?")
# print("")
# print("Medium Count")
# print(medium_counts)
# print("")
# print("Medium Percentage")
# print(medium_percent)


# medium_percent.head()

df_reset = medium_percent.reset_index()
medium_col = df_reset.columns[0]

df_melted = df_reset.melt(
    id_vars=medium_col,
    value_vars=["The Met", "Art Institute of Chicago"],
    var_name="Museum",
    value_name="Percent",
)

plt.figure(figsize=(15, 10))
sns.barplot(
    data=df_melted,
    x=medium_col,
    y="Percent",
    hue="Museum",
    palette="plasma",
)

plt.xlabel("Medium", fontsize=15)
plt.ylabel("Percentage", fontsize=15)
plt.title("Medium Breakdown: The Met vs. Art Institute of Chicago", fontsize=20, fontweight="bold")
plt.legend(title="Museum")
plt.tight_layout()
plt.savefig('results/mediumbreakdown.png')
#plt.show()

with open('results/question3_results.txt', "wt") as f:
      f.write(f'How does the distribution of artistic mediums, such as painting, sculpture, and photography vary across the institutions?\n' +
              '\nMedium Count \n' + medium_counts.to_string() + '\n\nMedium Percentage \n' + medium_percent.to_string())