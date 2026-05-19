from time import sleep

from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By

from decorators import logger

## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']    

@logger("articles.log")
def find_article():
    options = ChromeOptions()
    options.add_argument('--headless')
    driver = Chrome(options=options)

    try:
        driver.get('https://habr.com/ru/articles/')
        sleep(5)

        articles_list = driver.find_elements(By.CSS_SELECTOR, value='article.tm-articles-list__item')
        
        data = []
        for article in articles_list:
            date = article.find_element(By.CSS_SELECTOR, value='time').get_attribute('title')
            title = article.find_element(By.CSS_SELECTOR, value='h2.tm-title.tm-title_h2')
            link = article.find_element(By.CSS_SELECTOR, value='a.tm-title__link').get_attribute('href')
            for keyword in KEYWORDS:
                if keyword.lower() in title.text.lower():
                    data.append({
                        'date': date,
                        'title': title.text,
                        'link': link
                    })
                    break
            
        result = []
        for element in data:
            result.append(f"{element['date']} - {element['title']} - {element['link']}")
        return "\n".join(result)
    
    finally:
        driver.quit()

if __name__ == '__main__':
    print(find_article())