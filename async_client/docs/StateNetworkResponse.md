# StateNetworkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**StateNetworkResponseData**](StateNetworkResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.state_network_response import StateNetworkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StateNetworkResponse from a JSON string
state_network_response_instance = StateNetworkResponse.from_json(json)
# print the JSON string representation of the object
print(StateNetworkResponse.to_json())

# convert the object into a dict
state_network_response_dict = state_network_response_instance.to_dict()
# create an instance of StateNetworkResponse from a dict
state_network_response_from_dict = StateNetworkResponse.from_dict(state_network_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


