#!/usr/bin/env python3
"""Checksum — compute and verify file hashes (MD5, SHA1, SHA256, SHA512)."""
import sys, hashlib
def compute(path, algo="sha256"):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: checksum.py <file> [algo] [--verify HASH]"); sys.exit(1)
    path = sys.argv[1]; algo = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else "sha256"
    digest = compute(path, algo)
    if "--verify" in sys.argv:
        expected = sys.argv[sys.argv.index("--verify")+1].lower()
        match = digest == expected
        print(f"{'✅ MATCH' if match else '❌ MISMATCH'}: {digest}")
    else:
        print(f"{algo}: {digest}  {path}")
