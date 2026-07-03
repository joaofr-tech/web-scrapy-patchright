from patchright.sync_api import sync_playwright
import os

os.makedirs("screenshots", exist_ok=True)

def scrap_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch( 
            headless=False
        )

        context = browser.new_context(viewport=None) # novo perfil
        page = context.new_page() # nova aba

        page.goto("https://www.saucedemo.com") # site de acesso
        page.screenshot(path="screenshots/page-01 pagina de login.png") 

        # Login
        page.type("#user-name", "standard_user")
        page.type("#password", "secret_sauce")
        page.screenshot(path="screenshots/page-02 informações de login.png")

        page.click("#login-button")

        # Lista de produtos
        page.wait_for_selector("div.inventory_list")
        assert page.inner_text("span.title") == "Products"
        page.screenshot(path="screenshots/page-03 produtos.png")

        # Adiciona item ao carrinho
        page.click('[data-test="add-to-cart-sauce-labs-backpack"]')
        page.screenshot(path="screenshots/page-04 adicionando ao carrinho.png")
        page.click("#shopping_cart_container a")
        page.screenshot(path="screenshots/page-05 carrinho.png")

        # Verifica item no carrinho
        assert page.inner_text("span.title") == "Your Cart"
        assert "Backpack" in page.inner_text("div.cart_item")

        # Checkout
        page.click("button#checkout")
        page.type("#first-name", "Andre")
        page.type("#last-name", "Dourado")
        page.type("#postal-code", "99999-999")
        page.screenshot(path="page-06 checkout.png")
        page.click("input#continue")

        # Resumo do pedido
        assert "Checkout: Overview" in page.content()
        assert "Backpack" in page.inner_text("div.cart_item")
        assert "29.99" in page.inner_text("div.inventory_item_price")
        page.screenshot(path="screenshots/page-07 resumo.png")

        # Finaliza pedido
        page.click("button#finish")
        assert page.inner_text("h2") == "Thank you for your order!"
        page.wait_for_selector("img[alt='Pony Express']")
        page.screenshot(path="screenshots/page-08 finalizado.png")

        # Logout via menu
        page.click("button#react-burger-menu-btn")
        page.wait_for_timeout(2000)
        page.screenshot(path="screenshots/page-09 menu.png")
        page.click("#logout_sidebar_link")

        # Verificação final
        page.wait_for_selector("div#login_button_container")
        page.screenshot(path="screenshots/page-10 logout.png")


if __name__ == "__main__":
    scrap_saucedemo()