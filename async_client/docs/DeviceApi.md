# clm10k_api_client_async.DeviceApi

All URIs are relative to *https://192.168.82.1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_datetime**](DeviceApi.md#get_datetime) | **GET** /api/datetime | Get current UTC time
[**get_device_info**](DeviceApi.md#get_device_info) | **GET** /api/device-info | Get device information


# **get_datetime**
> DateTimeResponse get_datetime()

Get current UTC time

Return the device's current UTC time.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/datetime"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.date_time_response import DateTimeResponse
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
    api_instance = clm10k_api_client_async.DeviceApi(api_client)

    try:
        # Get current UTC time
        api_response = await api_instance.get_datetime()
        print("The response of DeviceApi->get_datetime:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceApi->get_datetime: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**DateTimeResponse**](DateTimeResponse.md)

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

# **get_device_info**
> DeviceInfoResponse get_device_info()

Get device information

Return identity, hardware and firmware information for the device.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/device-info"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.device_info_response import DeviceInfoResponse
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
    api_instance = clm10k_api_client_async.DeviceApi(api_client)

    try:
        # Get device information
        api_response = await api_instance.get_device_info()
        print("The response of DeviceApi->get_device_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceApi->get_device_info: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**DeviceInfoResponse**](DeviceInfoResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success**   Device information. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

