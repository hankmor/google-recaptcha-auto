# Chrome 自动化检测问题解决方案

## 问题描述

浏览器启动后显示"Chrome 正在被自动化软件控制"并且程序卡住，无法继续执行。

## 解决方案

### 1. 安装依赖

首先需要安装 selenium：

```bash
pip install selenium
```

### 2. 修改 Chrome 选项

在 main.py 中添加以下选项来隐藏自动化特征：

```python
# 隐藏自动化特征
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--disable-web-security")
chrome_options.add_argument("--allow-running-insecure-content")
chrome_options.add_argument("--disable-features=VizDisplayCompositor")
chrome_options.add_argument("--disable-dev-shm-usage")
```

### 3. 执行 JavaScript 隐藏特征

在创建 driver 后立即执行：

```python
driver = webdriver.Chrome(options=chrome_options)

# 执行JavaScript来隐藏自动化特征
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
```

### 4. 完整的修改后的代码

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def main():
    # 配置Chrome选项
    chrome_options = Options()

    # 使用已存在的Chrome用户数据目录
    chrome_options.add_argument("--user-data-dir=/Users/hank/Library/Application Support/Google/Chrome")
    chrome_options.add_argument("--profile-directory=Profile 25")

    # 隐藏自动化特征
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # 创建driver实例
    driver = webdriver.Chrome(options=chrome_options)

    # 执行JavaScript来隐藏自动化特征
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    try:
        print("正在导航到目标网址...")
        driver.get("https://www.google.com/recaptcha/admin/site/733312734/setup")
        print(f"当前URL: {driver.current_url}")

        # 等待用户输入
        input("程序已启动，按回车键退出...")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()
```

### 5. 测试步骤

1. 安装 selenium：`pip install selenium`
2. 确保 Chrome 浏览器已关闭
3. 运行修改后的代码：`python main.py`
4. 检查浏览器是否正常启动且没有显示自动化警告

### 6. 如果仍有问题

如果仍然遇到问题，可以尝试：

1. **使用临时用户数据目录**：

   ```python
   import tempfile
   temp_dir = tempfile.mkdtemp(prefix="chrome_selenium_")
   chrome_options.add_argument(f"--user-data-dir={temp_dir}")
   ```

2. **添加更多隐藏选项**：

   ```python
   chrome_options.add_argument("--no-sandbox")
   chrome_options.add_argument("--disable-gpu")
   chrome_options.add_argument("--remote-debugging-port=9222")
   ```

3. **使用 undetected-chromedriver**：

   ```bash
   pip install undetected-chromedriver
   ```

   然后使用：

   ```python
   import undetected_chromedriver as uc
   driver = uc.Chrome()
   ```

## 注意事项

- 确保 Chrome 浏览器版本与 ChromeDriver 版本匹配
- 如果使用已登录的配置文件，确保 Chrome 进程已完全关闭
- 某些网站可能有额外的反自动化检测，可能需要更高级的隐藏技术
