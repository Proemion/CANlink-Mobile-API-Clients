# clm10k_api_client_async.FileTransferApi

All URIs are relative to *https://192.168.82.1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_all_downloads**](FileTransferApi.md#delete_all_downloads) | **DELETE** /api/downloads | Remove all files from downloads directory
[**delete_download**](FileTransferApi.md#delete_download) | **DELETE** /api/downloads/{fileId} | Remove a file from downloads directory
[**get_download**](FileTransferApi.md#get_download) | **GET** /api/downloads/{fileId} | Get info of a specific file in the downloads directory
[**get_download_content**](FileTransferApi.md#get_download_content) | **GET** /api/downloads/{fileId}/content | Download file content
[**list_downloads**](FileTransferApi.md#list_downloads) | **GET** /api/downloads | List all files available in the downloads directory
[**upload_file**](FileTransferApi.md#upload_file) | **POST** /upload | Queue a file for upload to the DataPlatform


# **delete_all_downloads**
> delete_all_downloads()

Remove all files from downloads directory

Remove all files from the downloads directory.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X DELETE \
    --insecure \
    --user "admin:yourPassword" \
    "https://192.168.82.1/api/downloads"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)

    try:
        # Remove all files from downloads directory
        await api_instance.delete_all_downloads()
    except Exception as e:
        print("Exception when calling FileTransferApi->delete_all_downloads: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | **No Content**   Request completed successfully; there is no response body. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; or &#x60;DELETE&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_download**
> delete_download(file_id)

Remove a file from downloads directory

Remove a file from the downloads directory.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X DELETE \
    --insecure \
    --user "admin:yourPassword" \
    "https://192.168.82.1/api/downloads/8c9890dd-2da4-54e1-886f-7a031884a5fa"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)
    file_id = UUID('8c9890dd-2da4-54e1-886f-7a031884a5fa') # UUID | UUIDv5 of the file.

    try:
        # Remove a file from downloads directory
        await api_instance.delete_download(file_id)
    except Exception as e:
        print("Exception when calling FileTransferApi->delete_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| UUIDv5 of the file. | 

### Return type

void (empty response body)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | **No Content**   Request completed successfully; there is no response body. |  -  |
**400** | **Bad Request**   &#x60;fileId&#x60; has invalid UUID format. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**404** | **Not Found**   File with the given &#x60;fileId&#x60; does not exist. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; or &#x60;DELETE&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_download**
> FilesResponse get_download(file_id)

Get info of a specific file in the downloads directory

Get info of a specific file in the downloads directory.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/downloads/8c9890dd-2da4-54e1-886f-7a031884a5fa"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.files_response import FilesResponse
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)
    file_id = UUID('8c9890dd-2da4-54e1-886f-7a031884a5fa') # UUID | UUIDv5 of the file.

    try:
        # Get info of a specific file in the downloads directory
        api_response = await api_instance.get_download(file_id)
        print("The response of FileTransferApi->get_download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FileTransferApi->get_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| UUIDv5 of the file. | 

### Return type

[**FilesResponse**](FilesResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success**   Collection with a single file. |  -  |
**400** | **Bad Request**   &#x60;fileId&#x60; has invalid UUID format. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**404** | **Not Found**   File with the given &#x60;fileId&#x60; does not exist. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; or &#x60;DELETE&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_download_content**
> bytes get_download_content(file_id)

Download file content

Download the raw contents of a given file.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/octet-stream" \
    "https://192.168.82.1/api/downloads/8c9890dd-2da4-54e1-886f-7a031884a5fa/content"
```

This example prints file contents to the console output. If the received data has a binary form, curl will raise a warning and ask to save contents into a file.

Save file contents in `/tmp/update-file.bin`:

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/octet-stream" \
    "https://192.168.82.1/api/downloads/8c9890dd-2da4-54e1-886f-7a031884a5fa/content" --output "/tmp/update-file.bin"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)
    file_id = UUID('8c9890dd-2da4-54e1-886f-7a031884a5fa') # UUID | UUIDv5 of the file.

    try:
        # Download file content
        api_response = await api_instance.get_download_content(file_id)
        print("The response of FileTransferApi->get_download_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FileTransferApi->get_download_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| UUIDv5 of the file. | 

### Return type

**bytes**

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success**   File contents. |  * Content-Disposition - &#x60;attachment;filename&#x3D;\&quot;&lt;original filename&gt;\&quot;&#x60; <br>  |
**400** | **Bad Request**   &#x60;fileId&#x60; has invalid UUID format. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**404** | **Not Found**   File with the given &#x60;fileId&#x60; does not exist. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_downloads**
> FilesResponse list_downloads()

List all files available in the downloads directory

The CANlink mobile 10000 device is capable of receiving files from the DataPlatform. The user can upload any file to the DataPlatform which will push it to the CANlink mobile 10000, thus making it available on the CANlink mobile 10000 local network. A common use case is to upload update and configuration files for ECUs connected to the CANlink mobile 10000 network.

Files uploaded to the DataPlatform are then transferred to the CANlink mobile 10000 which will hold them in the `downloads` location. Note that due to the implementation of the file transfer process, files that are still incomplete because they are still being transferred will be named `part.{random}`. Files that match this pattern should be ignored because they have still not been fully transferred to the CANlink mobile 10000.

List all files available in the downloads directory.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/downloads"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.files_response import FilesResponse
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)

    try:
        # List all files available in the downloads directory
        api_response = await api_instance.list_downloads()
        print("The response of FileTransferApi->list_downloads:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FileTransferApi->list_downloads: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**FilesResponse**](FilesResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success**   Collection of files. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; or &#x60;DELETE&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_file**
> upload_file(file)

Queue a file for upload to the DataPlatform

Submit a file to the device to be queued for transfer to the DataPlatform. The uploaded filename is sanitized, and the file is then stored persistently on the device until it has been successfully transferred to the DataPlatform (this response only confirms the file was received and queued — it does not confirm the DataPlatform transfer itself). If the upload is repeatedly interrupted or currently not possible, the device keeps retrying to send queued files to the DataPlatform (subject to the `CFG_OPTION_BOOL_DP_AUTO_UPLOAD_ENABLED` configuration option being enabled). There is no application-level file size limit; practical limits are disk space and connection timeout.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X POST \
    --insecure \
    --user "admin:yourPassword" \
    -F "file=@./update-file.bin" \
    "https://192.168.82.1/upload"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: basicAuth
configuration = clm10k_api_client_async.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
async with clm10k_api_client_async.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.FileTransferApi(api_client)
    file = None # bytes | The file to upload, as a multipart part named exactly `file`. Any other part name is rejected with `400 Bad Request`.

    try:
        # Queue a file for upload to the DataPlatform
        await api_instance.upload_file(file)
    except Exception as e:
        print("Exception when calling FileTransferApi->upload_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **bytes**| The file to upload, as a multipart part named exactly &#x60;file&#x60;. Any other part name is rejected with &#x60;400 Bad Request&#x60;. | 

### Return type

void (empty response body)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **OK**   File received, sanitized and stored. Response body is always empty. |  -  |
**400** | **Bad Request**   The multipart part was not named &#x60;file&#x60;, the filename was missing/empty, or the multipart body was otherwise malformed. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;POST&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   Out of memory, or the device failed to create/write the file on disk or move it into the monitored upload location. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

