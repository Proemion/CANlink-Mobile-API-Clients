# Overview
The repo hosts asynchronous (using httpx) and synchronous python clients (using urllib3) for [CLM10k API](https://docs.proemion.com/canlink-mobile-10000-api/). Both these clients are generated using [OpenApi Generator](https://openapi-generator.tech/).

# Steps
### 1. Download and install openapi-generator
- Option 1: Using npm
    ```
    npm install -g @openapitools/openapi-generator-cli
    ```

- Option 2: Using pip
    ```
    pip install openapi-generator-cli
    ```

### 2. Download openapi specification document for CLM 10k
[Download Link](https://docs.proemion.com/canlink-mobile-10000-api/)

### 3. Generate clients
#### a. Synchronous client
Replace `packageVersion` accordingly
```
openapi-generator-cli generate -i openapi.json -g python -o ./sync_client  --additional-properties="packageName=clm10k_api_client,packageVersion=1.6.1"
```

#### b. Asynchronous client
Replace `packageVersion` accordingly
```
openapi-generator-cli generate -i openapi.json -g python -o ./async_client  --additional-properties="library=httpx,packageName=clm10k_api_client_async,packageVersion=1.6.1"
```

### 4. Remove test folder inside `async_client` and `sync_client` folders
The test files are to be self implemented. So we just delete the `sync_client/test` and `async_client/test` folder entirely.


### 5. Test the generated libraries are working
1. Install the generated synchronous and asynchronous libraries
    ```
    pip install ./sync_client
    pip install ./async_client
    ```
2. Run custom-written python scripts and verify they run without any exceptions
    ```
    python tests/test_sync_client.py
    python tests/test_async_client.py
    ```