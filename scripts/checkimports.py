from hashing import compute_file_hash, check_hash

EH_AIofChicago = "067b59efb271d9b1849f57a1084f7d7a30ae4c1f170484e39712da9fab61b3ba"
EH_Artists = "8db6d72d6161f1516d1444b1f02d2872c2a179eef308bd66318594b12cb7c488"
EH_Cleaned_Artists = "b169bc89d7ad92a37e439a7db790e992b5937c32492955d1b3dc26703213cc89"
EH_Cleaned_Met = "486d2a86118bcaf710db00324ae96773f3ece73e3157408cbf69736dc5f44cc0"

check_hash("Data/imports/Artists.csv", EH_Artists, "results/importshashes.txt")
check_hash("Data/imports/AIofChicago.jsonl", EH_AIofChicago, "results/importshashes.txt")
check_hash("Data/imports/Cleaned-Artists.csv", EH_Cleaned_Artists, "results/importshashes.txt")
check_hash("Data/imports/Cleaned-Met-Objects.csv", EH_Cleaned_Met, "results/importshashes.txt")