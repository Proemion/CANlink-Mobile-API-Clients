"""Release planning for the packages in this repository, used by .github/workflows/publish.yml.

A push to main publishes every package whose version in pyproject.toml is not on
PyPI yet. So to release, bump the versions in a PR and merge it. One merge can
release several packages, e.g. all packages of a new firmware.

python release_plan.py plan
    Prints two GitHub Actions outputs, both JSON lists of packages:
    build   - all packages. Every run builds and tests all of them.
    release - packages whose version is not on PyPI yet. Only filled when the
              environment variable RELEASE is "true" (a push to main).

python release_plan.py check-bumps <base commit>
    For PRs: if a spec file changed compared to <base commit>, the packages
    generated from it need a higher version than in <base commit>.

python release_plan.py github-release
    After the uploads: creates a GitHub release per package, e.g. clmprotowrapper-4.0.0,
    for the packages in RELEASE whose publish job succeeded. Packages in a SAME_VERSION
    group share one release, named after the first one, e.g. clmrestclient-4.0.0.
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
                summary.append(f"- {package['pypi']} {project['version']}: **new, waits for approval**")
                release.append(package)

    if release_run:
        report = "\n".join(["## Release plan", *summary, ""])
        print(report, file=sys.stderr)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                f.write(report)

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


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE, text=True).stdout


def release_name(folder: str) -> str:
    """Release name of a package, e.g. clmrestclient for both REST clients."""
    for group in SAME_VERSION:
        if folder in group:
            folder = group[0]
    return pypi_name(read_project(folder)["name"])


def github_release() -> None:
    from packaging.version import InvalidVersion, Version

    repo = os.environ["GITHUB_REPOSITORY"]
    jobs = f"repos/{repo}/actions/runs/{os.environ['GITHUB_RUN_ID']}/jobs"
    succeeded = set(gh("api", "--paginate", jobs, "--jq", '.jobs[] | select(.conclusion == "success") | .name').splitlines())
    existing = gh("api", "--paginate", f"repos/{repo}/releases", "--jq", ".[].tag_name").split()

    releases: dict[tuple[str, str], list[str]] = {}  # (name, version) -> PyPI names
    for package in json.loads(os.environ["RELEASE"]):
        version = read_project(package["dir"])["version"]
        releases.setdefault((release_name(package["dir"]), version), []).append(package["pypi"])

    for (name, version), packages in releases.items():
        tag = f"{name}-{version}"
        if tag in existing:
            print(f"{tag}: release exists already, skipped")
            continue
        # Same as the publish job name in publish.yml
        missing = [pypi for pypi in packages if f"Publish {pypi}" not in succeeded]
        if missing:
            print(f"::warning::No release {tag}, since {', '.join(missing)} was not published")
            continue

        links = [f"- [{pypi} {version}](https://pypi.org/project/{pypi}/{version}/)" for pypi in packages]
        notes = "\n".join(["Published to PyPI:", *links, ""])
        args = ["release", "create", tag, "--target", os.environ["GITHUB_SHA"], "--title", f"{name} {version}", "--notes", notes]
        # Also list the merged PRs since the previous release of the same package, if there is one
        previous = {}
        for old_tag in existing:
            if old_tag.startswith(f"{name}-"):
                try:
                    previous[Version(old_tag.removeprefix(f"{name}-"))] = old_tag
                except InvalidVersion:
                    pass  # another package, e.g. clmrestclient-async-1.0.0 for clmrestclient
        if previous:
            args += ["--generate-notes", "--notes-start-tag", previous[max(previous)]]
        gh(*args)
        print(f"{tag}: release created")


def main() -> None:
    if sys.argv[1:2] == ["plan"]:
        plan()
    elif sys.argv[1:2] == ["check-bumps"] and len(sys.argv) == 3:
        check_bumps(sys.argv[2])
    elif sys.argv[1:2] == ["github-release"]:
        github_release()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
