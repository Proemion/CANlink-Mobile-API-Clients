import clm10k_api_client_async
from clm10k_api_client_async.rest import ApiException
from pprint import pprint
import getpass
import asyncio

async def main():
    username = input("Enter CLM10k username: ")
    password = getpass.getpass("Enter CLM10k password: ")

    # Defining the host is optional and defaults to https://192.168.82.1
    configuration = clm10k_api_client_async.Configuration(
        host = "https://localhost:8080",
        username = username,
        password = password
    )
    configuration.verify_ssl = False

    # Enter a context with an instance of the API client
    api_client = clm10k_api_client_async.ApiClient(configuration)
    # Create an instance of the API class
    api_instance = clm10k_api_client_async.StateApi(api_client)

    try:
        # Get system uptime.
        api_response = await api_instance.get_state_system_with_http_info()
        print("The response of StateApi->get_state_system:\n")
        pprint(api_response.data.to_json())
    except ApiException as e:
        print("Exception when calling StateApi->get_state_system: %s\n" % e)


if __name__ == "__main__":
    asyncio.run(main())