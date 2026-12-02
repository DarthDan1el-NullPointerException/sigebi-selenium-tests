import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = os.getenv("BASE_URL", "http://localhost:5227")  # ajusta a tu app
SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


@pytest.fixture
def driver():
    """Crea un Chrome nuevo por cada test (Selenium 4 descarga el driver solo)."""
    options = Options()
    options.add_argument("--start-maximized")
    d = webdriver.Chrome(options=options)
    d.implicitly_wait(5)
    yield d
    d.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Toma una captura al terminar cada test y la incrusta en el reporte HTML."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return

    driver = item.funcargs.get("driver")
    if driver is None:
        return

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    status = "PASS" if report.passed else "FAIL"
    path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{status}_{stamp}.png")
    driver.save_screenshot(path)

    # pytest-html: adjunta la imagen al reporte
    extras = getattr(report, "extras", [])
    from pytest_html import extras as html_extras
    extras.append(html_extras.image(os.path.abspath(path)))
    report.extras = extras

    