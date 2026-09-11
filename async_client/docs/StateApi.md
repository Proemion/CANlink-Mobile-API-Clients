# clm10k_api_client_async.StateApi

All URIs are relative to *https://192.168.82.1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_state_network**](StateApi.md#get_state_network) | **GET** /api/state-network | Get network interface state
[**get_state_server**](StateApi.md#get_state_server) | **GET** /api/state-server | Get DataPlatform connection state
[**get_state_system**](StateApi.md#get_state_system) | **GET** /api/state-system | Get system uptime


# **get_state_network**
> StateNetworkResponse get_state_network(type=type)

Get network interface state

Return connection/interface state for one or all network interfaces.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/state-network?type=NETWORK_TYPE_MODEM"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.network_type import NetworkType
from clm10k_api_client_async.models.state_network_response import StateNetworkResponse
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
    api_instance = clm10k_api_client_async.StateApi(api_client)
    type = clm10k_api_client_async.NetworkType() # NetworkType | Restrict the result to a single interface type. If omitted, all four interface types are returned (any type unsupported by the current hardware variant is silently skipped). If given explicitly and unsupported by the hardware, the request fails with `400`. (optional)

    try:
        # Get network interface state
        api_response = await api_instance.get_state_network(type=type)
        print("The response of StateApi->get_state_network:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StateApi->get_state_network: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **type** | [**NetworkType**](.md)| Restrict the result to a single interface type. If omitted, all four interface types are returned (any type unsupported by the current hardware variant is silently skipped). If given explicitly and unsupported by the hardware, the request fails with &#x60;400&#x60;. | [optional] 

### Return type

[**StateNetworkResponse**](StateNetworkResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success** |  -  |
**400** | **Bad Request**   &#x60;type&#x60; is not a recognized network type, or explicitly requests a type unsupported by this hardware variant. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_state_server**
> StateServerResponse get_state_server()

Get DataPlatform connection state

Return whether the device is currently connected to the DataPlatform.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/state-server"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.state_server_response import StateServerResponse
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
    api_instance = clm10k_api_client_async.StateApi(api_client)

    try:
        # Get DataPlatform connection state
        api_response = await api_instance.get_state_server()
        print("The response of StateApi->get_state_server:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StateApi->get_state_server: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**StateServerResponse**](StateServerResponse.md)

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

# **get_state_system**
> StateSystemResponse get_state_system()

Get system uptime

Return the device's system uptime.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/state-system"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.state_system_response import StateSystemResponse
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
    api_instance = clm10k_api_client_async.StateApi(api_client)

    try:
        # Get system uptime
        api_response = await api_instance.get_state_system()
        print("The response of StateApi->get_state_system:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StateApi->get_state_system: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**StateSystemResponse**](StateSystemResponse.md)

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

