# DeviceInfoResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**DeviceInfoResponseData**](DeviceInfoResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.device_info_response import DeviceInfoResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceInfoResponse from a JSON string
device_info_response_instance = DeviceInfoResponse.from_json(json)
# print the JSON string representation of the object
print(DeviceInfoResponse.to_json())

# convert the object into a dict
device_info_response_dict = device_info_response_instance.to_dict()
# create an instance of DeviceInfoResponse from a dict
device_info_response_from_dict = DeviceInfoResponse.from_dict(device_info_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


