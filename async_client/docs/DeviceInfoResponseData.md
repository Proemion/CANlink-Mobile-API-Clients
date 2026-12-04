# DeviceInfoResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[DeviceInfo]**](DeviceInfo.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.device_info_response_data import DeviceInfoResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceInfoResponseData from a JSON string
device_info_response_data_instance = DeviceInfoResponseData.from_json(json)
# print the JSON string representation of the object
print(DeviceInfoResponseData.to_json())

# convert the object into a dict
device_info_response_data_dict = device_info_response_data_instance.to_dict()
# create an instance of DeviceInfoResponseData from a dict
device_info_response_data_from_dict = DeviceInfoResponseData.from_dict(device_info_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


