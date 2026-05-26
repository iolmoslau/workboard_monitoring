import selenium_access_workboard as saw

driver = saw.chrome_setup(headless = True)
saw.atrieve_login(driver)
saw.access_workboard(driver)

jobs = saw.get_jobs(driver)


print('nothing')

