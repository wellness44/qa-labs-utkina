"""Варіант 5: перевірка форми оформлення (крок 1) з порожнім полем.

Запуск від імені іншого користувача:
    $env:SAUCE_USER="problem_user"; pytest -v      (PowerShell)
"""
import os

from playwright.sync_api import Page, expect

USER = os.getenv("SAUCE_USER", "standard_user")
PASSWORD = "secret_sauce"


def login(page: Page, user: str = USER, password: str = PASSWORD) -> None:
    page.goto("/")
    page.get_by_test_id("username").fill(user)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()


def open_checkout_step_one(page: Page) -> None:
    """Arrange: вхід, товар у кошику, відкрита форма «Your Information»."""
    login(page)
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()
    page.get_by_test_id("checkout").click()
    expect(page.get_by_test_id("firstName"), "Форма кроку 1 не відкрилась").to_be_visible()


def test_checkout_with_empty_first_name_shows_error(page: Page):
    open_checkout_step_one(page)
    # Act: ім'я не вводимо
    page.get_by_test_id("lastName").fill("Koval")
    page.get_by_test_id("postalCode").fill("01001")
    page.get_by_test_id("continue").click()
    # Assert
    expect(page.get_by_test_id("error"),
           "Не показано помилку про порожнє ім'я").to_have_text("Error: First Name is required")
    expect(page, "Перехід на крок 2 не мав відбутися").to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html")


def test_checkout_with_empty_postal_code_shows_error(page: Page):
    open_checkout_step_one(page)
    # Act: індекс не вводимо
    page.get_by_test_id("firstName").fill("Olena")
    page.get_by_test_id("lastName").fill("Koval")
    page.get_by_test_id("continue").click()
    # Assert
    expect(page.get_by_test_id("error"),
           "Не показано помилку про порожній індекс").to_have_text("Error: Postal Code is required")
    expect(page, "Перехід на крок 2 не мав відбутися").to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html")
