import json

name = "guo-xiao-qu"

def make_data():
    data = {"message": "hello", "from": name}
    return json.dumps(data)

print(make_data())
