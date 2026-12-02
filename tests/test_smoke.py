def test_abre_login(driver, base_url):
    driver.get(base_url)
    assert driver.title != ""