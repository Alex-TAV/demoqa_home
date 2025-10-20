<img src="https://itmo.ru//images/logo.jpg" alt="ITMO">

# Курс Automated testing

---

## Домашнее задание №6 



### Повторите алгоритм построения архитектуры:

1. **Создайте новый проект** ***demoqa_home***
   - Создаем директорию ***pages***
   - Создаем директорию ***tests***
   - Создаем директорию ***components***
   - Копируем драйвер в корень проекта
   - В корне создаем файл ***.gitignore***
   - В корне создаем файл ***readme.md***
   - В корне создаем файл ***conftest.py***
   - Команды:
     - `pip install pytest`
     - `pip install selenium`
     - `git init`
     - `pip freeze > requirements.txt`
   - В файл ***.gitignore*** вставляем:
     - `/venv`
     - `.idea`
     - `*.pytest_cache`

2. **В директории** ***tests*** **создайте файл** ***test_check_swag.py***

3. **В файле** ***conftest.py*** **создайте фикстуру, код такойже как в рабочем проекте**

4. **Реализация** ***base_page.py*** 
   - В каталоге pages создайте файл ***base_page.py***
   - В файле создайте класс `BasePage`
   - При инициализации у класса есть 2 атрибута:
     - `driver` - принимается в качестве аргумента
     - `base_url` - не принимается, установлено значение по умолчанию, *'https://www.saucedemo.com/'*.
     - Создайте метод `visit` который возвращает переход на страницу `(.get())`
   - Создайте метод `find_element`:
     - Метод принимает аргумент `locator`
     - Возвращает поиск элемента `(.find_element())`
   - Также необходимо добавить импорт `from selenium.webdriver.common.by import By`

5. **Реализация** ***swag_labs.py***
   - В каталоге pages создайте файл ***swag_labs.py***
   - В файле создайте класс `SwagLabs`
   - Класс не имеет атрибутов, конструктор не требуется
   - Наследуйте класс от класса `BasePage` (при импорте не забудьте указать путь вместе с каталогом `pages.base_page`)
   - Создайте метод `exist_icon`
   - Метод вызывает метод `find_element` родительского класса и передает в него локатор `locator='div.login_logo'`
   - Надо импортировать `from selenium.common.exceptions import NoSuchElementException`
   - Для красоты кода воспользуемся конструкцией `try except`:
```python 
        try:
            self.find_element(locator='div.login_logo')
        except NoSuchElementException:
            return False
        return True
````

6. **Реализуйте тест кейс**
    - в файле ***test_check_swag.py*** реализуйте следующий тест кейс:
        - перейти на страницу *https://www.saucedemo.com/*
        - проверить наличие **иконки**

7. **Реализуйте тест кейс**
    - в файле ***test_check_swag.py*** реализуйте следующий тест кейс:
        - перейти на страницу *https://www.saucedemo.com/*
        - проверить наличие **поля имени**

8. **Реализуйте тест кейс**
    - в файле ***test_check_swag.py*** реализуйте следующий тест кейс:
        - перейти на страницу *https://www.saucedemo.com/*
        - проверить наличие **поля пароля**
