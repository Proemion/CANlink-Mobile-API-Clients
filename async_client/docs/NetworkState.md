# NetworkState


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**NetworkType**](NetworkType.md) |  | 
**active** | **bool** |  | 
**connection** | [**NetworkConnection**](NetworkConnection.md) |  | [optional] 
**interface** | [**NetworkInterface**](NetworkInterface.md) |  | [optional] 
**wan** | **bool** | True if this interface is the device&#39;s current WAN device. | 

## Example

```python
from clm10k_api_client_async.models.network_state import NetworkState

# TODO update the JSON string below
json = "{}"
# create an instance of NetworkState from a JSON string
network_state_instance = NetworkState.from_json(json)
# print the JSON string representation of the object
print(NetworkState.to_json())

# convert the object into a dict
network_state_dict = network_state_instance.to_dict()
# create an instance of NetworkState from a dict
network_state_from_dict = NetworkState.from_dict(network_state_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


