# FilesResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[File]**](File.md) | Collection of files in the downloads location. | 

## Example

```python
from clm10k_api_client_async.models.files_response_data import FilesResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of FilesResponseData from a JSON string
files_response_data_instance = FilesResponseData.from_json(json)
# print the JSON string representation of the object
print(FilesResponseData.to_json())

# convert the object into a dict
files_response_data_dict = files_response_data_instance.to_dict()
# create an instance of FilesResponseData from a dict
files_response_data_from_dict = FilesResponseData.from_dict(files_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


