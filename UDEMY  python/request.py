import requests
r=requests.get("https://www.google.com")
r.status_code
print(r.status_code)
r.headers
print(r.headers)
print(r.headers['Date'])
print(r.text)