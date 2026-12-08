import pandas as pd

import recordlinkage as rl
from recordlinkage.index import Block

# index and block
def link_datasets(museum_df, getty_df, threshold=0.85):
    indexer = Block(left_on=['block_key', "block_key_end"],
                        right_on=['block_key', "block_key_end"])
    pairs = indexer.index(museum_df, getty_df)
    
    compare = rl.Compare()
    compare.string("clean_artist", "clean_name", method="levenshtein", threshold=threshold, label="name_sim")
    features = compare.compute(pairs, museum_df, getty_df)
    
    candidates = features[features.sum(axis=1) == 1]
    return candidates

# merge on pairs
def get_matched_pairs(candidates, museum_df, getty_df):
    match_pairs = candidates.index.to_frame(index=False)
    match_pairs.columns = ["museum_index", "getty_index"]
    
    merged = (
        match_pairs
        .merge(museum_df, left_on="museum_index", right_index=True)
        .merge(getty_df, left_on="getty_index", right_index=True, suffixes=("_museum", "_getty"))
    )
    return merged

# record fusion
def fuse_records(matched_df):
    fused_df = pd.DataFrame()

    if "Clean_Title" in matched_df.columns:
        fused_df["title"] = matched_df["Clean_Title"]
    elif "title" in matched_df.columns:
        fused_df["title"] = matched_df["title"]

    if "Object Number" in matched_df.columns:
        fused_df["number"] = matched_df["Object Number"]
    elif "main_reference_number" in matched_df.columns:
        fused_df["number"] = matched_df["main_reference_number"]

    if "Department" in matched_df.columns:
        fused_df["department"] = matched_df["Department"]
    elif "department_title" in matched_df.columns:
        fused_df["department"] = matched_df["department_title"]  

    if any("AY" in s for s in matched_df.columns):
        colname = [s for s in matched_df.columns if "AY" in s][0]
        fused_df["accession_year"] = matched_df[colname]

    fused_df["clean_artist"] = matched_df["clean_artist"]

    if "Artist Display Name" in matched_df.columns:
        fused_df["name"] = matched_df["Artist Display Name"]
    elif "artist_title" in matched_df.columns:
        fused_df["name"] = matched_df["artist_title"]  

    fused_df["born"] = matched_df["born"]
    fused_df["died"] = matched_df["died"]
    fused_df["artist_bio"] = matched_df["bio"]
    fused_df['basic_nationality'] = matched_df["basic nationality"]
    fused_df['type'] = matched_df["type"]
     
    return fused_df

# import datasets
Artists = pd.read_csv("Data/imports/Cleaned-Artists.csv")
Chicago = pd.read_csv("Data/Cleaned-Chicago.csv")
Met = pd.read_csv("Data/imports/Cleaned-Met-Objects.csv", keep_default_na = False, na_values = [""]) 

# preprocessing
# standardize artist names across all three datasets
Artists["clean_name"] = (Artists["name"].str.replace(r"^([^,]+),\s*(.+)$", r"\2 \1", regex=True).str.lower().str.strip())
Chicago["clean_artist"] = Chicago["artist_title"].str.lower().str.strip()
Met["clean_artist"] = Met["Artist Display Name"].str.lower().str.strip()

artists_clean = (
    Artists[["x", "name", "clean_name", "bio", "born", "died", "nationality", "basic nationality", "type"]]
    .dropna(subset=["clean_name"])
    .drop_duplicates(subset=["clean_name"])
    .reset_index(drop=True)
)

chicago_artists = (
    Chicago
    .dropna(subset = ["clean_artist"])
    #.drop_duplicates(subset = ["clean_artist"])
    .reset_index(drop=True)
)

met_artists = (
    Met
    .dropna(subset = ["clean_artist"])
    #.drop_duplicates(subset = ["clean_artist"])
    .reset_index(drop=True)
)

artists_clean["block_key"] = artists_clean["clean_name"].str[:3]
chicago_artists["block_key"] = chicago_artists["clean_artist"].str[:3]
met_artists["block_key"] = met_artists["clean_artist"].str[:3]

artists_clean["block_key_end"] = artists_clean["clean_name"].str.split().str[-1].str[:3]
chicago_artists["block_key_end"] = chicago_artists["clean_artist"].str.split().str[-1].str[:3]
met_artists["block_key_end"] = met_artists["clean_artist"].str.split().str[-1].str[:3]

# link & match
chicago_candidates = link_datasets(chicago_artists, artists_clean, threshold=0.85)
chicago_matched_pairs_df = get_matched_pairs(chicago_candidates, chicago_artists, artists_clean)

met_candidates = link_datasets(met_artists, artists_clean, threshold=0.85)
met_matched_pairs_df = get_matched_pairs(met_candidates, met_artists, artists_clean)

# fuse
chicago_fused_df = fuse_records(chicago_matched_pairs_df)
met_fused_df = fuse_records(met_matched_pairs_df)

# export
chicago_fused_df.to_csv('results/chicago_fused.csv', index=False)
met_fused_df.to_csv('results/met_fused.csv', index=False)