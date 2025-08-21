from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# === ✅ 自訂參數 ===
event_url = "https://tixcraft.com/ticket/area/25_xalive/19055"
target_areas = ["狂歡人生站區", "綠214區", "紅219區"]
ticket_amount = "2"  # 要搶幾張票（字串："1"～"4"）
user_data_path = r"C:\\Users\\lofre\\AppData\\Local\\Google\\Chrome\\User Data"
chrome_profile = "Default"
chromedriver_path = r"C:\\Users\\lofre\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"

# === ✅ 啟動 Chrome（保留登入狀態 & 開啟後不自動關閉） ===
options = Options()
options.add_argument(f"--user-data-dir={user_data_path}")
options.add_argument(f"--profile-directory={chrome_profile}")
options.add_experimental_option("detach", True)
service = Service(chromedriver_path)
driver = webdriver.Chrome(service=service, options=options)
driver.get(event_url)

print("🚦 開啟拓元選位頁面，等待可搶區域...")

# === ✅ 等待可搶區域並自動點擊 ===
found = False
while not found:
    try:
        area_links = driver.find_elements(By.XPATH, "//ul[contains(@class,'area-list')]//a")
        for link in area_links:
            text = link.text.strip()
            for keyword in target_areas:
                if keyword in text and "剩餘" in text:
                    print(f"🎯 搶到區域：{text} ➜ 點擊")
                    link.click()
                    found = True
                    break
            if found:
                break
    except Exception as e:
        print(f"⚠️ 錯誤：{e}")

    if not found:
        print("🔄 無可搶票區域，刷新中...")
        time.sleep(1)
        driver.refresh()

# === ✅ 自動選張數 + 勾條款 + 等驗證碼輸入後自動按下『確認張數』 ===
print("⏳ 等待進入選票頁面...")
while True:
    try:
        select_element = Select(driver.find_element(By.ID, "TicketForm_ticketPrice_04"))
        select_element.select_by_value(ticket_amount)
        print(f"✅ 已自動選擇 {ticket_amount} 張票")
        break
    except:
        time.sleep(0.5)

# ✅ 勾選條款
try:
    checkbox = driver.find_element(By.NAME, "TicketForm[agree]")
    if not checkbox.is_selected():
        driver.execute_script("arguments[0].click();", checkbox)
    print("✅ 已勾選同意條款")
except Exception as e:
    print(f"❌ 勾選條款失敗：{e}")

# ✅ 等待你輸入驗證碼後，自動按下「確認張數」
print("🕵️‍♀️ 等待你輸入驗證碼...（每秒偵測一次）")
while True:
    try:
        input_box = driver.find_element(By.ID, "TicketForm_verifyCode")
        if len(input_box.get_attribute("value")) == 4:
            confirm_btn = driver.find_element(By.XPATH, "//input[@value='確認張數']")
            if confirm_btn.is_enabled():
                confirm_btn.click()
                print("🚀 已自動點擊『確認張數』！請完成後續流程")
                break
    except:
        pass
    time.sleep(1)
