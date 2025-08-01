import requests
import json
import os

# Define the API endpoint URL
url = "http://127.0.0.1:8000/ocr/urdu/"

# The path to the image file you want to upload
image_path = "download.png"

# Check if the image file exists
if not os.path.exists(image_path):
    print(f"Error: The file '{image_path}' does not exist.")
    exit()

print(f"Attempting to upload file '{image_path}' to '{url}'")

try:
    # Open the image file in binary read mode
    with open(image_path, "rb") as image_file:
        # Create a dictionary for the files to be sent in the POST request
        # The key 'file' must match the parameter name in your FastAPI endpoint
        files = {'file': (image_path, image_file, 'image/png')}

        # Send the POST request
        response = requests.post(url, files=files, headers={"accept": "application/json"})

    # Check for a successful response (status code 200)
    if response.status_code == 200:
        print("API call successful!")
        # Print the JSON response from the server
        print("Response from server:")
        print(json.dumps(response.json(), indent=4, ensure_ascii=False))
    else:
        print(f"API call failed with status code: {response.status_code}")
        print("Response body:")
        print(response.text)

except requests.exceptions.RequestException as e:
    print(f"An error occurred while making the request: {e}")
