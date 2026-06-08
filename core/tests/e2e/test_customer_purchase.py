from playwright.sync_api import sync_playwright


def test_customer_purchase():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        page.goto(
            "http://localhost:8000"
        )

        page.click(
            "text=Notebook"
        )

        page.click(
            "text=Adicionar ao Carrinho"
        )

        page.click(
            "text=Carrinho"
        )

        page.click(
            "text=Finalizar Compra"
        )

        page.fill(
            "#cep",
            "69000000"
        )

        page.click(
            "text=Calcular Frete"
        )

        page.click(
            "text=PIX"
        )

        page.click(
            "text=Pagar"
        )

        assert page.locator(
            "text=Pedido realizado"
        ).is_visible()

        browser.close()


def test_checkout_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()

        page = browser.new_page()

        page.goto(
            "http://localhost:8000"
            )

        page.click(
            "text=Mouse Gamer"
            )

        page.click(
            "text=Adicionar ao Carrinho"
            )

        page.click(
            "text=Finalizar Compra"
            )

        page.click(
            "text=PIX"
            )

        page.click(
            "text=Confirmar Pedido"
            )

        assert page.url.endswith(
            "/pedido-sucesso"
            )

        browser.close()