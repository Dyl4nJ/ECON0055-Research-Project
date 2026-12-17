"""Reproduce the paper's calculations, simulations, checks and figures."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "results"


def run(script, report):
    print(f"Running {script}", flush=True)
    with (OUTPUT / report).open("w", encoding="utf-8") as stream:
        subprocess.run(
            [sys.executable, str(ROOT / script)],
            cwd=OUTPUT,
            stdout=stream,
            check=True,
        )


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    run("model.py", "results.txt")
    run("checks.py", "checks.txt")
    subprocess.run([sys.executable, str(ROOT / "plots.py")], cwd=OUTPUT, check=True)
    print(f"Baseline grid and step-size checks passed. See {OUTPUT}")
