# FirmwareUpdateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**FirmwareUpdateResponseData**](FirmwareUpdateResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.firmware_update_response import FirmwareUpdateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of FirmwareUpdateResponse from a JSON string
firmware_update_response_instance = FirmwareUpdateResponse.from_json(json)
# print the JSON string representation of the object
print(FirmwareUpdateResponse.to_json())

# convert the object into a dict
firmware_update_response_dict = firmware_update_response_instance.to_dict()
# create an instance of FirmwareUpdateResponse from a dict
firmware_update_response_from_dict = FirmwareUpdateResponse.from_dict(firmware_update_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


