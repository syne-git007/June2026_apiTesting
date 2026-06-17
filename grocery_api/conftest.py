import json

from playwright.sync_api import Playwright
import pytest

filepath="C:\\June-2026-API-Automation\\grocery_api\\data_global.json"
@pytest.fixture(scope="function")
def before_each_test(playwright:Playwright):
    request=playwright.request.new_context()
    with open(filepath,"r")as file:
        data=json.load(file)
    request=playwright.request.new_context(base_url=data["base_url"])
    yield request
    request.dispose()  # Dispose of the request context after each test