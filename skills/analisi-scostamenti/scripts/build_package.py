"""Build and verify a local GPL skill ZIP from the repository checkout.

Does not publish releases or claim platform compatibility.
SPDX-License-Identifier: GPL-3.0-only
"""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

NAME = "analisi-scostamenti"
VERSION = "2.0.0"
SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]
FILES = (
    "README.md", "SKILL.md", "references/metodi.md", "references/casi-test.md",
    "references/caso-applicativo.md", "references/collaudo-ai-01-rcs-2026.md",
    "references/review-v2.md",
    "scripts/variance_core.py",
    "scripts/build_package.py", "tests/test_variance_core.py",
)


def make_package(out):
    """Refuse invalid inputs or an existing archive; build a fixed manifest."""
    out = Path(out)
    if out.suffix.lower() != ".zip":
        raise ValueError("output must be a ZIP file")
    entries = {name: (SKILL / name).read_bytes() for name in FILES}
    for path, target in (("LICENSE", "LICENSE"), ("LICENSING.md", "LICENSING.md"),
                         ("LICENSES/MIT.txt", "LICENSE-MIT.txt")):
        source = ROOT / path
        if not source.is_file():
            source = SKILL / target
        entries[target] = source.read_bytes()
    if b"GNU GENERAL PUBLIC LICENSE" not in entries["LICENSE"] or b"Version 3" not in entries["LICENSE"]:
        raise ValueError("expected repository GPLv3 license")
    # Links adjusted only inside packaged README, not repository source.
    entries["README.md"] = (entries["README.md"].decode("utf-8")
                             .replace("../../LICENSING.md", "LICENSING.md")
                             .replace("../../.github/workflows/analisi-scostamenti-ci.yml", "https://github.com/finance-destination/finance-ai-toolkit/actions/workflows/analisi-scostamenti-ci.yml")
                             .replace("../../CHANGELOG.md", "https://github.com/finance-destination/finance-ai-toolkit/blob/main/CHANGELOG.md")
                             .encode("utf-8"))
    entries["LICENSING.md"] = entries["LICENSING.md"].replace(b"LICENSES/MIT.txt", b"LICENSE-MIT.txt")
    entries["VERSION.txt"] = (VERSION + "\nGPL-3.0-only\nCandidata; primo collaudo AI esplorativo, UAT formale da completare.\n").encode()
    created = False
    try:
        # x mode prevents replacing any existing archive.
        with ZipFile(out, "x", ZIP_DEFLATED) as z:
            created = True
            for name, data in sorted(entries.items()):
                item = ZipInfo(f"{NAME}/{name}", date_time=(2027, 1, 2, 0, 0, 0))
                item.compress_type = ZIP_DEFLATED
                item.external_attr = 0o100644 << 16
                z.writestr(item, data)
        with ZipFile(out) as z:
            if z.testzip() is not None or len(z.namelist()) != len(entries):
                raise ValueError("zip integrity or manifest error")
            if set(z.namelist()) != {f"{NAME}/{name}" for name in entries}:
                raise ValueError("unexpected archive manifest")
            for name, expected in entries.items():
                if z.read(f"{NAME}/{name}") != expected:
                    raise ValueError(f"mismatch: {name}")
    except Exception:
        if created:
            out.unlink(missing_ok=True)
        raise
    return out


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    print(make_package(args.out))
