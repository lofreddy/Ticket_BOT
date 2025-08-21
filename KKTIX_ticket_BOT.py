from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

start_time = time.time()
# === ✅ 可設定參數 ===
target_price = "TWD$880"             # 要搶的票價
target_amount = 2                    # 張數
allocation_button_text = "下一步"     # 或 "電腦選位"
event_url = "https://kktix.com/events/a5e2d7a/registrations/new"    #搶票網址

# === ✅ Chrome 使用你平常登入的帳號 ===
options = Options()
options.add_argument(r"--user-data-dir=C:\Users\lofre\AppData\Local\Google\Chrome\User Data")
options.add_argument("--profile-directory=Default")
options.add_experimental_option("detach", True)

# === ✅ 設定 ChromeDriver 路徑 ===
service = Service(r"C:\Users\lofre\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get(event_url)

print("🚦 開啟活動頁，等待票券開賣...")

# === ✅ 等待票券開賣（出現 .fa-plus）===
while True:
    try:
        plus_icons = driver.find_elements(By.CLASS_NAME, "fa-plus")
        if plus_icons:
            print("🎉 發現加號圖示，票已開賣！")
            break
    except:
        pass
    print("⏳ 尚未開賣，刷新中...")
    time.sleep(1)
    driver.refresh()

# === ✅ 搜尋票種區塊，精準比對名稱與價格 ===
ticket_units = driver.find_elements(By.CLASS_NAME, "ticket-unit")
found = False

for unit in ticket_units:
    try:
        name = unit.find_element(By.CLASS_NAME, "ticket-name").text
        price = unit.find_element(By.CLASS_NAME, "ticket-price").text
        if "全票" in name and target_price in price:
            print(f"🎯 找到票種：{name.strip()} / {price.strip()}")
            plus_btn = unit.find_element(By.CLASS_NAME, "plus")
            for _ in range(target_amount):
                plus_btn.click()
                time.sleep(0.1)
            found = True
            break
    except:
        continue

if not found:
    print("⚠️ 找不到指定票種（或售完），請手動點選")
else:
    # === ✅ 勾選同意條款 ===
    try:
        checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
        driver.execute_script("arguments[0].click();", checkbox)
        print("✅ 勾選同意條款")
    except:
        print("⚠️ 找不到條款勾選框，請手動操作")

    # === ✅ 等待並點擊電腦配位 ===
    try:
        for i in range(10):  
            buttons = driver.find_elements(By.XPATH, "//button[span[contains(text(), '下一步')]]")  #記得要改
            if buttons:
                if buttons[0].is_enabled():
                    buttons[0].click()
                    print("✅ 點擊「下一步」成功")
                    break
                else:
                    print("⏳ 按鈕出現但尚未啟用，等待中...")
            time.sleep(0.5)
        else:
            print("⚠️ 找到「下一步」按鈕但無法點擊，請手動操作")
    except Exception as e:
        print(f"❌ 找不到配位按鈕，錯誤：{e}")

# === ✅ 完成階段提示 ===
end_time = time.time()
duration = end_time - start_time
print(f"⏱ 搶票流程完成，共花費 {duration:.2f} 秒")



