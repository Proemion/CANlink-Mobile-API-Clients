import clm10k_api_client
from clm10k_api_client.rest import ApiException
from pprint import pprint
import os
import getpass

def main():
    username = input("Enter CLM10k username: ")
    password = getpass.getpass("Enter CLM10k password: ")

    # Defining the host is optional and defaults to https://192.168.82.1/api
    configuration = clm10k_api_client.Configuration(
        host = "https://localhost:8080/api",
        username = username,
        password = password,
    )
    configuration.verify_ssl = False

    api_client = clm10k_api_client.ApiClient(configuration)
    # Create an instance of the API class
    api_instance = clm10k_api_client.api.downloads_api.DownloadsApi(api_client)

    try:
        # List all files available in the downloads directory.
        api_response = api_instance.get_all_files_info()
        print("The response of DownloadsApi->get_all_files_info:\n")
        pprint(api_response.data)
    except Exception as e:
        print("Exception when calling DownloadsApi->get_all_files_info: %s\n" % e)

if __name__ == "__main__":
    main()