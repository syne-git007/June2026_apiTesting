import json
from urllib import response

from playwright.sync_api import APIRequestContext
import pytest
#filepath="C:\June-2026-API-Automation\grocery_api\data_global.json"
@pytest.mark.order(2)
def test_get_a_product(before_each_test: APIRequestContext):
    response = before_each_test.get("/products/5774")
    
    assert response.status==200
    response_json=response.json()
    print(json.dumps(response_json,indent=4))