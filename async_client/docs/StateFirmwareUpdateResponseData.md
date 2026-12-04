# StateFirmwareUpdateResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[StateFirmwareUpdate]**](StateFirmwareUpdate.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.state_firmware_update_response_data import StateFirmwareUpdateResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of StateFirmwareUpdateResponseData from a JSON string
state_firmware_update_response_data_instance = StateFirmwareUpdateResponseData.from_json(json)
# print the JSON string representation of the object
print(StateFirmwareUpdateResponseData.to_json())

# convert the object into a dict
state_firmware_update_response_data_dict = state_firmware_update_response_data_instance.to_dict()
# create an instance of StateFirmwareUpdateResponseData from a dict
state_firmware_update_response_data_from_dict = StateFirmwareUpdateResponseData.from_dict(state_firmware_update_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


