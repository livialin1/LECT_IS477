rule runall:
    input:
        "results/question1_results.txt",
        "results/historicalperiodbreakdown.png",
        "results/piecesperartist.png",
        "results/topartists.png",
        "results/question2_results.txt",
        "results/mediumbreakdown.png",
        "results/question3_results.txt"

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

