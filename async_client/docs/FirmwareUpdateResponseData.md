# FirmwareUpdateResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[FirmwareUpdate]**](FirmwareUpdate.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.firmware_update_response_data import FirmwareUpdateResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of FirmwareUpdateResponseData from a JSON string
firmware_update_response_data_instance = FirmwareUpdateResponseData.from_json(json)
# print the JSON string representation of the object
print(FirmwareUpdateResponseData.to_json())

# convert the object into a dict
firmware_update_response_data_dict = firmware_update_response_data_instance.to_dict()
# create an instance of FirmwareUpdateResponseData from a dict
firmware_update_response_data_from_dict = FirmwareUpdateResponseData.from_dict(firmware_update_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


