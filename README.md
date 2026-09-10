# Overview
The repo hosts asynchronous (using httpx) and synchronous python clients (using urllib3) for [CLM10k API](https://docs.proemion.com/canlink-mobile-10000-api/). Both these clients are generated using [OpenApi Generator](https://openapi-generator.tech/).


# GENERATE
## Steps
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
> ## ℹ️ Info
> You can create a ssh tunnel to access CLM10k API at localhost:8080 with this command
> ```
>  ssh -L 8080:192.168.82.1:443 pi@x.x.x.x
> ```

> ## ℹ️ Info
> Ensure you are inside a fresh python virtual env first.
> 
1. Install the generated synchronous and asynchronous libraries
    ```
    pip install ./sync_client
    pip install ./async_client
    ```
2. Run custom-written python scripts and verify they run without any exceptions.
    ```
    python tests/test_sync_client.py
    python tests/test_async_client.py
    ```

# INSTALL
## 1. Install with pip over `http`
Replace the `<release_version>` according to your version requirements in the following 2 commands.

#### Install syncrhonous client
   ```
   pip install git+https://github.com/Proemion/clm10k_api.git@<release_version>#subdirectory=sync_client
   ```

#### Install asynchronous client
   ```
   pip install git+https://github.com/Proemion/clm10k_api.git@<release_version>#subdirectory=async_client
   ```

## 2. Install with pip over `ssh`
Replace the `<release_version>` according to your version requirements in the following 2 commands.

#### Install syncrhonous client
   ```
   pip install git+ssh://git@github.com/Proemion/clm10k_api.git@<release_version>#subdirectory=sync_client
   ```

#### Install asynchronous client
   ```
   pip install git+ssh://git@github.com/Proemion/clm10k_api.git@<release_version>#subdirectory=async_client
   ```


# USAGE 
> ## ℹ️ Info
> You can create a ssh tunnel to access CLM10k API at localhost:8080 with this command
> ```
>  ssh -L 8080:192.168.82.1:443 pi@x.x.x.x
> ```

## Synchronous client
```py
import clm10k_api_client
from clm10k_api_client.rest import ApiException
from pprint import pprint
import os
import getpass

def main():
    username = input("Enter CLM10k username: ")
    password = getpass.getpass("Enter CLM10k password: ")

    # Defining the host is optional and defaults to https://192.168.82.1/api
    configuration = clm10k_api_client.Configuration(
        host = "https://localhost:8080/api",
        username = username,
        password = password,
    )
    configuration.verify_ssl = False

    api_client = clm10k_api_client.ApiClient(configuration)
    # Create an instance of the API class
    api_instance = clm10k_api_client.api.downloads_api.DownloadsApi(api_client)

    try:
        # List all files available in the downloads directory.
        api_response = api_instance.get_all_files_info()
        print("The response of DownloadsApi->get_all_files_info:\n")
        pprint(api_response.data)
    except Exception as e:
        print("Exception when calling DownloadsApi->get_all_files_info: %s\n" % e)

if __name__ == "__main__":
    main()
```

## Asynchronous Client
```py
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint
import getpass
import asyncio

async def main():
    username = input("Enter CLM10k username: ")
    password = getpass.getpass("Enter CLM10k password: ")

    # Defining the host is optional and defaults to https://192.168.82.1/api
    configuration = clm10k_api_client_async.Configuration(
        host = "https://localhost:8080/api",
        username = username,
        password = password
    )
    configuration.verify_ssl = False

    # Enter a context with an instance of the API client
    api_client = clm10k_api_client_async.ApiClient(configuration)
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)

    try:
        # List all files from downloads directory.
        api_response = await api_instance.get_all_files_info()
        print("The response of DownloadsApi->get_all_files_info:\n")
        pprint(api_response.data)
    except ApiException as e:
        print("Exception when calling DownloadsApi->get_all_files_info: %s\n" % e)


if __name__ == "__main__":
    asyncio.run(main())
```