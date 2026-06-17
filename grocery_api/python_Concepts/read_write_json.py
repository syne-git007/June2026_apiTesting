import json

filepath="C:\June-2026-API-Automation\grocery_api\data_global.json"
with open(filepath,"r")as f:
    data=json.load(f)

print(data["cName"])
print(data["empid"])
print(data["empname"])

data["base_url"]="https://grocery.click"
with open(filepath,"w") as f:
    json.dump(data,f,indent =4 )