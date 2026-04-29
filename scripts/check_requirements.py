#!/usr/bin/env python3

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

IMPORT_TO_PACKAGE = {
    "cv2": "opencv-python",
    "dotenv": "python-dotenv",
    "PIL": "pillow",
    "sklearn": "scikit-learn",
    "yaml": "pyyaml",
}


def normalize_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def read_declared_packages(requirements_file: Path) -> set[str]:
    declared: set[str] = set()
    for raw_line in requirements_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        package = re.split(r"[<>=!~;\[]", line, maxsplit=1)[0].strip()
        if package:
            declared.add(normalize_name(package))
    return declared


def collect_local_modules(source_dir: Path) -> set[str]:
    local_modules: set[str] = set()
    for py_file in source_dir.rglob("*.py"):
        if py_file.name == "__init__.py":
            continue
        local_modules.add(py_file.stem)
    return local_modules


def collect_imports(source_dir: Path) -> set[str]:
    imported: set[str] = set()
    for py_file in source_dir.rglob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.add(alias.name.split(".")[0])
            if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                imported.add(node.module.split(".")[0])
    return imported


def map_import_to_package(module_name: str) -> str:
    mapped = IMPORT_TO_PACKAGE.get(module_name, module_name)
    return normalize_name(mapped)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate imports against requirements file.")
    parser.add_argument(
        "--source-dir", default="src", type=Path, help="Source directory to inspect."
    )
    parser.add_argument(
        "--requirements", default="requirements.txt", type=Path, help="Requirements file."
    )
    args = parser.parse_args()

    if not args.source_dir.exists():
        print(f"Source directory not found: {args.source_dir}")
        return 1
    if not args.requirements.exists():
        print(f"Requirements file not found: {args.requirements}")
        return 1

    local_modules = collect_local_modules(args.source_dir)
    imported_modules = collect_imports(args.source_dir)
    stdlib_modules = set(sys.stdlib_module_names)

    external_modules = {
        module
        for module in imported_modules
        if module not in stdlib_modules and module not in local_modules
    }
    used_packages = {map_import_to_package(module) for module in external_modules}
    declared_packages = read_declared_packages(args.requirements)

    missing = sorted(used_packages - declared_packages)
    extra = sorted(declared_packages - used_packages)

    if not missing and not extra:
        print("Requirements are in sync with imports.")
        return 0

    if missing:
        print("Missing packages in requirements:")
        for package in missing:
            print(f"  - {package}")

    if extra:
        print("Possibly unused packages in requirements:")
        for package in extra:
            print(f"  - {package}")

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
