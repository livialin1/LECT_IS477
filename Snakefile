rule runall:
    input:
        "results/question1_results.txt",
        "results/historicalperiodbreakdown.png",
        "results/piecesperartist.png",
        "results/topartists.png",
        "results/question2_results.txt",
        "results/mediumbreakdown.png",
        "results/question3_results.txt",
        "results/importshashes.txt",
        "results/chicagohash.txt",
        "results/fusedhashes.txt"

rule checkimports:
    input:
        "Data/imports/Artists.csv",
        "Data/imports/AIofChicago.jsonl",
        "Data/imports/Cleaned-Artists.csv", 
        "Data/imports/Cleaned-Met-Objects.csv"
    output:
        "results/importshashes.txt"
    shell:
        "python scripts/checkimports.py"

rule ChicagoCleaning:
    input: 
        "Data/imports/AIofChicago.jsonl"
    output:
        "Data/Cleaned-Chicago.csv",
        "results/chicagohash.txt"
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

rule checkfused:
    input:
        "results/chicago_fused.csv",
        "results/met_fused.csv"
    output:
        "results/fusedhashes.txt"
    shell:
        "python scripts/checkfused.py"

rule question1:
    input:
        "results/met_fused.csv",
        "results/chicago_fused.csv"
    output:
        "results/question1_results.txt",
        "results/historicalperiodbreakdown.png"
    shell:
        "python scripts/question1.py"

rule question2:
    input:
        "results/met_fused.csv",
        "results/chicago_fused.csv"
    output:
        "results/piecesperartist.png",
        "results/topartists.png",
        "results/question2_results.txt"
    shell:
        "python scripts/question2.py"


rule question3:
    input:
        "results/met_fused.csv",
        "results/chicago_fused.csv"
    output:
        "results/mediumbreakdown.png",
        "results/question3_results.txt"
    shell:
        "python scripts/question3.py"

