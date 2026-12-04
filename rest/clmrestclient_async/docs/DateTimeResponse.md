# DateTimeResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**DateTimeResponseData**](DateTimeResponseData.md) |  | 

## Example

```python
from clm10k_api_client_async.models.date_time_response import DateTimeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DateTimeResponse from a JSON string
date_time_response_instance = DateTimeResponse.from_json(json)
# print the JSON string representation of the object
print(DateTimeResponse.to_json())

# convert the object into a dict
date_time_response_dict = date_time_response_instance.to_dict()
# create an instance of DateTimeResponse from a dict
date_time_response_from_dict = DateTimeResponse.from_dict(date_time_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


