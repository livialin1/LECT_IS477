from hashing import compute_file_hash, check_hash

EH_chicago_fused = "7f8b39448557c66358138d5d08098f30c401ce02064852b346a9be51ff7f77ad"
EH_met_fused = "cb8c078aef855758062adacbc02e5e608094fb57503a03c5ac91ce3e46cdc99e"

check_hash("results/met_fused.csv", EH_met_fused, "results/fusedhashes.txt")
check_hash("results/chicago_fused.csv", EH_chicago_fused, "results/fusedhashes.txt")