rule ChicagoCleaning:
    input: 
        "Data/imports/AIofChicago.jsonl"
    output:
        "results/Cleaned-Chicago.csv"
    shell:
        "python scripts/ChicagoCleaning.py"

