# StateServerResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[StateServer]**](StateServer.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.state_server_response_data import StateServerResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of StateServerResponseData from a JSON string
state_server_response_data_instance = StateServerResponseData.from_json(json)
# print the JSON string representation of the object
print(StateServerResponseData.to_json())

# convert the object into a dict
state_server_response_data_dict = state_server_response_data_instance.to_dict()
# create an instance of StateServerResponseData from a dict
state_server_response_data_from_dict = StateServerResponseData.from_dict(state_server_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


