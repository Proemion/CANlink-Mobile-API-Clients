# ConfigItemValue

The option's value. Type depends on the option: `boolean`, `string`, `integer`, `number`, or a base64-encoded string for byte-array options (`CFG_OPTION_BYTES_*`, e.g. WiFi SSID/BSSID).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from clm10k_api_client_async.models.config_item_value import ConfigItemValue

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigItemValue from a JSON string
config_item_value_instance = ConfigItemValue.from_json(json)
# print the JSON string representation of the object
print(ConfigItemValue.to_json())

# convert the object into a dict
config_item_value_dict = config_item_value_instance.to_dict()
# create an instance of ConfigItemValue from a dict
config_item_value_from_dict = ConfigItemValue.from_dict(config_item_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


