from selenium import webdriver
from bs4 import BeautifulSoup
import re
import time
from selenium.webdriver.chrome.options import Options
import os,time

chrome_options = Options()
chrome_options.add_argument("--disable-gpu")
#ublock=os.path.abspath("ublock")
#chrome_options.add_argument(f"--load-extention={ublock}")
chrome_options.add_argument("--lang=en-US")
driver = webdriver.Chrome(options=chrome_options)

def get_ips(driver):
    driver.get("https://www.shodan.io/search?query=%22220%22++%22230+Login+successful.%22")
    time.sleep(3)  # wait for page to load
    # 4️⃣ Get the rendered page source
    html = driver.page_source

    # 5️⃣ Parse HTML with BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")

    # 6️⃣ Find all <a> tags with the target class
    links = soup.find_all("a", class_="title text-dark")

    # 7️⃣ Extract IPs using regex
    ip_pattern = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
    for link in links:
        match = re.search(ip_pattern, link.text)
        if match:
            with open("ips.txt","a") as f:
                f.write(match.group()+"\n")
                
get_ips(driver)

driver.quit()