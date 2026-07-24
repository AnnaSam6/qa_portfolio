from playwright.sync_api import sync_playwright


def test_add_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Логин
        page.goto("https://www.saucedemo.com/")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        # Добавление товара в корзину
        page.click("#add-to-cart-sauce-labs-backpack")

        # Проверка, что товар добавился
        cart_badge = page.inner_text(".shopping_cart_badge")
        assert cart_badge == "1"
        print("✅ Товар добавлен в корзину")

        browser.close()