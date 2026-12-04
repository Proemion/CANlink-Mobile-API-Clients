# StateSystemResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**StateSystemResponseData**](StateSystemResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.state_system_response import StateSystemResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StateSystemResponse from a JSON string
state_system_response_instance = StateSystemResponse.from_json(json)
# print the JSON string representation of the object
print(StateSystemResponse.to_json())

# convert the object into a dict
state_system_response_dict = state_system_response_instance.to_dict()
# create an instance of StateSystemResponse from a dict
state_system_response_from_dict = StateSystemResponse.from_dict(state_system_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


