# FirmwareUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**firmware_version_before_update** | **str** |  | 
**firmware_update_time_ms** | **int** |  | 
**target_firmware_version** | **str** | Empty string if no update was in progress. | 
**success** | **bool** |  | 

## Example

```python
from clm10k_api_client_async.models.firmware_update import FirmwareUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of FirmwareUpdate from a JSON string
firmware_update_instance = FirmwareUpdate.from_json(json)
# print the JSON string representation of the object
print(FirmwareUpdate.to_json())

# convert the object into a dict
firmware_update_dict = firmware_update_instance.to_dict()
# create an instance of FirmwareUpdate from a dict
firmware_update_from_dict = FirmwareUpdate.from_dict(firmware_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


