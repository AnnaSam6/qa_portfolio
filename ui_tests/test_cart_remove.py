from playwright.sync_api import sync_playwright


def test_remove_from_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Логин
        page.goto("https://www.saucedemo.com/")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        # Добавление товара
        page.click("#add-to-cart-sauce-labs-backpack")

        # Переход в корзину
        page.click(".shopping_cart_link")

        # Удаление товара
        page.click("#remove-sauce-labs-backpack")

        # Проверка, что корзина пуста
        cart_badge = page.locator(".shopping_cart_badge")
        assert not cart_badge.is_visible()
        print("✅ Товар удалён из корзины")

        browser.close()