import pytest
from selenium import webdriver
from test_data_loader import load_salary_data
import pytest


@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()



@pytest.fixture
def salary_data():
    return load_salary_data()