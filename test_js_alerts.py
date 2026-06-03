"""
Тест для страницы JavaScript Alerts (the-internet.herokuapp.com)
Задача: вызвать каждый тип Alert и взаимодействовать с ними:
- JS Alert: принять (OK)
- JS Confirm: принять (OK) и отклонить (Cancel)
- JS Prompt: ввести текст и принять, отклонить
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def setup_driver() -> webdriver.Chrome:
    """Настройка и запуск драйвера Chrome"""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver


def test_js_alert(driver: webdriver.Chrome) -> None:
    """Тестирует JS Alert: нажать кнопку, принять alert"""
    print("\n=== ТЕСТ 1: JS ALERT ===")
    
    button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsAlert()']")
    button.click()
    print("Кнопка JS Alert нажата")
    
    time.sleep(1)
    alert = driver.switch_to.alert
    print(f"Текст alert: '{alert.text}'")
    alert.accept()
    print("Alert принят (OK)")
    
    result = driver.find_element(By.ID, "result").text
    print(f"Результат: '{result}'")
    
    assert "You successfully clicked an alert" in result
    print("Проверка пройдена")


def test_js_confirm_accept(driver: webdriver.Chrome) -> None:
    """Тестирует JS Confirm: нажать кнопку, принять (OK)"""
    print("\n=== ТЕСТ 2: JS CONFIRM (ACCEPT) ===")
    
    button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
    button.click()
    print("Кнопка JS Confirm нажата")
    
    time.sleep(1)
    alert = driver.switch_to.alert
    print(f"Текст alert: '{alert.text}'")
    alert.accept()
    print("Alert принят (OK)")
    
    result = driver.find_element(By.ID, "result").text
    print(f"Результат: '{result}'")
    
    assert "You clicked: Ok" in result
    print("Проверка пройдена")


def test_js_confirm_dismiss(driver: webdriver.Chrome) -> None:
    """Тестирует JS Confirm: нажать кнопку, отклонить (Cancel)"""
    print("\n=== ТЕСТ 3: JS CONFIRM (DISMISS) ===")
    
    button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
    button.click()
    print("Кнопка JS Confirm нажата")
    
    time.sleep(1)
    alert = driver.switch_to.alert
    print(f"Текст alert: '{alert.text}'")
    alert.dismiss()
    print("Alert отклонён (Cancel)")
    
    result = driver.find_element(By.ID, "result").text
    print(f"Результат: '{result}'")
    
    assert "You clicked: Cancel" in result
    print("Проверка пройдена")


def test_js_prompt_accept(driver: webdriver.Chrome) -> None:
    """Тестирует JS Prompt: нажать кнопку, ввести текст, принять"""
    print("\n=== ТЕСТ 4: JS PROMPT (ACCEPT WITH TEXT) ===")
    
    button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsPrompt()']")
    button.click()
    print("Кнопка JS Prompt нажата")
    
    time.sleep(1)
    alert = driver.switch_to.alert
    print(f"Текст alert: '{alert.text}'")
    
    input_text = "Hello from Selenium!"
    alert.send_keys(input_text)
    print(f"Введён текст: '{input_text}'")
    alert.accept()
    print("Alert принят (OK)")
    
    result = driver.find_element(By.ID, "result").text
    print(f"Результат: '{result}'")
    
    assert input_text in result
    print("Проверка пройдена")


def test_js_prompt_dismiss(driver: webdriver.Chrome) -> None:
    """Тестирует JS Prompt: нажать кнопку, отклонить"""
    print("\n=== ТЕСТ 5: JS PROMPT (DISMISS) ===")
    
    button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsPrompt()']")
    button.click()
    print("Кнопка JS Prompt нажата")
    
    time.sleep(1)
    alert = driver.switch_to.alert
    print(f"Текст alert: '{alert.text}'")
    alert.dismiss()
    print("Alert отклонён (Cancel)")
    
    result = driver.find_element(By.ID, "result").text
    print(f"Результат: '{result}'")
    
    assert "You entered: null" in result
    print("Проверка пройдена")


def test_js_alerts() -> None:
    """Основной тест: запуск всех проверок"""
    driver = setup_driver()
    
    print("=" * 50)
    print("ТЕСТ: JAVASCRIPT ALERTS")
    print("=" * 50)
    
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    print("\nСтраница загружена")
    
    time.sleep(2)
    
    test_js_alert(driver)
    test_js_confirm_accept(driver)
    test_js_confirm_dismiss(driver)
    test_js_prompt_accept(driver)
    test_js_prompt_dismiss(driver)
    
    print("\n" + "=" * 50)
    print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО")
    print("=" * 50)
    
    driver.quit()
    print("\nБраузер закрыт")


if __name__ == "__main__":
    test_js_alerts()