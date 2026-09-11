# StateSystemResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[StateSystem]**](StateSystem.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.state_system_response_data import StateSystemResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of StateSystemResponseData from a JSON string
state_system_response_data_instance = StateSystemResponseData.from_json(json)
# print the JSON string representation of the object
print(StateSystemResponseData.to_json())

# convert the object into a dict
state_system_response_data_dict = state_system_response_data_instance.to_dict()
# create an instance of StateSystemResponseData from a dict
state_system_response_data_from_dict = StateSystemResponseData.from_dict(state_system_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


