#!/usr/bin/env python3
"""
AWARD Replication Package - Environment Verification Script
Validates Python version, required dependencies, and DuckDB Parquet engine.
"""

import sys

def verify():
    print("=" * 60)
    print("AWARD Replication Package: Environment Verification")
    print("=" * 60)
    
    # Check Python version
    py_version = sys.version_info
    print(f"[x] Python version: {py_version.major}.{py_version.minor}.{py_version.micro}")
    if py_version < (3, 10):
        print("    [!] WARNING: Python 3.10+ is recommended.")
    
    # Check packages
    modules = [
        ("duckdb", "DuckDB (OLAP Engine)"),
        ("pyarrow", "Apache Arrow"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
        ("matplotlib", "Matplotlib"),
        ("seaborn", "Seaborn"),
        ("tabulate", "Tabulate"),
    ]
    
    all_ok = True
    for mod_name, label in modules:
        try:
            mod = __import__(mod_name)
            version = getattr(mod, "__version__", "unknown")
            print(f"[x] {label:<25}: OK (v{version})")
        except ImportError as e:
            print(f"[ ] {label:<25}: MISSING ({e})")
            all_ok = False
            
    # Test DuckDB in-memory engine
    if all_ok:
        try:
            import duckdb
            con = duckdb.connect()
            res = con.execute("SELECT 1 + 1 AS test").fetchone()[0]
            if res == 2:
                print("[x] DuckDB In-Memory Execution: OK")
        except Exception as e:
            print(f"[!] DuckDB Execution Error: {e}")
            all_ok = False
            
    print("=" * 60)
    if all_ok:
        print("[SUCCESS] All required dependencies are installed and operational.")
        print("You can now run: jupyter lab notebooks/reproduce_results.ipynb")
    else:
        print("[FAILURE] Some dependencies are missing. Run:")
        print("          pip install -r requirements.txt")
    print("=" * 60)
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(verify())
