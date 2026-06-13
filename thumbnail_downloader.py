import requests

url = input("Enter YouTube thumbnail URL: ")

response = requests.get(url)

with open("thumbnail.jpg", "wb") as file:
    file.write(response.content)

print("Thumbnail downloaded successfully!")
