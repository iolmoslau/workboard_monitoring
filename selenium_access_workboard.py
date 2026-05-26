from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
from webdriver_manager.chrome import ChromeDriverManager

def chrome_setup(headless = True):
    # Set up ChromeDriver (or use Firefox, Edge, etc.)
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless")  # Run headless if you don't want a browser window


    chrome_service = Service(ChromeDriverManager().install())
    # Automatically download and install the correct ChromeDriver
    driver = webdriver.Chrome(service=chrome_service,options=chrome_options)

    return driver

def atrieve_login(driver):


    login_url = "https://bc35.atrieveerp.com/authenticationservice-Burnaby/Account/Login?ReturnUrl=%2Fauthenticationservice-Burnaby%2Fconnect%2Fauthorize%2Fcallback%3Fclient_id%3Ddotnetportalclient%26redirect_uri%3Dhttps%253A%252F%252Fbc35.atrieveerp.com%252Fburnaby%252Fpublic%252FExternalLogin.aspx%26response_type%3Dcode%2520id_token%26scope%3Dopenid%2520profile%2520offline_access%26state%3DNjM4NjUwMzAyNDY4MDk1ODcwMTc1NzQ1MTQ3OA%253D%253D%26responseMode%3Dfragment%26nonce%3DNjM4NjUwMzAyNDY4MDk1ODcwMTc1NzQ1MTQ3OA%253D%253D"

    driver.get(login_url)

    username_input = driver.find_element(By.NAME, 'Username') 
    password_input = driver.find_element(By.NAME, 'Password')  

    username_input.send_keys('E22438')  
    password_input.send_keys('Jan1996')  

    password_input.send_keys(Keys.RETURN)

    return

def access_workboard(driver):


    workboard_url = "https://bc35.atrieveerp.com/burnaby/servlet/Broker?env=ads&template=ads.JobShop1.xml"

    driver.get(workboard_url)
    
    return

def get_jobs(driver):

    table_body = driver.find_element('css selector', 'tbody')

    words = table_body.text.split()



    

    
    return words

def check_jobs(jobs):
    
    wanted_subjects = ['Science','Math','L.S.S.','Math-Calculus']



