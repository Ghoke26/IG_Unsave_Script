import os
import time
import selenium as sele
from dotenv import load_dotenv
from selenium.webdriver.firefox.service import Service

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


gecko_driver = "drivers/geckodriver.exe"
service = Service(executable_path=gecko_driver)

#password & username
load_dotenv()
IG_USERNAME = os.getenv("IG_USERNAME")
IG_PASSWORD = os.getenv("IG_PASSWORD")


# === DRIVER =======

try :
    driver = sele.webdriver.Firefox(service=service)
    driver.get("https://www.instagram.com")
    print("berhasil membuka instagram")
    
    # membuka firefox menunggu element
    print("Mencari kolom username ....")
    username_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
        )
    
    #send_teks_username
    username_input.send_keys(IG_USERNAME)
    print("behasil inputusername")

    #send_teks_password
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys(IG_PASSWORD)
    print("password berhasil diisi")

    # tombol Login
    login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()

    print("Tombol sudah di klik, menunggu halaman utama....")

    time.sleep(10)
    print("Login berhasil")


except Exception as e :
    print(f"error : {e} ")
    print("jaringan mu mungkin bermasalah")

