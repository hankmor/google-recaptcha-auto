# Google reCAPTCHA 自动生成工具

一个用于自动生成 Google reCAPTCHA 的 Python 工具，可以批量创建 reCAPTCHA 站点配置。

## 功能特性

- 🚀 **自动化操作**：使用 Selenium 自动操作 Google reCAPTCHA 管理页面
- 🔐 **保持登录状态**：使用本地用户数据目录，避免重复登录
- 📝 **批量生成**：支持批量生成多个 reCAPTCHA 配置
- ⏰ **时间戳标签**：自动使用时间戳作为标签，确保唯一性
- 🛡️ **反检测**：隐藏自动化特征，避免被检测

## 系统要求

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) 0.7.3+
- Google Chrome 浏览器
- 与 Chrome 浏览器对应的 ChromeDriver

## 安装步骤

### 1. 克隆项目

```bash
git clone git@github.com:hankmor/google-recaptcha-auto.git
cd google-recaptcha-auto
```

### 2. 创建虚拟环境

推荐使用 [uv](https://docs.astral.sh/uv/) 管理项目

```bash
uv venv
```

### 3. 安装依赖

```bash
uv sync
```

### 4. 安装 ChromeDriver

确保你的系统已安装 [ChromeDriver](https://googlechromelabs.github.io/chrome-for-testing/)，并且版本与 Chrome 浏览器版本匹配。

## 使用方法

### 基本使用

1. **激活虚拟环境**：

   ```bash
   source .venv/bin/activate
   ```

2. **运行程序**：

   ```bash
   python main.py
   ```
   
如果使用 uv, 则直接运行即可, 虚拟环境会自动激活:

```
uv run main.py
```

3. **按提示输入**：

   - 输入要生成的数量（1-100）
   - 输入域名（如：example.com）

### 程序流程

1. **启动浏览器**：程序会自动启动 Chrome 浏览器
2. **导航到管理页面**：自动访问 Google reCAPTCHA 管理页面
3. **填写表单**：
   - 设置标签（使用时间戳）
   - 选择 reCAPTCHA v2 类型
   - 输入指定域名
4. **提交并获取结果**：自动提交表单并获取生成的密钥
5. **批量处理**：重复上述过程直到完成所有生成任务

## 配置说明

### Chrome 配置

程序使用项目目录下的 `chrome_user_data` 文件夹来保存用户数据：

- **首次运行**：创建新的用户数据目录，需要手动登录 Google 账户
- **后续运行**：使用已保存的登录状态，无需重复登录

## 项目结构

```
google-recaptcha-auto/
├── main.py             # 主程序文件
├── pyproject.toml      # 项目配置文件
├── README.md           # 项目说明文档
├── docs/               # 文档目录
├── .venv/              # Python 虚拟环境
├── chrome_user_data/   # Chrome 用户数据目录
└── .gitignore          # Git 忽略文件
```

### 常见问题

1. **Chrome 启动失败**：

   - 确保 Chrome 浏览器已安装
   - 检查 ChromeDriver 版本是否匹配

2. **登录问题**：

   - 首次运行需要手动登录 Google 账户
   - 确保账户有访问 reCAPTCHA 管理页面的权限

3. **元素定位失败**：

   - 可能是页面结构发生变化
   - 检查网络连接是否正常

### 反检测措施

程序包含以下反检测措施：

```python
# 隐藏自动化特征
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)
chrome_options.add_argument("--disable-blink-features=AutomationControlled")

# 执行 JavaScript 隐藏 webdriver 属性
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
```

## 开发说明

### 环境设置

```bash
# 安装开发依赖
pip install -e .

# 运行测试
python main.py
```

## 许可证

本项目仅供学习和研究使用，请遵守 Google 的服务条款。

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目。

## 更新日志

### v0.1.0

- 初始版本
- 支持基本的 reCAPTCHA 自动生成功能
- 实现批量生成和用户数据持久化
