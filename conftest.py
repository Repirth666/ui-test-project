"""
pytest 的公共配置：fixture（夹具）

fixture 就是"每个用例要用的准备工作"，比如打开浏览器、登录。
写在这里，pytest 会自动加载；用例函数只要在参数里写 fixture 的名字，
pytest 就会自动把准备好的东西传进去。
"""
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    """打开浏览器，把 page 交给用例；用例跑完后自动关掉浏览器"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)    # 后台无窗口跑（想看过程就临时改成 False）
        page = browser.new_page()
        page.set_default_timeout(60000)              # 操作超时改 60 秒（默认 30 秒，网络慢时不够）
        page.set_default_navigation_timeout(60000)   # 页面跳转超时也改 60 秒
        yield page                    # 先把 page 交给用例去用
        browser.close()               # 再关掉浏览器


@pytest.fixture
def logged_in_page(page):
    """在 page 的基础上，先完成登录，再交给用例（给需要"已登录"的用例用）"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_url("**/inventory.html")
    return page
