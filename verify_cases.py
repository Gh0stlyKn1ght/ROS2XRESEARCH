"""Verify public case inventories without executing any case code."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
cases = root / "cases"
errors = []
count = 0
# A missing directory takes its own hash list with it.
published = {
    "CVE-2019-15136",
    "CVE-2023-39948",
    "CVE-2023-50257",
    "CVE-2024-28231",
    "CVE-2025-62799",
    "CVE-2026-45097",
}
if cases.is_symlink() or not cases.is_dir():
    raise SystemExit("Invalid or missing cases directory")
bundles = sorted(cases.glob("CVE-*"))
present = {case.name for case in bundles}
errors.extend(f"Missing published case: {name}" for name in sorted(published - present))
errors.extend(f"Unregistered case: {name}" for name in sorted(present - published))
for case in bundles:
    listing = case / "hashes.sha256"
    if case.is_symlink() or listing.is_symlink() or not listing.is_file():
        errors.append(f"Invalid bundle or missing list: {case.name}")
        continue
    expected = {}
    for i, line in enumerate(listing.read_text(encoding="utf-8").splitlines(), 1):
        digest, sep, name = line.partition("  ")
        if not sep or name in expected:
            errors.append(f"{listing}:{i} malformed or duplicate entry")
            continue
        expected[name] = digest
    for path in sorted(case.rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            errors.append(f"Unexpected symlink: {name}")
        elif path.is_file() and path != listing:
            count += 1
            if expected.pop(name, None) != sha256(path.read_bytes()).hexdigest():
                errors.append(f"Unlisted or changed: {name}")
    errors.extend(f"Missing or unexpected entry: {name}" for name in expected)
    for required in ("README.md", "manifest.yaml", "redaction.md", "reproduction.md"):
        if not (case / required).is_file():
            errors.append(f"Missing {case.name}/{required}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Verified {count} files in {len(bundles)} cases")
