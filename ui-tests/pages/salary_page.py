from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SalaryPage:
    ADD_BUTTON =(By.XPATH, "(//button[text()=' Add '])[1]")

    SALARY_COMPONENT = (By.XPATH, "//label[text()='Salary Component']/following::input[1]")

    AMOUNT =(By.XPATH, "//label[text()='Amount']/following::input[1]")

    COMMENTS =(By.XPATH, "//label[text()='Comments']/following::textarea[1]")

    SAVE_BUTTON = (By.XPATH, "//button[@type='submit']")

    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class,'oxd-toast-content')]")
    FORM_LOADER = (By.CLASS_NAME, "oxd-form-loader")
   

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_add_salary_form(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON)).click()

    def enter_salary_component(self, component, amount):
        self.wait.until(EC.visibility_of_element_located(self.SALARY_COMPONENT)).send_keys(component)

        self.wait.until(EC.visibility_of_element_located(self.AMOUNT)).send_keys(str(amount))

    def enter_comments(self, comments):
        self.wait.until(EC.visibility_of_element_located(self.COMMENTS)).send_keys(comments)

    def save_salary_component(self):
        self.wait.until(EC.element_to_be_clickable(self.SAVE_BUTTON)).click()


    def select_dropdown_option(self, label, option):
            self.wait.until(EC.invisibility_of_element_located(self.FORM_LOADER))
            
            dropdown = (By.XPATH, f"//label[text()='{label}']/following::div[contains(@class,'oxd-select-text')][1]")
    
            self.wait.until(EC.element_to_be_clickable(dropdown)).click()
    
            option_locator = (By.XPATH, f"//div[@role='option']/span[contains(text(),'{option}')]")
    
            self.wait.until(EC.element_to_be_clickable(option_locator)).click()

    def verify_salary_component_exists(self, component):
            locator = (By.XPATH, f"//div[contains(text(),'{component}')]")

            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    def verify_success_message(self):
        message = self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE))
        return message.text

    def verify_required_field_errors(self):
        self.wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "oxd-input-field-error-message")))

        errors = self.driver.find_elements(By.CLASS_NAME, "oxd-input-field-error-message")

        return [error.text for error in errors]

    def get_amount_validation_error(self):
        locator = (By.XPATH, "//label[text()='Amount']/following::span[contains(@class,'oxd-input-field-error-message')][1]")

        return self.wait.until(EC.visibility_of_element_located(locator)).text