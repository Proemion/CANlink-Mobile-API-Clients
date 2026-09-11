# Gnss


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | If false, no other field is present. | 
**fix** | [**GnssFix**](GnssFix.md) |  | [optional] 
**fix_mode** | [**GnssFixMode**](GnssFixMode.md) |  | [optional] 
**timestamp** | **int** | Epoch timestamp in seconds. | [optional] 
**num_satellites** | **int** |  | [optional] 
**longitude** | **float** |  | [optional] 
**latitude** | **float** |  | [optional] 
**altitude** | **float** |  | [optional] 
**speed** | **float** |  | [optional] 
**track** | **float** |  | [optional] 

## Example

```python
from clm10k_api_client_async.models.gnss import Gnss

# TODO update the JSON string below
json = "{}"
# create an instance of Gnss from a JSON string
gnss_instance = Gnss.from_json(json)
# print the JSON string representation of the object
print(Gnss.to_json())

# convert the object into a dict
gnss_dict = gnss_instance.to_dict()
# create an instance of Gnss from a dict
gnss_from_dict = Gnss.from_dict(gnss_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


