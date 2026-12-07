rule ChicagoCleaning:
    input: 
        "Data/imports/AIofChicago.jsonl"
    output:
        "Data/Cleaned-Chicago.csv"
    shell:
        "python scripts/ChicagoCleaning.py"

rule record_fusion:
    input: 
        "Data/imports/Cleaned-Artists.csv",
        "Data/Cleaned-Chicago.csv",
        "Data/imports/Cleaned-Met-Objects.csv"
    output:
        "results/chicago_fused.csv",
        "results/met_fused.csv"
    shell: 
        "python scripts/record_fusion.py"

