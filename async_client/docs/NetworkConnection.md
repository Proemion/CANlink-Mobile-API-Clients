# NetworkConnection

Present only when the interface has connection details to report.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_profile** | **str** |  | [optional] 
**ip** | **List[str]** | CIDR-notation IPv4 addresses. Omitted if empty. | [optional] 
**gateway** | **str** | Gateway address, CIDR-suffixed if a prefix is known. Omitted if empty. | [optional] 
**dhcp_first_addr** | **str** | Omitted if empty. | [optional] 
**dhcp_last_addr** | **str** | Omitted if empty. | [optional] 
**dns** | **List[str]** | Omitted if empty. | [optional] 

## Example

```python
from clm10k_api_client_async.models.network_connection import NetworkConnection

# TODO update the JSON string below
json = "{}"
# create an instance of NetworkConnection from a JSON string
network_connection_instance = NetworkConnection.from_json(json)
# print the JSON string representation of the object
print(NetworkConnection.to_json())

# convert the object into a dict
network_connection_dict = network_connection_instance.to_dict()
# create an instance of NetworkConnection from a dict
network_connection_from_dict = NetworkConnection.from_dict(network_connection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


