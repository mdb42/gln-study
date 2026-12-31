"""Reproduce the import comparison with Python 3.11+ and Git, without running Lean."""
import argparse
from collections import defaultdict
import re
import subprocess

PIN = "9924a353b78b2920c20fdf585ae0e302d6206451"
RH = "GaussianModel.Foundations.RiemannHypothesisAndCodes"
ABC = "AbcConjecture.NumberFields.Effective.Main"
ZEROS = "GaussianModel.Foundations.Hecke.RealZeros"
MAIN = "GaussianModel.Foundations.Hecke.Main"
HEADER = re.compile(r"(?:(?:public|private|meta) )*import (?:all )?(\S+)")


def read_imports(repo):
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args]).decode("utf-8").splitlines()

    def module(path):
        return path.removesuffix(".lean").replace("/", ".")

    paths = [
        p for p in git("ls-tree", "-r", "--name-only", PIN) if p.endswith(".lean")
    ]
    modules = {module(p) for p in paths}
    if len(paths) != len(modules):
        raise ValueError("Ambiguous module path")
    graph = defaultdict(set)
    for line in git("grep", "-E", r"(^|[[:space:]])import([[:space:]]|$)", PIN, "--", "*.lean"):
        _, path, source = line.split(":", 2)
        match = HEADER.fullmatch(source.strip())
        if not match:
            raise ValueError(line)
        edges = graph[module(path)]
        target = match[1]
        if target in modules:
            edges.add(target)
        elif target.split(".")[0] not in {"Lean", "Mathlib"}:
            raise ValueError(line)
    if graph.keys() != modules:
        raise ValueError("Missing or unexpected import headers")
    return dict(graph)


def closure(graph, root):
    seen, todo = set(), [root]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(graph[current] - seen)
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="Path to a local gln Git repository containing the pinned commit")
    graph = read_imports(parser.parse_args().repo)
    rh, abc, zeros, main = [closure(graph, root) for root in (RH, ABC, ZEROS, MAIN)]
    counts = [
        ("RH", rh, 649), ("abc", abc, 2535), ("RH and abc", rh & abc, 0),
        ("RealZeros", zeros, 34), ("Hecke.Main", main, 61),
        ("Both Hecke imports combined", main | zeros, 61),
        ("Added by Hecke.Main", main - zeros, 27),
        ("Hecke files outside RH", (main | zeros) - rh, 0),
    ]
    for label, files, expected in counts:
        print(f"{label}: {len(files)}")
    if any(len(files) != expected for _, files, expected in counts):
        raise SystemExit("Counts differ from the published table")


if __name__ == "__main__":
    main()
