# StateFirmwareUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**FirmwareUpdateState**](FirmwareUpdateState.md) |  | 
**source** | [**FirmwareUpdateSource**](FirmwareUpdateSource.md) | Present only while an update is in progress (&#x60;state !&#x3D; FIRMWARE_UPDATE_STATE_NONE&#x60;). | [optional] 
**transfer_progress_percent** | **int** | Present only while an update is in progress. | [optional] 

## Example

```python
from clm10k_api_client_async.models.state_firmware_update import StateFirmwareUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of StateFirmwareUpdate from a JSON string
state_firmware_update_instance = StateFirmwareUpdate.from_json(json)
# print the JSON string representation of the object
print(StateFirmwareUpdate.to_json())

# convert the object into a dict
state_firmware_update_dict = state_firmware_update_instance.to_dict()
# create an instance of StateFirmwareUpdate from a dict
state_firmware_update_from_dict = StateFirmwareUpdate.from_dict(state_firmware_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


