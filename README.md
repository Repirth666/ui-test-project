# UI 自动化测试项目（Playwright）

用 Playwright 对真实电商网站 [saucedemo.com](https://www.saucedemo.com/) 做 UI 自动化测试。

## 被测对象

saucedemo.com —— 一个专门给测试人员练习的电商网站，有登录、商品、购物车、结算等完整流程。
测试账号：`standard_user` / `secret_sauce`

## 项目结构

```
ui-test-project/
├── conftest.py       # pytest fixture：打开浏览器、登录
├── test_login.py     # 测试用例（4 条）
├── requirements.txt  # 依赖
└── README.md
```

## 测试用例

| 用例 | 场景 | 断言 |
|---|---|---|
| test_login_success | 正确账号密码登录 | 跳转到商品页 |
| test_login_wrong_password | 密码错误 | 出现错误提示、不跳转 |
| test_add_to_cart | 加入购物车 | 购物车数量变为 1 |
| test_checkout | 完整下单流程 | 出现"感谢下单"页 |

## 怎么运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 下载浏览器（只需一次）
playwright install chromium

# 3. 运行测试
pytest test_login.py -v
```

## 用到的技能

- **Playwright**：页面自动化（打开网页、填表单、点击、跳转）
- **pytest + fixture**：用 fixture 管理"浏览器生命周期"和"登录前置条件"，避免重复代码
- **元素定位**：id（`#id`）、class（`.class`）、自定义属性（`[data-test="..."]`）三种方式
- **断言**：验证 URL、元素可见性、元素文字内容
