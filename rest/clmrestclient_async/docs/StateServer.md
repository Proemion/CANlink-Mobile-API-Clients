# StateServer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connected** | **bool** | Whether the device currently has an active connection to the DataPlatform. | 

## Example

```python
from clm10k_api_client_async.models.state_server import StateServer

# TODO update the JSON string below
json = "{}"
# create an instance of StateServer from a JSON string
state_server_instance = StateServer.from_json(json)
# print the JSON string representation of the object
print(StateServer.to_json())

# convert the object into a dict
state_server_dict = state_server_instance.to_dict()
# create an instance of StateServer from a dict
state_server_from_dict = StateServer.from_dict(state_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


