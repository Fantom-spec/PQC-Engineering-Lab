from algorithms.ml_kem import ML_KEM
from benchmark.time import time_required
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "benchmarks" / "raw"
RESULTS_DIR = BASE_DIR / "benchmarks" / "results"
RAW_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
raw_path = RAW_DIR / f"ml_kem_{timestamp}.json"
results_path = RESULTS_DIR / f"ml_kem_{timestamp}.json"
raw_results = {}
summary_results = {}

for name, kem in ML_KEM.items():
    result = time_required(kem)
    raw_results[name] = result["raw"]
    summary_results[name] = {
        "keygen": result["keygen"],
        "encaps": result["encaps"],
        "decaps": result["decaps"],
        "public_key_size": result["public_key_size"],
        "secret_key_size": result["secret_key_size"],
        "ciphertext_size": result["ciphertext_size"],
        "shared_secret_size": result["shared_secret_size"],
    }
    print(f"\n===== {name} =====")
    print("Key generation:")
    print(f"  Mean       : {result['keygen']['mean']:.4f} ms")
    print(f"  Median     : {result['keygen']['median']:.4f} ms")
    print(f"  Std Dev    : {result['keygen']['stdev']:.4f} ms")
    print(f"  P95        : {result['keygen']['p95']:.4f} ms")
    print(f"  P99        : {result['keygen']['p99']:.4f} ms")
    print(f"  Min        : {result['keygen']['min']:.4f} ms")
    print(f"  Max        : {result['keygen']['max']:.4f} ms")
    print("Encapsulation:")
    print(f"  Mean       : {result['encaps']['mean']:.4f} ms")
    print(f"  Median     : {result['encaps']['median']:.4f} ms")
    print(f"  Std Dev    : {result['encaps']['stdev']:.4f} ms")
    print(f"  P95        : {result['encaps']['p95']:.4f} ms")
    print("Decapsulation:")
    print(f"  Mean       : {result['decaps']['mean']:.4f} ms")
    print(f"  Median     : {result['decaps']['median']:.4f} ms")
    print(f"  Std Dev    : {result['decaps']['stdev']:.4f} ms")
    print(f"  P95        : {result['decaps']['p95']:.4f} ms")
    print(f"Public key     : {result['public_key_size']} bytes")
    print(f"Secret key     : {result['secret_key_size']} bytes")
    print(f"Ciphertext     : {result['ciphertext_size']} bytes")
    print(f"Shared secret  : {result['shared_secret_size']} bytes")
with open(raw_path, "w") as f:
    json.dump(raw_results, f, indent=4)
with open(results_path, "w") as f:
    json.dump(summary_results, f, indent=4)
print(f"\nRaw benchmark saved to: {raw_path}")
print(f"Summary saved to:       {results_path}")