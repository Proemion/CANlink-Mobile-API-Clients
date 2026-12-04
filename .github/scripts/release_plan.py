"""Release planning for the packages in this repository, used by .github/workflows/publish.yml.

A GitHub release publishes every package whose version in pyproject.toml is not on
PyPI yet. So to release, bump the versions in a PR, merge it, then publish a GitHub
release. One release can contain several packages, e.g. all packages of a new firmware.

python release_plan.py plan
    Prints two GitHub Actions outputs, both JSON lists of packages:
    build   - all packages. Every run builds and tests all of them.
    release - packages whose version is not on PyPI yet. Only filled when the
              environment variable RELEASE is "true" (a GitHub release was published).
              Fails if a release contains nothing new, so a forgotten version bump
              does not pass silently.

python release_plan.py check-bumps <base commit>
    For PRs: if a spec file changed compared to <base commit>, the packages
    generated from it need a higher version than in <base commit>.
"""

import json
import os
import re
import subprocess
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

# Package folder -> spec files the package is generated from.
PACKAGES = {
    "protobuf/clmprotowrapper": ["protobuf/clmprotowrapper/clmapi.proto"],
    "protobuf/clmprotoclient": [],
    "rest/clmrestclient": ["rest/openapi.json"],
    "rest/clmrestclient_async": ["rest/openapi.json"],
}

# Packages that must always have the same version.
SAME_VERSION = [["rest/clmrestclient", "rest/clmrestclient_async"]]


def read_project(folder: str, text: str | None = None) -> dict:
    if text is None:
        text = Path(folder, "pyproject.toml").read_text(encoding="utf-8")
    return tomllib.loads(text)["project"]


def pypi_name(name: str) -> str:
    """Normalized PyPI project name, e.g. clmrestclient_async -> clmrestclient-async."""
    return re.sub(r"[-_.]+", "-", name).lower()


def is_on_pypi(name: str, version: str) -> bool:
    url = f"https://pypi.org/pypi/{name}/{version}/json"
    try:
        with urllib.request.urlopen(url, timeout=30):
            return True
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return False
        raise


def plan() -> None:
    for group in SAME_VERSION:
        versions = {folder: read_project(folder)["version"] for folder in group}
        if len(set(versions.values())) > 1:
            sys.exit(f"These packages must have the same version: {versions}")

    release_run = os.environ.get("RELEASE") == "true"
    build, release, summary = [], [], []
    for folder in PACKAGES:
        project = read_project(folder)
        package = {"dir": folder, "import": Path(folder).name, "pypi": pypi_name(project["name"])}
        build.append(package)
        if release_run:
            if is_on_pypi(package["pypi"], project["version"]):
                summary.append(f"- {package['pypi']} {project['version']}: already on PyPI, skipped")
            else:
                summary.append(f"- {package['pypi']} {project['version']}: **will be published**")
                release.append(package)

    if release_run:
        report = "\n".join(["## Release plan", *summary, ""])
        print(report, file=sys.stderr)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                f.write(report)
        if not release:
            sys.exit("Nothing to publish: every package version is already on PyPI. Bump a version first.")

    print(f"build={json.dumps(build)}")
    print(f"release={json.dumps(release)}")


def git_show(commit: str, path: str) -> str | None:
    result = subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True)
    return result.stdout.decode("utf-8") if result.returncode == 0 else None


def is_changed(base: str, path: str) -> bool:
    # git diff compares with line endings normalized, unlike a plain byte compare
    return subprocess.run(["git", "diff", "--quiet", base, "--", path]).returncode != 0


def check_bumps(base: str) -> None:
    from packaging.version import Version

    errors = []
    for folder, specs in PACKAGES.items():
        changed = [spec for spec in specs if is_changed(base, spec)]
        if not changed:
            continue
        old_pyproject = git_show(base, f"{folder}/pyproject.toml")
        if old_pyproject is None:
            continue  # new package, nothing to compare with
        old_version = read_project(folder, old_pyproject)["version"]
        new_version = read_project(folder)["version"]
        if Version(new_version) <= Version(old_version):
            errors.append(
                f"{', '.join(changed)} changed, so {folder}/pyproject.toml needs a version "
                f"higher than {old_version} (it has {new_version})"
            )
    if errors:
        sys.exit("\n".join(errors))
    print("OK: every changed spec file comes with a version bump")


def main() -> None:
    if sys.argv[1:2] == ["plan"]:
        plan()
    elif sys.argv[1:2] == ["check-bumps"] and len(sys.argv) == 3:
        check_bumps(sys.argv[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
