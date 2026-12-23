from pages.login_page import LoginPage
from pages.pim_page import PimPage
from pages.salary_page import SalaryPage
import pytest
from test_data_loader import load_salary_data


salary_data_for_tests = load_salary_data()

amount_scenarios = [
    (item["amount"], item["expected_valid"])
    for item in salary_data_for_tests["amount_scenarios"]
]


def test_add_salary_component(driver,salary_data):
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee(salary_data["employee"])
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.select_dropdown_option("Pay Grade", salary_data["salary"]["pay_grade"])
        salary_page.select_dropdown_option("Pay Frequency",  salary_data["salary"]["pay_frequency"])
        salary_page.select_dropdown_option("Currency", salary_data["salary"]["currency"])
        salary_page.enter_salary_component(salary_data["salary"]["component"], salary_data["salary"]["minimum_amount"])
        salary_page.enter_comments("test data")
        salary_page.save_salary_component()
        salary_page.verify_success_message()

def test_salary_mandatory_fields_validation(driver, salary_data):
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee(salary_data["employee"])
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.save_salary_component()
        errors=salary_page.verify_required_field_errors()
        assert "Required" in errors
        assert len(errors) >= 3

@pytest.mark.parametrize("amount, expected_valid",amount_scenarios)
def test_salary_amount_validation(driver,salary_data, amount, expected_valid):
        salary=salary_data["salary"]
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee(salary_data["employee"])
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.select_dropdown_option("Pay Grade", salary["pay_grade"])
        salary_page.select_dropdown_option("Pay Frequency",  salary["pay_frequency"])
        salary_page.select_dropdown_option("Currency", salary["currency"])
        salary_page.enter_salary_component(salary["component"], amount )
        if expected_valid:
            salary_page.save_salary_component()
            success_message = salary_page.verify_success_message()
            assert "Success" in success_message
            assert salary_page.verify_salary_component_exists(salary["component"])
        else:
            error_message = salary_page.get_amount_validation_error()
            assert error_message == salary_data["validation"]["expected_error"]