# ConfigResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[ConfigItem]**](ConfigItem.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.config_response_data import ConfigResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResponseData from a JSON string
config_response_data_instance = ConfigResponseData.from_json(json)
# print the JSON string representation of the object
print(ConfigResponseData.to_json())

# convert the object into a dict
config_response_data_dict = config_response_data_instance.to_dict()
# create an instance of ConfigResponseData from a dict
config_response_data_from_dict = ConfigResponseData.from_dict(config_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


