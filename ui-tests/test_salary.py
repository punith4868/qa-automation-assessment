from pages.login_page import LoginPage
from pages.pim_page import PimPage
from pages.salary_page import SalaryPage
import pytest

def test_add_salary_component(driver):
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        assert "OrangeHRM" in driver.title
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee()
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.select_dropdown_option("Pay Grade", "Grade 1")
        salary_page.select_dropdown_option("Pay Frequency", "Monthly")
        salary_page.select_dropdown_option("Currency", "United States Dollar")
        salary_page.enter_salary_component("Basic salary", 50000)
        salary_page.enter_comments("test data")
        salary_page.save_salary_component()
        salary_page.verify_success_message()

def test_salary_mandatory_fields_validation(driver):
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        assert "OrangeHRM" in driver.title
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee()
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.save_salary_component()
        errors=salary_page.verify_required_field_errors()
        assert "Required" in errors
        assert len(errors) >= 3

@pytest.mark.parametrize("amount, expected_valid",[(40000, True),(39999, False),(50000, True),(50001,"False")])
def test_salary_amount_validation(driver, amount, expected_valid):
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        assert "OrangeHRM" in driver.title
        login_page=LoginPage(driver)
        login_page.login_with_saved_credentials()
        assert "dashboard" in driver.current_url.lower()
        pim_page=PimPage(driver)
        pim_page.create_employee()
        pim_page.navigate_to_salary()
        salary_page=SalaryPage(driver)
        salary_page.open_add_salary_form()
        salary_page.select_dropdown_option("Pay Grade", "Grade 2")
        salary_page.select_dropdown_option("Pay Frequency", "Monthly")
        salary_page.select_dropdown_option("Currency", "United States Dollar")
        salary_page.enter_salary_component("Basic salary", amount)
        if expected_valid:
            salary_page.save_salary_component()
            success_message = salary_page.verify_success_message()
            assert "Success" in success_message
            assert salary_page.verify_salary_component_exists("Basic salary")
        else:
            error_message = salary_page.get_amount_validation_error()
            assert error_message == "Should be within Min/Max values"