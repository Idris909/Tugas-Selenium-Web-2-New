from selenium import webdriver
from selenium.webdriver.common.by import By

option = webdriver.ChromeOptions()
option.add_experimental_option('detach', True)


driver = webdriver.Chrome(options=option)
driver.maximize_window()
driver.get('https://testapp.idejongkok.com')

#input Email Address)
Email = driver.find_element(By.XPATH,"//label[@class='block text-sm font-medium text-gray-700 mb-2']").send_keys('idrismuhamad151093@gmail.com')
print(Email)

#input Password
Password = driver.find_element(By.XPATH,"//input[@id='password']").send_keys('idr!!!!!!s93')
print(Password)

#input Sign In
driver.find_element(By.XPATH, "//Sign In[contains(text(),'Sign In')]").click()

