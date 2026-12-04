# Introduction
This repository is a collection of Python API clients for interacting with the Proemion CANlink mobile 10000 (CLM10k).
It is an open source project. So anyone is encouraged to contribute.

## List of clients
The CLM10k has two local APIs: a protobuf API over websocket and a REST API over HTTPS. This repository has one folder
per API, and each folder holds one Python package per subfolder:

| Folder                                                   | API      | What it is                                                            |
|----------------------------------------------------------|----------|-----------------------------------------------------------------------|
| [protobuf/clmprotowrapper](protobuf/clmprotowrapper)     | Protobuf | Python bindings generated from `clmapi.proto`                         |
| [protobuf/clmprotoclient](protobuf/clmprotoclient)       | Protobuf | Websocket client on top of `clmprotowrapper`, plus the `clmshell` CLI |
| [rest/clmrestclient](rest/clmrestclient)                 | REST     | Synchronous client (urllib3)                                          |
| [rest/clmrestclient_async](rest/clmrestclient_async)     | REST     | Asynchronous client (httpx)                                           |

All packages are on PyPI. For usage of the protobuf packages, see the README in their folders.
For the REST clients (install, usage and generate), see [rest/README.md](rest/README.md).

## Releases
The GitHub Actions workflow [publish.yml](.github/workflows/publish.yml) builds and tests all packages on every PR and
on every merge to `main`. When a GitHub release is published, it publishes every package whose version in
`pyproject.toml` is not on PyPI yet. So one release can contain several packages.

**Versioning:** `clmprotowrapper` and the REST clients follow the firmware API version they are generated from. So the
first three numbers are the API version, for example `3.4.0`. If only the packaging needs a fix (for example a wrong
dependency) and the API stays the same, add or increase a fourth number: `3.4.0.1`, `3.4.0.2`, and so on. This is the
[recommended way](https://packaging.python.org/en/latest/specifications/version-specifiers/#post-releases) for such
fixes. `clmprotoclient` has its own version.

To release:
1. In a PR, bump the version in the `pyproject.toml` of each package you want to release. The two REST clients always
   have the same version, so bump both. Merge the PR.
2. On GitHub, go to **Releases** → **Draft a new release**. Create a new tag on `main`, for example `v3.5.0` for
   firmware 3.5.0. In the title and notes, list the packages and versions in this release. Then **Publish release**.
3. The workflow checks which package versions are not on PyPI yet (see the run summary), builds them and then waits for
   approval in the GitHub environment `pypi-<project>` (**Actions** tab → the run → **Review deployments**).
4. Once approved, it uploads to PyPI. If the release contains no new version at all, the workflow fails instead, since
   a version bump was probably forgotten.

**For example**, for a new firmware 3.5.0 you update `clmapi.proto` and `openapi.json`, regenerate, and bump
`clmprotowrapper` and both REST clients to `3.5.0` in one PR. The release `v3.5.0` then publishes those three and
skips `clmprotoclient`, since its version is already on PyPI.

CI also checks every PR: if `clmapi.proto` or `openapi.json` changed, the packages generated from it need a higher
version. So a spec change cannot reach `main` without a version bump for all packages generated from it.

### One-time setup
Needed once per PyPI project, for example when a new package is added.
- **PyPI:** each project has a trusted publisher with owner `Proemion`, repository `CANlink-Mobile-API-Clients`,
  workflow `publish.yml` and environment `pypi-<project>` (for example `pypi-clmrestclient-async`). So no API token is
  stored anywhere. For a project that does not exist on PyPI yet, add it as a "pending publisher".
- **GitHub:** one environment per PyPI project (`pypi-clmprotowrapper`, `pypi-clmprotoclient`, `pypi-clmrestclient`,
  `pypi-clmrestclient-async`) with required reviewers. Under deployment branches and tags, allow tags only (tag
  pattern `*`): a release runs on its tag, not on `main`, so a rule for `main` alone would block every release.

## Contribution Guidelines
- The main branch is protected to ensure stability. Direct pushes are not allowed.
- Contributions must be made via Pull Requests (PRs).
- PRs will be reviewed before merging to ensure quality and consistency.
