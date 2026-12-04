# FilesData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[File]**](File.md) | Collection of the transferred files | [optional] 

## Example

```python
from clm10k_api_client_async.models.files_data import FilesData

# TODO update the JSON string below
json = "{}"
# create an instance of FilesData from a JSON string
files_data_instance = FilesData.from_json(json)
# print the JSON string representation of the object
print(FilesData.to_json())

# convert the object into a dict
files_data_dict = files_data_instance.to_dict()
# create an instance of FilesData from a dict
files_data_from_dict = FilesData.from_dict(files_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


