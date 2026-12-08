import requests

r=requests.get('https://github.com/SnehaNair3',auth=('user','pass'))

print(r.status_code)
print(r.headers['content-type'])
print(r.encoding)
print(r.text)
print(r.json)

# Requests allow you to send HTTP/1.1 requests extremely easy.
# There's no need to manually add query strings to your URLs, or to form-encode your POST data. 
