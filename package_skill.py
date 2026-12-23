"""Build a reproducible ZIP from an explicit allowlist of public skill files."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
FILES = (
    "LICENSE",
    "README.md",
    "SKILL.md",
    "assets/comparison.json",
    "assets/report_template.md",
    "references/business_frameworks.md",
    "references/evaluation_methodology.md",
    "references/modes.md",
    "scripts/business_evaluator.py",
    "scripts/compare_scenarios.py",
    "scripts/financial_calculator.py",
    "tests/test_calculators.py",
    "tests/test_scenarios.py",
)


def build() -> bytes:
    """Store normalized text with fixed timestamps and no local metadata."""
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for relative in FILES:
            name = "startuplab/" + relative
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_text(encoding="utf-8"))
    return output.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    path = ROOT / "startuplab.zip"
    if parser.parse_args().check:
        if not path.exists() or path.read_bytes() != build():
            parser.error("rebuild startuplab.zip with python package_skill.py")
    else:
        path.write_bytes(build())
