from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login(username, password):
    driver = webdriver.Chrome()
    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.maximize_window()

    
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    
    try:
        driver.find_element(By.XPATH, "//h1[contains(text(),'Logged In Successfully')]")
        print(f" Login successful for user: {username}")
        result = "Pass"
    except:
        print(f" Login failed for user: {username}")
        result = "Fail"

    
    driver.save_screenshot(f"{username}_login_result.png")
    driver.quit()
    return result

print("\n--- Running Automated Login Tests ---")
valid_result = test_login("student", "Password123")
invalid_result = test_login("wronguser", "wrongpass")

print("\nSummary of Results:")
print(f"Valid credentials: {valid_result}")
print(f"Invalid credentials: {invalid_result}")
