from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "apps" / "all.txt"
OUTPUT = ROOT / "mihomo"

pattern = re.compile(
    r"[A-Za-z_][A-Za-z0-9_]*"
    r"(\.[A-Za-z_][A-Za-z0-9_]*)+"
)

packages = set()

for line in SOURCE.read_text(encoding="utf-8").splitlines():
    package = line.strip()

    if not package or package.startswith("#"):
        continue

    if not pattern.fullmatch(package):
        raise ValueError(f"Invalid package: {package}")

    packages.add(package)

packages = sorted(packages)

if not packages:
    raise ValueError("Package list is empty")

OUTPUT.mkdir(parents=True, exist_ok=True)

exclude = "tun:\n  exclude-package:\n"
exclude += "".join(f'    - "{p}"\n' for p in packages)

rules = "payload:\n"
rules += "".join(f'  - "PROCESS-NAME,{p}"\n' for p in packages)

(OUTPUT / "exclude-package.yaml").write_text(
    exclude, encoding="utf-8"
)

(OUTPUT / "ru-apps.yaml").write_text(
    rules, encoding="utf-8"
)

print(f"Generated Mihomo lists: {len(packages)} packages")
