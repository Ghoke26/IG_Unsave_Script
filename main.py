import os
import time
import selenium as sele
from dotenv import load_dotenv
from selenium.webdriver.firefox.service import Service
gecko_driver = "drivers/geckodriver.exe"
service = Service(executable_path=gecko_driver)


# load_dotenv()
# IG_USERNAME = os.getenv("IG_USERNAME")
# IG_PASSWORD = os.getenv("IG_PASSWORD")


# === DRIVER =======

try :
    driver = sele.webdriver.Firefox(service=service)
    driver.get("https://www.instagram.com")
    print("berhasil membuka instagram")
    time.sleep(5)

except Exception as e :
    print(f"error : {e} ")
    print("pastikan drivernya sudah tersimpan dengan benar")

finally :
    if "driver" in locals() :
        driver.quit()