"""Print the lowest protobuf version that a pyproject.toml allows.

CI installs exactly this version and imports clmapi_pb2.py with it. Background
is issue #15: clmapi_pb2.py fails at import if protobuf is older than the
version it was generated with, so the protobuf floor must not be lower.

Usage: python protobuf_floor.py <path to pyproject.toml>
"""

import sys
import tomllib

from packaging.requirements import Requirement
from packaging.version import Version


def main() -> None:
    pyproject = sys.argv[1]
    with open(pyproject, "rb") as f:
        dependencies = tomllib.load(f)["project"]["dependencies"]

    protobuf = next((r for r in map(Requirement, dependencies) if r.name == "protobuf"), None)
    if protobuf is None:
        sys.exit(f"No protobuf dependency in {pyproject}")

    floors = [Version(s.version) for s in protobuf.specifier if s.operator in (">=", "==", "~=")]
    if not floors:
        sys.exit(f"The protobuf dependency in {pyproject} has no lower bound: {protobuf}")
    print(max(floors))


if __name__ == "__main__":
    main()
