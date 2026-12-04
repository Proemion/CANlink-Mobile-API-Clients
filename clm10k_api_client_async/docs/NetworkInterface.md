# NetworkInterface

Present only when the interface has details to report.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**modem_signal_quality** | **int** | Only present for the modem interface. | [optional] 
**ethernet_carrier** | **bool** | Only present for the Ethernet interface. | [optional] 
**current_state** | [**NetworkStateDetail**](NetworkStateDetail.md) |  | [optional] 
**last_error_state** | [**NetworkStateDetail**](NetworkStateDetail.md) |  | [optional] 

## Example

```python
from clm10k_api_client_async.models.network_interface import NetworkInterface

# TODO update the JSON string below
json = "{}"
# create an instance of NetworkInterface from a JSON string
network_interface_instance = NetworkInterface.from_json(json)
# print the JSON string representation of the object
print(NetworkInterface.to_json())

# convert the object into a dict
network_interface_dict = network_interface_instance.to_dict()
# create an instance of NetworkInterface from a dict
network_interface_from_dict = NetworkInterface.from_dict(network_interface_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


