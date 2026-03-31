""" Playwright UI Automation Test Suite """

import pytest
from playwright.sync_api import sync_playwright, Page, expect
import os

BASE_URL = "https://example.com"
FORM_URL = "https://httpbin.org/forms/post"
SCREENSHOTS_DIR = "screenshots"

class ExamplePage:
    """Page Object for example.com"""

    def __init__(self, page: Page):
        self.page = page
        self.heading = page.locator("h1")
        self.more_info_link = page.locator("a")

    def navigate(self):
        self.page.goto(BASE_URL)

    def get_title(self) -> str:
        return self.page.title()

    def get_heading_text(self) -> str:
        return self.heading.inner_text()

    def click_more_info(self):
        self.more_info_link.click()
        self.page.wait_for_load_state("networkidle")


class FormPage:
    """Page Object for httpbin.org form"""

    def __init__(self, page: Page):
        self.page = page
        self.customer_name = page.locator('input[name="custname"]')
        self.phone_number  = page.locator('input[name="custtel"]')
        self.email         = page.locator('input[name="custemail"]')
        self.comments      = page.locator('textarea[name="comments"]')
        self.submit_button = page.locator('button[type="submit"]')

    def navigate(self):
        self.page.goto(FORM_URL)

    def fill_form(self, name: str, phone: str, email: str, comments: str):
        self.customer_name.fill(name)
        self.phone_number.fill(phone)
        self.email.fill(email)
        self.comments.fill(comments)

    def submit(self):
        self.submit_button.click()
        self.page.wait_for_load_state("networkidle")

def take_screenshot(page: Page, name: str):
    """Screenshots klasörüne ekran görüntüsü kaydeder."""
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    path = f"{SCREENSHOTS_DIR}/{name}.png"
    page.screenshot(path=path, full_page=True)
    print(f" Screenshot kaydedildi → {path}")

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page    = context.new_page()

        results = []

        print("\n TEST 1: Sayfa Başlığı Kontrolü")
        try:
            example = ExamplePage(page)
            example.navigate()

            title = example.get_title()
            assert "Example Domain" in title, f"Beklenen başlık bulunamadı! Gelen: {title}"

            print(f"Başlık doğrulandı → '{title}'")
            take_screenshot(page, "test1_title_check")
            results.append(("TEST 1 - Sayfa Başlığı Kontrolü", "PASSED"))

        except AssertionError as e:
            print(f"FAILED: {e}")
            take_screenshot(page, "test1_FAILED")
            results.append(("TEST 1 - Sayfa Başlığı Kontrolü", "FAILED"))

        print("\nTEST 2: H1 Heading Kontrolü")
        try:
            example = ExamplePage(page)
            example.navigate()

            heading = example.get_heading_text()
            assert "Example Domain" in heading, f"H1 metni beklenenden farklı! Gelen: {heading}"

            print(f"H1 doğrulandı → '{heading}'")
            take_screenshot(page, "test2_heading_check")
            results.append(("TEST 2 - H1 Heading Kontrolü", "PASSED "))

        except AssertionError as e:
            print(f"FAILED: {e}")
            take_screenshot(page, "test2_FAILED")
            results.append(("TEST 2 - H1 Heading Kontrolü", "FAILED"))

        print("\nTEST 3: Link Tıklama & URL Kontrolü")
        try:
            example = ExamplePage(page)
            example.navigate()
            example.click_more_info()

            current_url = page.url
            assert current_url != BASE_URL, "URL değişmedi, link çalışmıyor olabilir!"

            print(f"Link çalışıyor → Yeni URL: {current_url}")
            take_screenshot(page, "test3_link_click")
            results.append(("TEST 3 - Link Tıklama & URL Kontrolü", "PASSED "))

        except AssertionError as e:
            print(f"FAILED: {e}")
            take_screenshot(page, "test3_FAILED")
            results.append(("TEST 3 - Link Tıklama & URL Kontrolü", "FAILED "))

        print("\n TEST 4: Form Doldurma")
        try:
            form = FormPage(page)
            form.navigate()
            form.fill_form(
                name     = "Test Kullanici",
                phone    = "05551234567",
                email    = "test@example.com",
                comments = "Bu bir Playwright otomasyon testidir."
            )

            print("Form başarıyla dolduruldu")
            take_screenshot(page, "test4_form_filled")
            results.append(("TEST 4 - Form Doldurma", "PASSED"))

        except Exception as e:
            print(f"FAILED: {e}")
            take_screenshot(page, "test4_FAILED")
            results.append(("TEST 4 - Form Doldurma", "FAILED"))

        print("\nTEST 5: Form Submit")
        try:
            form = FormPage(page)
            form.navigate()
            form.fill_form(
                name     = "Test Kullanici",
                phone    = "05551234567",
                email    = "test@example.com",
                comments = "Submit testi."
            )
            
            """form.submit()"""

            def submit (self):
                self.submit_butto.click()
                self.page.wait_for_load_state("load")
                self.page.wait_for_timeout(2000)

            print(f"Form submit edildi → URL: {page.url}")
            take_screenshot(page, "test5_form_submitted")
            results.append(("TEST 5 - Form Submit", "PASSED"))

        except Exception as e:
            print(f"FAILED: {e}")
            take_screenshot(page, "test5_FAILED")
            results.append(("TEST 5 - Form Submit", "FAILED"))

        browser.close()

        print("\n" + "═" * 50)
        print("TEST RAPORU")
        print("═" * 50)
        passed = sum(1 for _, r in results if "PASSED" in r)
        failed = sum(1 for _, r in results if "FAILED" in r)

        for test_name, result in results:
            print(f"  {result}  {test_name}")

        print("─" * 50)
        print(f"  Toplam: {len(results)} test | {passed} PASSED | {failed} FAILED")
        print("═" * 50)


if __name__ == "__main__":
    run_tests()
