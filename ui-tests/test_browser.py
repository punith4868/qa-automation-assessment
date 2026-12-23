
def test_chrome_launch(driver):
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        assert "OrangeHRM" in driver.title
        
