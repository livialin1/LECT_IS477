rule ChicagoCleaning:
    input: 
        "Data/imports/AIofChicago.jsonl"
    output:
        "results/Cleaned-Chicago.csv"
    shell:
        "python scripts/ChicagoCleaning.py"

rule record_fusion:
    input: 
        "Data/imports/Cleaned-Artists.csv",
        "results/Cleaned-Chicago.csv",
        "Data/imports/Cleaned-Met-Objects.csv"
    output:
        "chicago_fused.csv",
        "met_fused.csv"
    shell: 
        "python scripts/record_fusion.py"