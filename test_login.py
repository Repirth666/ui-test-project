"""
UI 自动化用例：saucedemo.com 登录 + 购物车

运行方式：pytest test_login.py -v
（开浏览器、登录这些准备工作都在 conftest.py 的 fixture 里，用例只写"测什么"）
"""


def test_login_success(page):
    """用例1：正确账号密码 -> 登录成功，跳转商品页"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    page.wait_for_url("**/inventory.html")
    assert page.url == "https://www.saucedemo.com/inventory.html"
    print("✅ 用例1通过：登录成功")


def test_login_wrong_password(page):
    """用例2：密码错误 -> 出现错误提示，且不跳转"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "wrong_pwd")
    page.click("#login-button")

    error = page.locator("[data-test='error']")
    error.wait_for()
    assert error.is_visible()
    assert "inventory.html" not in page.url
    print("✅ 用例2通过：错误提示 =", error.inner_text())


def test_add_to_cart(logged_in_page):
    """用例3：登录后，把第一个商品加入购物车，购物车数量变成 1"""
    page = logged_in_page

    page.click("#add-to-cart-sauce-labs-backpack")

    badge = page.locator(".shopping_cart_badge")
    badge.wait_for()
    assert badge.inner_text() == "1"
    print("✅ 用例3通过：购物车数量 =", badge.inner_text())


def test_checkout(logged_in_page):
    """用例4：完整下单流程——加购 -> 购物车 -> 结算 -> 填信息 -> 完成，看到感谢页"""
    page = logged_in_page

    # 1. 加购
    page.click("#add-to-cart-sauce-labs-backpack")
    # 2. 进购物车
    page.click(".shopping_cart_link")
    # 3. 点结算
    page.click("#checkout")
    # 4. 填收货信息
    page.fill("#first-name", "张")
    page.fill("#last-name", "三")
    page.fill("#postal-code", "230000")
    # 5. 继续
    page.click("#continue")
    # 6. 完成下单
    page.click("#finish")

    # 断言：出现"感谢下单"的提示
    header = page.locator(".complete-header")
    header.wait_for()
    assert header.inner_text() == "Thank you for your order!"
    print("✅ 用例4通过：下单成功")
