# Introduction
This repository is a collection of Python API clients for interacting with the Proemion CANlink mobile 10000 (CLM10k).
It is an open source project. So anyone is encouraged to contribute.

## List of clients
The CLM10k has two local APIs: a protobuf API over websocket and a REST API over HTTPS. Each folder in this repository
is one Python package:

| Folder                                               | API      | What it is                                                              |
|------------------------------------------------------|----------|-------------------------------------------------------------------------|
| [clmprotowrapper](clmprotowrapper)                   | Protobuf | Python bindings generated from `clmapi.proto`                           |
| [clmprotoclient](clmprotoclient)                     | Protobuf | Websocket client on top of `clmprotowrapper`, plus the `clmshell` CLI   |
| [clm10k_api_client](clm10k_api_client)               | REST     | Synchronous client (urllib3)                                            |
| [clm10k_api_client_async](clm10k_api_client_async)   | REST     | Asynchronous client (httpx)                                             |

The protobuf packages are on PyPI. See the README in their folders. The REST clients are described below.

## REST API clients
Both REST clients are generated from the [CLM10k API OpenAPI specification](https://docs.proemion.com/canlink-mobile-10000-api/)
(`openapi.json` in this folder) with [OpenAPI Generator](https://openapi-generator.tech/).

### Install
Replace `<ref>` with a release tag or a branch name.

Synchronous client:
```
pip install "git+https://github.com/Proemion/CANlink-Mobile-API-Clients.git@<ref>#subdirectory=clm10k_api_client"
```

Asynchronous client:
```
pip install "git+https://github.com/Proemion/CANlink-Mobile-API-Clients.git@<ref>#subdirectory=clm10k_api_client_async"
```

### Usage
Refer to the example scripts:
- Synchronous client: [clm10k_api_client/tests/test_sync_client.py](clm10k_api_client/tests/test_sync_client.py)
- Asynchronous client: [clm10k_api_client_async/tests/test_async_client.py](clm10k_api_client_async/tests/test_async_client.py)

The scripts connect to `https://localhost:8080`. If your device is only reachable through another host (for example a
Raspberry Pi in the network of the device), you can forward the API to `localhost:8080` with an SSH tunnel:
```
ssh -L 8080:192.168.82.1:443 pi@x.x.x.x
```

### Generate
Run all commands from the root of this repository.

1. Install openapi-generator-cli, with npm or pip:
    ```
    npm install -g @openapitools/openapi-generator-cli
    ```
    ```
    pip install openapi-generator-cli
    ```

2. Download the OpenAPI specification from [docs.proemion.com](https://docs.proemion.com/canlink-mobile-10000-api/)
   and replace `openapi.json` with it.

3. Generate the two clients. Replace `<version>` with the API version:
    ```
    openapi-generator-cli generate -i openapi.json -g python -o ./clm10k_api_client --additional-properties="packageName=clm10k_api_client,packageVersion=<version>"
    ```
    ```
    openapi-generator-cli generate -i openapi.json -g python -o ./clm10k_api_client_async --additional-properties="library=httpx,packageName=clm10k_api_client_async,packageVersion=<version>"
    ```

4. Delete the generated `test` folder in both client folders. We write our own tests, so we do not keep the generated
   ones. (Only `test`, not `tests`: `tests` holds our own scripts.)

5. Delete other generated files that were not in the previous release (for example `.github/`, `.gitlab-ci.yml`,
   `.travis.yml`, `git_push.sh`), unless you can justify why they should be included.

6. The generator overwrites `pyproject.toml`. So restore the metadata (authors, license, project URLs) in
   [clm10k_api_client/pyproject.toml](clm10k_api_client/pyproject.toml) and
   [clm10k_api_client_async/pyproject.toml](clm10k_api_client_async/pyproject.toml).

7. Test the generated clients in a fresh virtual environment:
    ```
    pip install ./clm10k_api_client ./clm10k_api_client_async
    python clm10k_api_client/tests/test_sync_client.py
    python clm10k_api_client_async/tests/test_async_client.py
    ```
   Both scripts should run without exceptions.

### Release
After the PR is merged, draft a new GitHub release. Since this repository holds more than one package, the tag is
`rest-<version>`, for example `rest-3.4.0`. The version must match the version in the two `pyproject.toml` files.

## Contribution Guidelines
- The main branch is protected to ensure stability. Direct pushes are not allowed.
- Contributions must be made via Pull Requests (PRs).
- PRs will be reviewed before merging to ensure quality and consistency.
