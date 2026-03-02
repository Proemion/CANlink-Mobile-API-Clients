# clm10k_api_client_async.DownloadsApi

All URIs are relative to *https://192.168.82.1/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_all_files**](DownloadsApi.md#delete_all_files) | **DELETE** /downloads | Remove all files from downloads directory.
[**delete_file**](DownloadsApi.md#delete_file) | **DELETE** /downloads/{fileId} | Remove a file from downloads directory.
[**get_all_files_info**](DownloadsApi.md#get_all_files_info) | **GET** /downloads | List all files available in the downloads directory.
[**get_file_content**](DownloadsApi.md#get_file_content) | **GET** /downloads/{fileId}/content | 
[**get_file_info**](DownloadsApi.md#get_file_info) | **GET** /downloads/{fileId} | Get info of a specific file in the downloads directory.


# **delete_all_files**
> delete_all_files()

Remove all files from downloads directory.

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1/api
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1/api"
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
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)

    try:
        # Remove all files from downloads directory.
        await api_instance.delete_all_files()
    except Exception as e:
        print("Exception when calling DownloadsApi->delete_all_files: %s\n" % e)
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
**204** | No Content: Files deleted successfully |  -  |
**401** | Unauthorized |  -  |
**500** | Internal Server Error: Server encountered an unexpected error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_file**
> delete_file(file_id)

Remove a file from downloads directory.

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1/api
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1/api"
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
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)
    file_id = UUID('a0405144-36f8-4cf3-b9ed-f12f8face74f') # UUID | ID of file that needs to be deleted

    try:
        # Remove a file from downloads directory.
        await api_instance.delete_file(file_id)
    except Exception as e:
        print("Exception when calling DownloadsApi->delete_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| ID of file that needs to be deleted | 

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
**204** | No Content: File deleted successfully |  -  |
**400** | Bad Request: &#x60;fileId&#x60; has invalid UUID format |  -  |
**401** | Unauthorized |  -  |
**404** | Not Found: File with the given &#x60;fileId&#x60; does not exist |  -  |
**500** | Internal Server Error: Server encountered an unexpected error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_files_info**
> Files get_all_files_info()

List all files available in the downloads directory.

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.files import Files
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1/api
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1/api"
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
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)

    try:
        # List all files available in the downloads directory.
        api_response = await api_instance.get_all_files_info()
        print("The response of DownloadsApi->get_all_files_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadsApi->get_all_files_info: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**Files**](Files.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**500** | Internal Server Error: Server encountered an unexpected error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_file_content**
> bytearray get_file_content(file_id)

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1/api
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1/api"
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
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)
    file_id = UUID('a0405144-36f8-4cf3-b9ed-f12f8face74f') # UUID | ID of the file

    try:
        api_response = await api_instance.get_file_content(file_id)
        print("The response of DownloadsApi->get_file_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadsApi->get_file_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| ID of the file | 

### Return type

**bytearray**

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | success |  -  |
**400** | Bad Request: &#x60;fileId&#x60; has invalid UUID format |  -  |
**401** | Unauthorized |  -  |
**404** | Not Found: File with the given &#x60;fileId&#x60; does not exist |  -  |
**500** | Internal Server Error: Server encountered an unexpected error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_file_info**
> Files get_file_info(file_id)

Get info of a specific file in the downloads directory.

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.files import Files
from clm10k_api_client_async.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://192.168.82.1/api
# See configuration.py for a list of all supported configuration parameters.
configuration = clm10k_api_client_async.Configuration(
    host = "https://192.168.82.1/api"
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
    api_instance = clm10k_api_client_async.DownloadsApi(api_client)
    file_id = UUID('a0405144-36f8-4cf3-b9ed-f12f8face74f') # UUID | ID of the file

    try:
        # Get info of a specific file in the downloads directory.
        api_response = await api_instance.get_file_info(file_id)
        print("The response of DownloadsApi->get_file_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadsApi->get_file_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**| ID of the file | 

### Return type

[**Files**](Files.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad Request: &#x60;fileId&#x60; has invalid UUID format |  -  |
**401** | Unauthorized |  -  |
**404** | Not Found: File with the given &#x60;fileId&#x60; does not exist |  -  |
**500** | Internal Server Error: Server encountered an unexpected error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

