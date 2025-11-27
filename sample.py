print("hhhh")

import requests
response = requests.get("http://localhost:8080/open-end/get-car")
# Make the request
# response = requests.get(url)
data = response.json()

print(data)

name = " $MIRDULA&&$ "
clean_name = name.strip("$& ")
print(clean_name)  # Output: MIRDULA

str1 = "applejam"
dict1 = {}
set1 = set()
for i in str1:
    set1.add(i)

for i in set1:
    # count = str1.count(i)
    # print(i+"  count "+ str(count))
    dict1[i] = str1.count(i)
    print(i+"  count "+ str(str1.count(i)))
print(dict1.items())

class Auth:
    def __init__(self, token):
        self.token = token
        self.age = 10
    def __str__(self):
        print("Token is "+ self.token)
        return "Age is "+ str(self.age)

auth1 = Auth("abcd1234")
auth2 = Auth("xyz9876")
print(auth1)
print(auth2)
