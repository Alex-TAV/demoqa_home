from pages.swag_labs import SwagLabs

def test_check_icon(browser):
    check_icon = SwagLabs(browser)
    check_icon.visit()
    assert check_icon.exist_icon()

def test_field_name(browser):
    field_name = SwagLabs(browser)
    field_name.visit()
    assert field_name.exist_field_name()

def test_field_password(browser):
    field_password = SwagLabs(browser)
    field_password.visit()
    assert field_password.exist_field_password()