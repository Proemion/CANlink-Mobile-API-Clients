# GnssResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[Gnss]**](Gnss.md) | Response items. | 

## Example

```python
from clm10k_api_client_async.models.gnss_response_data import GnssResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of GnssResponseData from a JSON string
gnss_response_data_instance = GnssResponseData.from_json(json)
# print the JSON string representation of the object
print(GnssResponseData.to_json())

# convert the object into a dict
gnss_response_data_dict = gnss_response_data_instance.to_dict()
# create an instance of GnssResponseData from a dict
gnss_response_data_from_dict = GnssResponseData.from_dict(gnss_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


