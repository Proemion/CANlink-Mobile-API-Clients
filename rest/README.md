# REST API clients
Python clients for the local REST API of the CANlink mobile 10000 (CLM10k):
- `clmrestclient`: synchronous client (urllib3)
- `clmrestclient_async`: asynchronous client (httpx)

Both clients are generated from the [CLM10k API OpenAPI specification](https://docs.proemion.com/canlink-mobile-10000-api/)
(`openapi.json` in this folder) with [OpenAPI Generator](https://openapi-generator.tech/). Both always have the same
version, which matches the API version, for example `3.4.0`. A post-release number, for example `3.4.0.post1`, is only
for packaging fixes with the same `openapi.json`.

## Install
Install from PyPI using `pip`:
```
pip install clmrestclient
```
```
pip install clmrestclient-async
```

To install a version that is not released yet, install from git. Replace `<ref>` with a tag or a branch name:
```
pip install "git+https://github.com/Proemion/CANlink-Mobile-API-Clients.git@<ref>#subdirectory=rest/clmrestclient"
```
```
pip install "git+https://github.com/Proemion/CANlink-Mobile-API-Clients.git@<ref>#subdirectory=rest/clmrestclient_async"
```

## Usage
Refer to the example scripts:
- Synchronous client: [clmrestclient/tests/test_sync_client.py](clmrestclient/tests/test_sync_client.py)
- Asynchronous client: [clmrestclient_async/tests/test_async_client.py](clmrestclient_async/tests/test_async_client.py)

The scripts connect to `https://localhost:8080`. If your device is only reachable through another host (for example a
Raspberry Pi in the network of the device), you can forward the API to `localhost:8080` with an SSH tunnel:
```
ssh -L 8080:192.168.82.1:443 pi@x.x.x.x
```

## Generate
Run all commands from this `rest` folder. `openapitools.json` pins the generator version, and the npm version of
openapi-generator-cli only reads it from the current folder.

1. Install openapi-generator-cli, with npm or pip (both need Java):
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
    openapi-generator-cli generate -i openapi.json -g python -o ./clmrestclient --additional-properties="packageName=clmrestclient,packageVersion=<version>"
    ```
    ```
    openapi-generator-cli generate -i openapi.json -g python -o ./clmrestclient_async --additional-properties="library=httpx,packageName=clmrestclient_async,packageVersion=<version>"
    ```

4. Delete the generated `test` folder in both client folders. We write our own tests, so we do not keep the generated
   ones. (Only `test`, not `tests`: `tests` holds our own scripts.)

5. Delete other generated files that we do not use: `.github/`, `.gitlab-ci.yml`, `.travis.yml` and `git_push.sh`.

6. The generator does not delete files from an older version. So also delete every file in the client folders that is
   not listed in `.openapi-generator/FILES` anymore, except `tests/`, `LICENSE.txt` and `.openapi-generator-ignore`.
   **For example**, the 3.4.0 specification moved the download endpoints into `FileTransferApi`, so the old
   `downloads_api.py` had to go.

7. The generator overwrites `pyproject.toml` and `README.md` in both client folders. So restore:
   - the metadata (authors, license, project URLs) in [clmrestclient/pyproject.toml](clmrestclient/pyproject.toml) and
     [clmrestclient_async/pyproject.toml](clmrestclient_async/pyproject.toml)
   - the dev dependencies without `tox` in both `pyproject.toml` files (see step 8)
   - the "Installation & Usage" section (PyPI and git) in [clmrestclient/README.md](clmrestclient/README.md) and
     [clmrestclient_async/README.md](clmrestclient_async/README.md)

8. The generator also writes `setup.py`, `tox.ini` and `test-requirements.txt` by default. We do not use them: all
   package metadata is in `pyproject.toml`, and `tox.ini` with its `test-requirements.txt` only runs the generated
   tests that we delete in step 4. So both client folders list these files in `.openapi-generator-ignore`, and the
   generator skips them. Make sure that none of them is in the client folders. If one is there, delete it and add it to
   `.openapi-generator-ignore` again.

9. Test the generated clients in a fresh virtual environment:
    ```
    pip install ./clmrestclient ./clmrestclient_async
    python clmrestclient/tests/test_sync_client.py
    python clmrestclient_async/tests/test_async_client.py
    ```
   Both scripts should run without exceptions.

## Release
Bump the version in both `pyproject.toml` files in your PR. After the merge and the approval, CI publishes both clients
to PyPI and creates the GitHub release `clmrestclient-<version>`. See [Releases](../README.md#releases) for details.
