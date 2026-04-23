import requests
url = "https://suyihang15.com/"
head = {"User-Agent":"Mozilla/5.0"}
res = requests.get(url,headers=head)
res.encoding = res.apparent_encoding
content = res.text
print(content)