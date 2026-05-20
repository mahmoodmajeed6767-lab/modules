def greetig(name):
    print("hello"+name)
student = {
    "name":"ali",
    "age":"12"
}
import datetime
current_date = datetime.datetime.now()
date = datetime.datetime(2026,1,1)
print(current_date.strftime("%")) 
# print(current_date)

print(min(55,22,23,42,52))
print(max(55,22,23,42,52))
print(abs(-12.98))
print(pow(4,3))

import math
print(math.sqrt(4))
print(math.ceil(9.1))
print(math.floor(9.7)) 

import json
string = "{'name':'noman','age':17} "
data = json.loads(string)
print(data)

import json
data = {
    "name":"abid",
    "age":17,
    "status":True

}
json.dumps(data)
print(type(data))

import json
x = '{"name":"john","age":17,"city":"new york"}'
y = json.loads(x)
print(y)

import json
x = '{"name":"john","age":17,"city":"new york"}'
y = json.loads(x)
print(y)
print(y["age"])


import json

# some JSON:
x = '{ "name":"John", "age":30, "city":"New York"}'

# parse x:
y = json.loads(x)

# the result is a Python dictionary:
print(y["age"])

import json
x={
    "name":"johan",
    "age":30,
    "city":"New York"
}
y = json.dumps(x)
print(y)

########################
import json

print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))
