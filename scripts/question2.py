import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

met = pd.read_csv("results/met_fused.csv")
chicago = pd.read_csv("results/chicago_fused.csv")

most_art_met = met.groupby("name").size().reset_index(name = "counts").sort_values("counts", ascending = False)
most_art_chicago = chicago.groupby("name").size().reset_index(name = "counts").sort_values("counts", ascending = False)

most_total = most_art_met.merge(most_art_chicago, left_on = "name", right_on = "name", suffixes = ("_Met", "_Chicago"))
most_total["counts"] = most_total["counts_Chicago"] + most_total["counts_Met"]
most_total = most_total.sort_values("counts", ascending = False)
most_total = most_total.rename(columns = {"name": "Name", "counts_Met": "Number of Pieces at The Met", 
                                          "counts_Chicago":"Number of Pieces at the Art Institute of Chicago",
                                          "counts":"Total Number of Pieces"})

n_artists_met = len(met["name"].unique())
n_artists_chicago = len(chicago["name"].unique())

n_pieces_met = most_art_met.groupby("counts").size().reset_index(name = "n").rename(columns = {"counts":"Number of Art Pieces", "n": "Number of Artists"})
n_pieces_met["Percent of Artists"] = round((n_pieces_met["Number of Artists"] / n_artists_met) * 100, 3)

n_pieces_chicago = most_art_chicago.groupby("counts").size().reset_index(name = "n").rename(columns = {"counts":"Number of Art Pieces", "n": "Number of Artists"})
n_pieces_chicago["Percent of Artists"] = round((n_pieces_chicago["Number of Artists"] / n_artists_chicago) * 100, 3)

# create counts dataframe
counts = pd.DataFrame()

counts["Number of Art Pieces"] = pd.concat([n_pieces_met["Number of Art Pieces"], n_pieces_chicago["Number of Art Pieces"]]).unique()
counts = counts.merge(n_pieces_met.drop(columns = "Percent of Artists"), how = "left", left_on = "Number of Art Pieces", right_on = "Number of Art Pieces").rename(columns = {"Number of Artists":"The Met"})
counts = counts.merge(n_pieces_chicago.drop(columns = "Percent of Artists"), how = "left", left_on = "Number of Art Pieces", right_on = "Number of Art Pieces").rename(columns = {"Number of Artists":"Art Institute of Chicago"})
counts = counts.fillna(0)
counts = counts.astype({"The Met": "int64", "Art Institute of Chicago": "int64"})
counts = counts.set_index("Number of Art Pieces")

counts_binned = counts.copy()
met_greater = counts_binned["The Met"].loc[11:].sum()
chicago_greater = counts_binned["Art Institute of Chicago"].loc[11:].sum()

counts_binned.loc[11, "The Met"] = met_greater
counts_binned.loc[11, "Art Institute of Chicago"] = chicago_greater
counts_binned = counts_binned.loc[1:11].reset_index()
counts_binned = counts_binned.astype({"Number of Art Pieces":"str"})
counts_binned.iloc[10, 0] = "11+"
counts_binned = counts_binned.set_index("Number of Art Pieces")

# create percents dataframe
percents = pd.DataFrame()

percents["Number of Art Pieces"] = pd.concat([n_pieces_met["Number of Art Pieces"], n_pieces_chicago["Number of Art Pieces"]]).unique()
percents = percents.merge(n_pieces_met.drop(columns = "Number of Artists"), how = "left", left_on = "Number of Art Pieces", right_on = "Number of Art Pieces").rename(columns = {"Percent of Artists":"The Met"})
percents = percents.merge(n_pieces_chicago.drop(columns = "Number of Artists"), how = "left", left_on = "Number of Art Pieces", right_on = "Number of Art Pieces").rename(columns = {"Percent of Artists":"Art Institute of Chicago"})
percents = percents.fillna(0)
percents = percents.set_index("Number of Art Pieces")

percents_binned = percents.copy()
met_greater = percents_binned["The Met"].loc[11:].sum()
chicago_greater = percents_binned["Art Institute of Chicago"].loc[11:].sum()

percents_binned.loc[11, "The Met"] = met_greater
percents_binned.loc[11, "Art Institute of Chicago"] = chicago_greater
percents_binned = percents_binned.loc[1:11].reset_index()
percents_binned = percents_binned.astype({"Number of Art Pieces":"str"})
percents_binned.iloc[10, 0] = "11+"
percents_binned = percents_binned.set_index("Number of Art Pieces")

ax = percents_binned.plot(
    kind = "bar",
    figsize = (12, 6),
    width = 0.8
)

plt.title("Distribution of Number of Art Pieces per Artist")
plt.xlabel("Number of Art Pieces")
plt.ylabel("Percentage of Artists")
plt.xticks(rotation = "horizontal")
plt.legend(title = "Museum")
plt.grid(axis = "y", linestyle = "--", alpha = 0.5)
plt.tight_layout()
plt.savefig('results/piecesperartist.png')

ax = most_total.head(10).drop(columns = "Total Number of Pieces").reset_index(drop = True).plot(
    kind = "bar",
    figsize = (12, 6),
    width = 0.8
)

plt.title("Distribution of Number of Art Pieces per Artist")
plt.xlabel("Number of Art Pieces")
plt.ylabel("Percentage of Artists")
plt.xticks(ticks = np.arange(0, 10), labels = most_total["Name"].head(10).to_list(), rotation = 45, ha = "right")
plt.legend(title = "Museum")
plt.grid(axis = "y", linestyle = "--", alpha = 0.5)
plt.tight_layout()
plt.savefig("results/topartists.png")

with open('results/question2_results.txt', "wt") as f:
      f.write(f"How does the representation of prominent artists differ across the museums based on the number of artworks that are attributed to each artist?\n" +
              "\nNumber of Art Pieces per Artist\n" + counts_binned.to_string() + 
              "\n\nNumber of Art Pieces per Artist by Percent\n" + percents_binned.to_string() + 
              "\n\nTop 10 Most Represented Artists\n" + most_total.head(10).to_string())