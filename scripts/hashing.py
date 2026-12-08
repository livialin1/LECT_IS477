import hashlib

def compute_file_hash(file_path, algorithm='sha256'):
    """Compute the hash of a file using the specified algorithm."""
    hash_func = hashlib.new(algorithm)
    
    with open(file_path, 'rb') as file:
        # Read the file in chunks of 8192 bytes
        while chunk := file.read(8192):
            hash_func.update(chunk)
    
    return hash_func.hexdigest()

def check_hash(file_path, expected_hash, result_file):
    """Check the computed hash against the expected hash"""

    computed_hash = compute_file_hash(file_path)

    if computed_hash != expected_hash:
        with open(result_file, "at") as f:
            f.write(f"WARNING: Computed hash does not match expected has for " + file_path + "\n")

        print(f"WARNING: Computed hash does not match expected has for {file_path}")
    else:
        with open(result_file, "at") as f:
            f.write("INFO: Computed hash matches expected hash for " + file_path + "\n")

        print(f"INFO: Computed hash matches expected hash for {file_path}")

# run from good versions
EH_AIofChicago = "067b59efb271d9b1849f57a1084f7d7a30ae4c1f170484e39712da9fab61b3ba"
EH_Artists = "8db6d72d6161f1516d1444b1f02d2872c2a179eef308bd66318594b12cb7c488"
EH_Cleaned_Artists = "b169bc89d7ad92a37e439a7db790e992b5937c32492955d1b3dc26703213cc89"
EH_Cleaned_Met = "486d2a86118bcaf710db00324ae96773f3ece73e3157408cbf69736dc5f44cc0"

EH_Cleaned_Chicago = "60cacd889253cd6058e29b19b75ab05cabc3e7e574a954a8d7e961813a3a01a6"

EH_chicago_fused = "7f8b39448557c66358138d5d08098f30c401ce02064852b346a9be51ff7f77ad"
EH_met_fused = "cb8c078aef855758062adacbc02e5e608094fb57503a03c5ac91ce3e46cdc99e"

