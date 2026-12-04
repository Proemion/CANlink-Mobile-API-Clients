# StateFirmwareUpdateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**StateFirmwareUpdateResponseData**](StateFirmwareUpdateResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.state_firmware_update_response import StateFirmwareUpdateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StateFirmwareUpdateResponse from a JSON string
state_firmware_update_response_instance = StateFirmwareUpdateResponse.from_json(json)
# print the JSON string representation of the object
print(StateFirmwareUpdateResponse.to_json())

# convert the object into a dict
state_firmware_update_response_dict = state_firmware_update_response_instance.to_dict()
# create an instance of StateFirmwareUpdateResponse from a dict
state_firmware_update_response_from_dict = StateFirmwareUpdateResponse.from_dict(state_firmware_update_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


