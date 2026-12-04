# clm10k_api_client_async.FirmwareUpdateApi

All URIs are relative to *https://192.168.82.1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_firmware_update**](FirmwareUpdateApi.md#get_firmware_update) | **GET** /api/firmware-update | Get last firmware update result
[**get_state_firmware_update**](FirmwareUpdateApi.md#get_state_firmware_update) | **GET** /api/state-firmware-update | Get state of firmware update progress
[**upload_firmware**](FirmwareUpdateApi.md#upload_firmware) | **POST** /firmware | Push a firmware update image


# **get_firmware_update**
> FirmwareUpdateResponse get_firmware_update()

Get last firmware update result

Return information about the most recent firmware update attempt.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/firmware-update"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.firmware_update_response import FirmwareUpdateResponse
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
    api_instance = clm10k_api_client_async.FirmwareUpdateApi(api_client)

    try:
        # Get last firmware update result
        api_response = await api_instance.get_firmware_update()
        print("The response of FirmwareUpdateApi->get_firmware_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FirmwareUpdateApi->get_firmware_update: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**FirmwareUpdateResponse**](FirmwareUpdateResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success** |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_state_firmware_update**
> StateFirmwareUpdateResponse get_state_firmware_update()

Get state of firmware update progress

Return the current in-progress firmware update state, if any.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/state-firmware-update"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.state_firmware_update_response import StateFirmwareUpdateResponse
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
    api_instance = clm10k_api_client_async.FirmwareUpdateApi(api_client)

    try:
        # Get state of firmware update progress
        api_response = await api_instance.get_state_firmware_update()
        print("The response of FirmwareUpdateApi->get_state_firmware_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FirmwareUpdateApi->get_state_firmware_update: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**StateFirmwareUpdateResponse**](StateFirmwareUpdateResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success** |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_firmware**
> upload_firmware(file)

Push a firmware update image

Upload a `.swu` firmware image to flash onto the CANlink mobile 10000. **A `200` response only confirms the image was fully transferred to the device — it does not confirm that flashing itself succeeded.** Track the actual firmware update progress via `GET /api/state-firmware-update`; on success, the device reboots into the new firmware. If a firmware update is already in progress, the request is rejected immediately. There is no application-level file size limit; the `Content-Length` header is used only to compute a progress percentage, not to reject oversized bodies.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X POST \
    --insecure \
    --user "admin:yourPassword" \
    -F "file=@./firmware-image.swu" \
    "https://192.168.82.1/firmware"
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
    api_instance = clm10k_api_client_async.FirmwareUpdateApi(api_client)
    file = None # bytes | The file to upload, as a multipart part named exactly `file`. Any other part name is rejected with `400 Bad Request`.

    try:
        # Push a firmware update image
        await api_instance.upload_firmware(file)
    except Exception as e:
        print("Exception when calling FirmwareUpdateApi->upload_firmware: %s\n" % e)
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
**200** | **OK**   Firmware image fully received and accepted for flashing. Response body is always empty; track the actual flashing result via &#x60;GET /api/state-firmware-update&#x60;. |  -  |
**400** | **Bad Request**   The multipart part was not named &#x60;file&#x60;, or the multipart body was otherwise malformed. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;POST&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   A firmware update was already in progress, the device could not allocate resources for the transfer, writing the received image to disk failed, or the device could not enter the flashing stage after the image was fully received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

