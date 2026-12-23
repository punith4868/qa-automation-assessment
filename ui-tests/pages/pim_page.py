import uuid
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PimPage:
    PIM_MENU=(By.XPATH, "(//*[.='PIM'])[3]")
    ADD_EMPLOYEE=(By.XPATH, "//button[.=' Add ']")
    FIRST_NAME=(By.CSS_SELECTOR, "input[name='firstName']")
    MIDDLE_NAME=(By.CSS_SELECTOR, "input[name='middleName']")
    LAST_NAME=(By.CSS_SELECTOR, "input[name='lastName']")
    SAVE_BUTTON=(By.CSS_SELECTOR, "button[type='submit']")
    SALARY_MENU=(By.XPATH, "//a[contains(text(),'Salary')]")
    FORM_LOADER = (By.CLASS_NAME, "oxd-form-loader")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def create_employee(self, employee_data):
        self.wait.until(EC.element_to_be_clickable(self.PIM_MENU)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_EMPLOYEE)).click()
        employee_name=f"Automation{uuid.uuid4().hex[:6]}"
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME)).send_keys(employee_name)
        self.driver.find_element(*self.MIDDLE_NAME).send_keys(employee_data["middle_name"])
        self.driver.find_element(*self.LAST_NAME).send_keys(employee_data["last_name"])
        self.wait.until(EC.invisibility_of_element_located(self.FORM_LOADER))
        self.wait.until(EC.element_to_be_clickable(self.SAVE_BUTTON)).click()
        # self.wait.until(EC.element_to_be_clickable(self.SAVE_BUTTON)).click()
        return employee_name

    def navigate_to_salary(self):
        self.wait.until(EC.element_to_be_clickable(self.SALARY_MENU)).click()
        

