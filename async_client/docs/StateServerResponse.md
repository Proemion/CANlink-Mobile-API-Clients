# StateServerResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**StateServerResponseData**](StateServerResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.state_server_response import StateServerResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StateServerResponse from a JSON string
state_server_response_instance = StateServerResponse.from_json(json)
# print the JSON string representation of the object
print(StateServerResponse.to_json())

# convert the object into a dict
state_server_response_dict = state_server_response_instance.to_dict()
# create an instance of StateServerResponse from a dict
state_server_response_from_dict = StateServerResponse.from_dict(state_server_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


