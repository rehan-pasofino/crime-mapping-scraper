
from bs4 import BeautifulSoup
import pandas as pd
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common import action_chains, keys
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import gc


print ('Enter output file name: ')
fileName=input()

def getAllData():
    data=list()
    browser=webdriver.Chrome()
    browser.maximize_window()
    browser.get('https://www.crimemapping.com/')
    
    
    browser.find_element('xpath','//*[@id="divPoliticalBoundaries"]/span/span/span/span').click()
    time.sleep(3)

    #Getting list of states
    states=list()
    for element in browser.find_element('id','cbPoliticalBoundaries_listbox').find_elements('class name','k-item'):
        if element.text.strip():
            states.append(element.text)

    print (len(states),' states found. Getting data for each one by one.')

    #Getting list of agencies per state
    count=0
    for state in states[:10]:
        count+=1
        print (count)
        browser.get('https://www.crimemapping.com/')
        statesAgenciesList=list()

        inp=browser.find_element('name','cbPoliticalBoundaries_input')
        inp.clear()
        inp.send_keys(state)
        time.sleep(2)
        browser.find_element('id','cbPoliticalBoundaries_listbox').find_element('class name','k-item').click()
        time.sleep(5)

        browser.find_element('xpath','//*[@id="divEnabledAgencies"]/span/span/span/span').click()
        time.sleep(4)

        for element in browser.find_elements('id','cbAgencies_listbox')[-1].find_elements('tag name','li'):
            agencies=list()
            agencies.append(state)
            agencies.append(element.text)
            statesAgenciesList.append(agencies)
            del agencies
        agencyCount=0
        
        # Getting data for each agency
        for stateAgency in statesAgenciesList:
            while(1):
                try:
                    if agencyCount>0:
                        browser.get('https://www.crimemapping.com/')
                        inp=browser.find_element('name','cbPoliticalBoundaries_input')
                        inp.clear()
                        inp.send_keys(stateAgency[0])
                        time.sleep(2)
                        browser.find_element('id','cbPoliticalBoundaries_listbox').find_element('class name','k-item').click()
                        time.sleep(5)
                    agencyCount+=1

                    inp=browser.find_element('name','cbAgencies_input')
                    inp.click()
                    inp.clear()
                    inp.send_keys(stateAgency[1])
                    time.sleep(2)
                    browser.find_elements('id','cbAgencies_listbox')[-1].find_element('tag name','li').click()
                    time.sleep(1)
                    break
                except:
                    temp='none'

            browser.find_element('xpath','//*[@id="nearAgency"]/a').click()
            time.sleep(15)

            #Click on display reports tab
            browser.find_element('id','displayReports').click()
            time.sleep(15)

            #Getting data from displayed report
            while(1):
                soup=BeautifulSoup(browser.page_source,'lxml')
                if soup.find('div',{'class':'k-grid-content'}):
                    rows=soup.find('div',{'class':'k-grid-content'}).find_all('tr',{'role':'row'})

                    for row in rows:
                        cells=row.find_all('td')
                        d=list()
                        d.append(stateAgency[0])
                        d.append (cells[2].get_text().strip())
                        d.append (cells[3].get_text().strip())
                        d.append (cells[4].get_text().strip())
                        d.append (cells[5].get_text().strip())
                        d.append (cells[6].get_text().strip())
                        data.append (d)
                        del d
                        
                    #Handling pagination
                    nextLink=browser.find_element('xpath','//*[@title="Go to the next page"]')
                    if 'disabled' in nextLink.get_attribute('class'):
                        break
                    else:
                        nextLink.click()
                        time.sleep(8)
                else:
                    break
    browser.quit()

    return data



crimeMappingData=getAllData()
print (len(crimeMappingData),' results found.')



#Create output file

df=pd.DataFrame(crimeMappingData,columns=['State','Description','Incident #','Location','Agency','Date'])
df.to_excel(str(fileName)+'.xlsx', sheet_name='sheet1',index=False)
print (str(fileName)+'.xlsx created successfully.')

gc.collect()

