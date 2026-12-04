# StateNetworkResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[NetworkState]**](NetworkState.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.state_network_response_data import StateNetworkResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of StateNetworkResponseData from a JSON string
state_network_response_data_instance = StateNetworkResponseData.from_json(json)
# print the JSON string representation of the object
print(StateNetworkResponseData.to_json())

# convert the object into a dict
state_network_response_data_dict = state_network_response_data_instance.to_dict()
# create an instance of StateNetworkResponseData from a dict
state_network_response_data_from_dict = StateNetworkResponseData.from_dict(state_network_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


