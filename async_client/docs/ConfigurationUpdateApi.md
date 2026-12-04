# clm10k_api_client_async.ConfigurationUpdateApi

All URIs are relative to *https://192.168.82.1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_config**](ConfigurationUpdateApi.md#get_config) | **GET** /api/config | Read configuration options
[**upload_config**](ConfigurationUpdateApi.md#upload_config) | **POST** /config | Upload a configuration update file


# **get_config**
> ConfigResponse get_config(option=option, group_name=group_name)

Read configuration options

Lists configuration options and their current values. No sensitive information is shared. Without any query parameter, all options are returned. The `option` parameter narrows the output to a single configuration option. Some options are profile-based (`group_name`-scoped) — e.g. per-profile Ethernet, WiFi or modem settings — and require `group_name` to be supplied alongside `option`; omitting it for such an option results in a `400 Bad Request`. The `group_name` parameter on its own narrows the output to all options of a specific configuration group.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/config"
```

Filtered by option and profile:

```sh
curl -X GET \
    --insecure \
    --user "admin:yourPassword" \
    -H "Accept: application/json" \
    "https://192.168.82.1/api/config?option=CFG_OPTION_STR_IF_ETHERNET_IPV4_ADDRESS&group_name=Test%20group"
```

### Example

* Basic Authentication (basicAuth):

```python
import clm10k_api_client_async
from clm10k_api_client_async.models.config_option_name import ConfigOptionName
from clm10k_api_client_async.models.config_response import ConfigResponse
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
    api_instance = clm10k_api_client_async.ConfigurationUpdateApi(api_client)
    option = clm10k_api_client_async.ConfigOptionName() # ConfigOptionName | Filter to a single configuration option. See `ConfigOptionName` for the full list of valid values. (optional)
    group_name = 'Test group' # str | Name of a configuration profile (dynamic/group-based option group, e.g. an Ethernet, WiFi or modem connection profile). Required when `option` refers to a profile-based option; if supplied without `option`, all profile-based options for that group are returned. (optional)

    try:
        # Read configuration options
        api_response = await api_instance.get_config(option=option, group_name=group_name)
        print("The response of ConfigurationUpdateApi->get_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationUpdateApi->get_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **option** | [**ConfigOptionName**](.md)| Filter to a single configuration option. See &#x60;ConfigOptionName&#x60; for the full list of valid values. | [optional] 
 **group_name** | **str**| Name of a configuration profile (dynamic/group-based option group, e.g. an Ethernet, WiFi or modem connection profile). Required when &#x60;option&#x60; refers to a profile-based option; if supplied without &#x60;option&#x60;, all profile-based options for that group are returned. | [optional] 

### Return type

[**ConfigResponse**](ConfigResponse.md)

### Authorization

[basicAuth](../README.md#basicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | **Success**   One or more configuration options. |  -  |
**400** | **Bad Request**   A profile-based (&#x60;group_name&#x60;-scoped) &#x60;option&#x60; was requested without a &#x60;group_name&#x60;. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**404** | **Not Found**   No option matched the given filter(s) (e.g. unknown/hidden &#x60;option&#x60;, or &#x60;group_name&#x60; matches no profile). |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;GET&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device encountered an unexpected error while handling the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_config**
> upload_config(file)

Upload a configuration update file

Upload a configuration file to be applied to the device. This is a distinct, bare top-level path — **not** the same resource as `GET /api/config` (which only reads current configuration values over JSON). Uploading a file here triggers the same process as applying a configuration update through the CANlink mobile 10000's WebUI.

All examples assume HTTP Basic Authentication (`--user admin:yourPassword`) and a self-signed TLS certificate on the device, hence `--insecure`.

```sh
curl -X POST \
    --insecure \
    --user "admin:yourPassword" \
    -F "file=@./device-config.clm" \
    "https://192.168.82.1/config"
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
    api_instance = clm10k_api_client_async.ConfigurationUpdateApi(api_client)
    file = None # bytes | The file to upload, as a multipart part named exactly `file`. Any other part name is rejected with `400 Bad Request`.

    try:
        # Upload a configuration update file
        await api_instance.upload_config(file)
    except Exception as e:
        print("Exception when calling ConfigurationUpdateApi->upload_config: %s\n" % e)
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
**200** | **OK**   Configuration file received and successfully applied. Response body is always empty. |  -  |
**400** | **Bad Request**   The multipart part was not named &#x60;file&#x60;, the filename was missing/empty, or the multipart body was otherwise malformed. |  -  |
**401** | **Unauthorized**   Missing or invalid HTTP Basic Authentication credentials. |  -  |
**405** | **Method Not Allowed**   Any HTTP method other than &#x60;POST&#x60; is rejected unconditionally for this resource. |  -  |
**500** | **Internal Server Error**   The device failed to save the uploaded file, failed to parse/wrap it as a configuration update, or failed to apply it. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

