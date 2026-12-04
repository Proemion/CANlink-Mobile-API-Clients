# NetworkStateDetail

Omitted entirely when there is no state to report.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**NetworkIfState**](NetworkIfState.md) |  | [optional] 
**description** | **str** |  | [optional] 
**timestamp_ms** | **int** | Epoch timestamp in milliseconds. Only present when non-zero. | [optional] 

## Example

```python
from clm10k_api_client_async.models.network_state_detail import NetworkStateDetail

# TODO update the JSON string below
json = "{}"
# create an instance of NetworkStateDetail from a JSON string
network_state_detail_instance = NetworkStateDetail.from_json(json)
# print the JSON string representation of the object
print(NetworkStateDetail.to_json())

# convert the object into a dict
network_state_detail_dict = network_state_detail_instance.to_dict()
# create an instance of NetworkStateDetail from a dict
network_state_detail_from_dict = NetworkStateDetail.from_dict(network_state_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


