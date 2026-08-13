import requests

url = "http://127.0.0.1:5000/predict"

with open("digit.png", "rb") as image:
    files = {
        "image": image
    }

    response = requests.post(
        url,
        files=files
    )

print("Status Code:", response.status_code)
print("API Response:")
print(response.json())