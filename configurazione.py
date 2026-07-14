listasku=[]
import selenium
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import traceback
import time
opzioni=Options()
#opzioni.add_argument('headless')
#opzioni.add_argument('window-size=1920,1080')
opzioni.add_argument('start-maximized')
browser=webdriver.Chrome(options=opzioni)
with open('listasku.csv','r') as file:
 for riga in file:
  listasku.append(riga.strip())  