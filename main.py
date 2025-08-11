import os
import time
import selenium as sele
from dotenv import load_dotenv
from selenium.webdriver.firefox.service import Service

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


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
    
    # membuka firefox menunggu element
    username_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
        )
    
    #send_teks_username
    username_input.send_keys(IG_USERNAME)

    #send_teks_password
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys(IG_PASSWORD)

    # tombol Login
    login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()


    # =======================================
    #         MULAI LOGIKA 
    # =======================================

    #Mencari tombol profile

    
    # Ini adalah selector terbaik dan paling sederhana untuk kode Anda.
    profile_link_xpath = "//span[text()='Profil']"
    
    # Tunggu tombol Profile muncul lalu klik
    profile_button = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, profile_link_xpath))
    )
    profile_button.click()

    # =============================
    # saved
    saved_tab_xpath = "//a[contains(@href, '/saved/')]"
    saved_tab = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, saved_tab_xpath))
    )

    saved_tab.click()


    # all postingan 

    all_posts_xpath = "//span[text()='Semua postingan']"
    all_Post = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, all_posts_xpath))
    )

    all_Post.click()

    

    # unsave postingan 

    post_link_xpath = "//a[contains(@href, '/p/')]"
    
    # 2. Selector untuk ikon bookmark di DALAM pop-up
    remove_bookmark_xpath = "//*[local-name()='svg' and (@aria-label='Remove' or @aria-label='Hapus')]"
    
    # 3. Selector untuk tombol 'Close' (X) di DALAM pop-up
    close_button_xpath = "//title[text()='Tutup']"

    unsave_count = 0
    consecutive_scroll_failures = 0
    while True :
        try :
            
            post_to_open = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, current_post_xpath))
            )

            driver.execute_script("arguments[0].click();", post_to_open)

            #klik unsave

            bookmark_to_unsave = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, remove_bookmark_xpath))
            )
            bookmark_to_unsave.click()
            unsave_count += 1
            time.sleep(1)

            #exit-up ditutup
            driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
            consecutive_scroll_failures = 0
            time.sleep(2)
        except Exception :
            consecutive_scroll_failures += 1

            if consecutive_scroll_failures > 3:
                print("\nTidak ada postingan baru yang ditemukan setelah beberapa kali scroll. Proses selesai.")
                break # Hentikan loop 'while True'
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

            time.sleep(5)
            
 


except Exception as e :
    print(f"error : {e} ")

print(f"Proses selesai Total postingan yang di unsave : {unsave_count}")
