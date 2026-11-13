import pytest

@pytest.fixture(scope="session")
def app_name():
    return "Orange HRM"

@pytest.fixture(scope="session")
def app_url():
    return"https://opensource-demo.orangehrmlive.com"