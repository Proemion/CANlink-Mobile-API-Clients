# DateTimeResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[datetime]** | Response items. | 

## Example

```python
from clm10k_api_client_async.models.date_time_response_data import DateTimeResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of DateTimeResponseData from a JSON string
date_time_response_data_instance = DateTimeResponseData.from_json(json)
# print the JSON string representation of the object
print(DateTimeResponseData.to_json())

# convert the object into a dict
date_time_response_data_dict = date_time_response_data_instance.to_dict()
# create an instance of DateTimeResponseData from a dict
date_time_response_data_from_dict = DateTimeResponseData.from_dict(date_time_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


