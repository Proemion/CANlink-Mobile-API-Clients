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
The GitHub Actions workflow [publish.yml](.github/workflows/publish.yml) builds all packages on every PR. On a
release tag it publishes the packages of that tag to PyPI.

| Tag                         | Publishes                                 |
|-----------------------------|-------------------------------------------|
| `clmprotowrapper-<version>` | `clmprotowrapper`                         |
| `clmprotoclient-<version>`  | `clmprotoclient`                          |
| `clmrestclient-<version>`   | `clmrestclient` and `clmrestclient-async` |

**Versioning:** `clmprotowrapper` and the REST clients follow the firmware API version they are generated from. So the
first three numbers are the API version, for example `3.4.0`. If only the packaging needs a fix (for example a wrong
dependency) and the API stays the same, add or increase a fourth number: `3.4.0.1`, `3.4.0.2`, and so on. This is the
[recommended way](https://packaging.python.org/en/latest/specifications/version-specifiers/#post-releases) for such
fixes. `clmprotoclient` has its own version.

To release a package:
1. Bump the version in its `pyproject.toml` (for the REST clients in both `pyproject.toml` files) and merge the PR.
2. Tag the merge commit on `main` and push the tag, for example:
    ```
    git tag clmprotowrapper-3.4.0.1
    git push origin clmprotowrapper-3.4.0.1
    ```
   You can also create a GitHub release with this tag instead.
3. The workflow checks that the tag version matches the version in `pyproject.toml`, builds the package and then waits
   for approval in the GitHub environment `pypi-<project>`. Once approved, it uploads to PyPI.

### One-time setup
Needed once per PyPI project, for example when a new package is added.
- **PyPI:** each project has a trusted publisher with owner `Proemion`, repository `CANlink-Mobile-API-Clients`,
  workflow `publish.yml` and environment `pypi-<project>` (for example `pypi-clmrestclient-async`). So no API token is
  stored anywhere. For a project that does not exist on PyPI yet, add it as a "pending publisher".
- **GitHub:** one environment per PyPI project (`pypi-clmprotowrapper`, `pypi-clmprotoclient`, `pypi-clmrestclient`,
  `pypi-clmrestclient-async`) with required reviewers, and deployments limited to the release tags above.

## Contribution Guidelines
- The main branch is protected to ensure stability. Direct pushes are not allowed.
- Contributions must be made via Pull Requests (PRs).
- PRs will be reviewed before merging to ensure quality and consistency.
