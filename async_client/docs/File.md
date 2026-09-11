# File

A `File` resource represents a file downloaded onto the CANlink mobile 10000 device. It describes basic properties of the file, such as filename, size and timestamp of download. The `File` resource provides also a unique identifier in form of UUIDv5 derived from the filename. This identifier should be used in API calls that require it as the identifier for referring to a given file.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Unique identifier in UUIDv5 format. | 
**filename** | **str** | File name as received with the transfer request. | 
**timestamp** | **int** | Epoch timestamp in seconds. | 
**size** | **int** | File size in bytes. | 

## Example

```python
from clm10k_api_client_async.models.file import File

# TODO update the JSON string below
json = "{}"
# create an instance of File from a JSON string
file_instance = File.from_json(json)
# print the JSON string representation of the object
print(File.to_json())

# convert the object into a dict
file_dict = file_instance.to_dict()
# create an instance of File from a dict
file_from_dict = File.from_dict(file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


