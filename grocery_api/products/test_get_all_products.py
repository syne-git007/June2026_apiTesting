import json

from playwright.sync_api import APIRequestContext
import pytest
#filepath="C:\June-2026-API-Automation\grocery_api\data_global.json"
@pytest.mark.order(3)
def test_get_all_products(before_each_test: APIRequestContext):
    response = before_each_test.get("/products",
      params={
         "category":"candy",
         "results":2,
         "available":"true"
      }
      
      )
    status_code=response.status
    assert status_code==200
    print(json.dumps(response.json(),indent=4))