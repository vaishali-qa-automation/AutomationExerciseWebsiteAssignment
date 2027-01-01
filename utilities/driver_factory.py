from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

BLOCKED_URL_PATTERNS = [
    "*doubleclick.net*",
    "*googlesyndication.com*",
    "*googleadservices.com*",
    "*google-analytics.com*",
    "*googleads.g.doubleclick.net*",
    "*adservice.google.com*",
    "*pagead2.googlesyndication.com*",
    "*tpc.googlesyndication.com*",
    "*aswift_*",
    "*amazon-adsystem.com*",
    "*adnxs.com*",
    "*ads.yahoo.com*",
    "*adskeeper.co.uk*",
    "*adcolony.com*",
    "*outbrain.com*",
    "*taboola.com*",
    "*moatads.com*",
]

def _block_ads_via_cdp(driver):
    """Block ad domains using Chrome DevTools Protocol. Works on Chrome & Edge."""
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": BLOCKED_URL_PATTERNS})

def _build_chromium_driver(driver_class, options_class, headless):
    """Shared setup for Chromium-based browsers (Chrome, Edge)."""
    options = options_class()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-first-run")
    options.add_argument("--disable-popup-blocking")

    driver = driver_class(options=options)
    try:
        _block_ads_via_cdp(driver)
    except Exception:
        driver.quit()
        raise
    return driver


def _build_chrome_driver(headless=True):
    return _build_chromium_driver(webdriver.Chrome, ChromeOptions, headless)


def _build_edge_driver(headless=True):
    return _build_chromium_driver(webdriver.Edge, EdgeOptions, headless)

def _build_firefox_driver(headless=True):
    options = FirefoxOptions()
    if headless:
        options.add_argument("-headless")
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    return webdriver.Firefox(options=options)


BROWSER_BUILDERS = {
    "chrome": _build_chrome_driver,
    "firefox": _build_firefox_driver,
    "edge": _build_edge_driver,
}

def get_driver(browser: str, headless: bool = True):
    browser_name = browser.lower().strip()
    builder = BROWSER_BUILDERS.get(browser_name)
    if builder is None:
        supported = ", ".join(BROWSER_BUILDERS)
        raise ValueError(f"Unsupported browser '{browser}'. Choose from: {supported}")
    return builder(headless)

