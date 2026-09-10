# GnssResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**GnssResponseData**](GnssResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.gnss_response import GnssResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GnssResponse from a JSON string
gnss_response_instance = GnssResponse.from_json(json)
# print the JSON string representation of the object
print(GnssResponse.to_json())

# convert the object into a dict
gnss_response_dict = gnss_response_instance.to_dict()
# create an instance of GnssResponse from a dict
gnss_response_from_dict = GnssResponse.from_dict(gnss_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


