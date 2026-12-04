"""Print the packages to build as a JSON list for the GitHub Actions matrix.

On a release tag (<prefix>-<version>, for example clmrestclient-3.4.0) only the packages
of that prefix are selected, and the version in their pyproject.toml must match
the tag. On any other ref all packages are selected.
"""

import json
import os
import re
import sys
import tomllib
from pathlib import Path

# Tag prefix -> package folders released together under that tag.
RELEASES = {
    "clmprotowrapper": ["protobuf/clmprotowrapper"],
    "clmprotoclient": ["protobuf/clmprotoclient"],
    # One tag for both REST clients, since they always share a version.
    "clmrestclient": ["rest/clmrestclient", "rest/clmrestclient_async"],
}


def read_project(folder: str) -> dict:
    return tomllib.loads(Path(folder, "pyproject.toml").read_text(encoding="utf-8"))["project"]


def main() -> None:
    ref = os.environ.get("GITHUB_REF", "")

    if ref.startswith("refs/tags/"):
        tag = ref.removeprefix("refs/tags/")
        prefix, _, version = tag.rpartition("-")
        if prefix not in RELEASES or not version:
            expected = ", ".join(f"{p}-<version>" for p in RELEASES)
            sys.exit(f"Unknown release tag '{tag}'. Expected one of: {expected}")
        folders = RELEASES[prefix]
        for folder in folders:
            project_version = read_project(folder)["version"]
            if project_version != version:
                sys.exit(f"{folder}/pyproject.toml has version {project_version}, but the tag '{tag}' says {version}")
    else:
        folders = [folder for group in RELEASES.values() for folder in group]

    packages = []
    for folder in folders:
        name = read_project(folder)["name"]
        packages.append({
            "dir": folder,
            "import": Path(folder).name,
            # Normalized PyPI project name, e.g. clmrestclient_async -> clmrestclient-async
            "pypi": re.sub(r"[-_.]+", "-", name).lower(),
        })
    print(json.dumps(packages))


if __name__ == "__main__":
    main()
