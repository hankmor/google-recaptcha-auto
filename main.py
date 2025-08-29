from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time


def input_count():
    count_str = input("请输入要生成的数量(1-100): ")
    for i in range(3):
        if not count_str.isdigit():
            print("输入错误, 请输入数字")
            count_str = input("请输入要生成的数量(1-100): ")
        else:
            break
    if not count_str.isdigit():
        print("输入错误, 程序退出")
        return 0
    count = int(count_str)
    if count > 100 or count <= 0:
        print("生成数量输入错误, 请输入大于0小于100的数字")
        return 0
    return count


def input_domain():
    domain_str = input("请输入域名: ")
    for _ in range(3):
        if not domain_str.count(".") > 0:
            print("输入错误, 请输入域名")
            domain_str = input("请输入域名: ")
        else:
            break
    if domain_str == "":
        print("域名输入错误, 程序退出")
        return ""
    return domain_str


def select_project():
    """
    默认会选择第一个项目, 也可以选择其他项目
    """
    # TODO: 选择项目
    pass


def start_chrome():
    # 配置Chrome选项
    chrome_options = Options()

    # 使用项目目录下的固定用户数据目录, 避免重复登录
    import os

    project_user_data_dir = os.path.join(os.getcwd(), "chrome_user_data")

    # 如果目录不存在则创建
    if not os.path.exists(project_user_data_dir):
        os.makedirs(project_user_data_dir)
        print(f"创建新的用户数据目录: {project_user_data_dir}")
        print("首次运行需要登录Google账户")
    else:
        print(f"使用现有用户数据目录: {project_user_data_dir}")
        print("如果已登录，将直接使用现有登录状态")

    chrome_options.add_argument(f"--user-data-dir={project_user_data_dir}")

    # 隐藏自动化特征, 避免提示自动化程序
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # 解决用户数据目录被占用的问题
    chrome_options.add_argument("--no-first-run")
    chrome_options.add_argument("--no-default-browser-check")
    chrome_options.add_argument("--disable-background-timer-throttling")
    chrome_options.add_argument("--disable-backgrounding-occluded-windows")
    chrome_options.add_argument("--disable-renderer-backgrounding")
    chrome_options.add_argument("--disable-features=TranslateUI")
    chrome_options.add_argument("--disable-ipc-flooding-protection")

    # 禁用沙盒模式（在某些系统上可能需要）
    chrome_options.add_argument("--no-sandbox")

    # 禁用开发者模式警告和自动化检测
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    # 创建driver实例
    driver = webdriver.Chrome(options=chrome_options)

    # 执行JavaScript来隐藏自动化特征
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )
    return driver


def generate_recaptcha(driver, domain):
    all_inputs = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input"))
    )
    # label - 获取所有input元素，选择第5个
    label_el = all_inputs[4]

    # 当前时间戳
    label = time.strftime("%Y%m%d%H%M%S")
    label_el.clear()
    label_el.send_keys(label)
    # print(f"已设置label为: {label}")

    # reCAPTCHA type, 选择v2 radio按钮
    v2_radio = all_inputs[6]
    v2_radio.click()
    # print("已选择reCAPTCHA v2")

    # 域名输入框
    domain_input = all_inputs[9]
    driver.execute_script(f"arguments[0].value = '{domain}';", domain_input)
    # print(f"已设置域名: {domain}")

    # submit
    driver.find_element(By.XPATH, "//div[@jsname='O5wsNc']").click()

    # print result
    spans = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.PzWife"))
    )
    ret = ",".join([span.text for span in spans])
    return ret


def main():
    count = input_count()
    if count == 0:
        return
    domain = input_domain()
    if domain == "":
        return
    select_project()

    print("正在启动浏览器...")
    driver = start_chrome()
    try:
        print("正在导航到reCAPTCHA管理页面...")
        driver.get("https://www.google.com/recaptcha/admin/create")
        print(f"当前页面标题: {driver.title}")
        print(f"当前URL: {driver.current_url}")

        for _ in range(count):
            ret = generate_recaptcha(driver, domain)
            print(ret)

            time.sleep(1)

            # back and regenerate
            driver.back()

        # 等待用户输入，防止程序自动退出
        input("生成完成，按回车键退出...")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
