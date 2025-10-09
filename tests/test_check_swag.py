
from pages.swag_labs import SwagLabs

def test_check_icon(browser):
  swag_page = SwagLabs(browser)
  swag_page.visit()
  assert swag_page.exist_icon()

def test2(browser):
    demo_page = SwagLabs(browser)
    demo_page.visit()
    assert demo_page.exist_username()


def test3(browser):
    demo_page = SwagLabs(browser)
    demo_page.visit()
    assert demo_page.exist_password()








