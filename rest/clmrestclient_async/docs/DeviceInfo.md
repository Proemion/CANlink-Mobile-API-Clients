# DeviceInfo

Identity and hardware/firmware information for this device.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**oem_variant** | **str** |  | 
**api_compatibility** | **int** |  | 
**hardware_version** | **str** | Hardware version and product code, space separated. | 
**wake_up_reason** | [**WakeUpReason**](WakeUpReason.md) |  | 
**firmware_version** | **str** |  | 
**firmware_update_time_ms** | **int** | Epoch timestamp in milliseconds of the last firmware update. | 
**serial_number** | **str** |  | 

## Example

```python
from clm10k_api_client_async.models.device_info import DeviceInfo

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceInfo from a JSON string
device_info_instance = DeviceInfo.from_json(json)
# print the JSON string representation of the object
print(DeviceInfo.to_json())

# convert the object into a dict
device_info_dict = device_info_instance.to_dict()
# create an instance of DeviceInfo from a dict
device_info_from_dict = DeviceInfo.from_dict(device_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


