import argparse, hashlib, os, sys

def compute(path, algo="sha256"):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def verify_file(checksum_file, algo="sha256"):
    results = []
    with open(checksum_file) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"): continue
            parts = line.split(None, 1)
            if len(parts) == 2:
                expected, path = parts
                if path.startswith("*"): path = path[1:]
                try:
                    actual = compute(path, algo)
                    ok = actual == expected.lower()
                    results.append((path, ok, expected, actual))
                except FileNotFoundError:
                    results.append((path, None, expected, "FILE NOT FOUND"))
    return results

def main():
    p = argparse.ArgumentParser(description="Checksum tool")
    sub = p.add_subparsers(dest="cmd")
    c = sub.add_parser("compute")
    c.add_argument("files", nargs="+")
    c.add_argument("-a", "--algo", default="sha256")
    v = sub.add_parser("verify")
    v.add_argument("checksum_file")
    v.add_argument("-a", "--algo", default="sha256")
    g = sub.add_parser("generate")
    g.add_argument("files", nargs="+")
    g.add_argument("-a", "--algo", default="sha256")
    g.add_argument("-o", "--output")
    args = p.parse_args()
    if args.cmd == "compute":
        for f in args.files:
            print(f"{compute(f, args.algo)}  {f}")
    elif args.cmd == "verify":
        results = verify_file(args.checksum_file, args.algo)
        for path, ok, exp, act in results:
            status = "✅" if ok else "❌" if ok is not None else "⚠️"
            print(f"{status} {path}")
    elif args.cmd == "generate":
        lines = []
        for f in args.files:
            h = compute(f, args.algo)
            lines.append(f"{h}  {f}")
            print(f"{h}  {f}")
        if args.output:
            with open(args.output, "w") as out:
                out.write("\n".join(lines) + "\n")
    else: p.print_help()

if __name__ == "__main__":
    main()
