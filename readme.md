##Основныешаги

1.**СоздатьвиртуальноеокружениеиустановитьDjango**
Рекомендуетсяработатьвизолированнойсреде:
```bash
python-mvenvvenv
sourcevenv/bin/activate#дляLinux/Mac
venv\Scripts\activate#дляWindows
pipinstalldjango
```

2.**СоздатьDjango-проект**
Используйтекоманду,окоторойговорилосьвтесте:
```bash
django-adminstartprojectmyproject
```
Перейдитевпапкупроекта:
```bash
cdmyproject
```

3.**Создатьприложение**
ВDjangoфункциональностьразбиваетсянаприложения.Создадим,например,приложение`main`:
```bash
pythonmanage.pystartappmain
```

4.**Подключитьприложениевнастройках**
Вфайле`myproject/settings.py`добавьте`'main'`всписок`INSTALLED_APPS`:
```python
INSTALLED_APPS=[
'django.contrib.admin',
...,
'main',
]
```

5.**Написатьview-функции**
Вфайле`main/views.py`создайтетрифункции(например,дляглавнойстраницы,страницы«Осебе»истраницы«Контакты»):
```python
fromdjango.httpimportHttpResponse

defindex(request):
returnHttpResponse("Привет,этоглавнаястраница!")

defabout(request):
returnHttpResponse("Страницаобомне.")

defcontact(request):
returnHttpResponse("Контакты:example@mail.ru")
```

6.**НастроитьURL-маршруты**
Сначаласоздайтефайл`urls.py`внутрипапки`main`ипропишитевнёммаршруты,связанныесвашимиview:
```python
fromdjango.urlsimportpath
from.importviews

urlpatterns=[
path('',views.index,name='index'),
path('about/',views.about,name='about'),
path('contact/',views.contact,name='contact'),
]
```
Затемподключитеэтимаршрутывголовномфайле`myproject/urls.py`:
```python
fromdjango.contribimportadmin
fromdjango.urlsimportpath,include

urlpatterns=[
path('admin/',admin.site.urls),
path('',include('main.urls')),#всемаршрутыизприложенияmainбудутдоступныбезпрефикса
]
```

7.**Запуститьсерверипроверить**
```bash
pythonmanage.pyrunserver
```
Откройтевбраузере`http://127.0.0.1:8000/`,затемперейдитена`.../about/`и`.../contact/`.Выдолжныувидетьсоответствующиесообщения.

8.**Оформитькодпоправилам**
-Соблюдайтеотступы(4пробела),пустыестрокимеждуфункциями,именапеременныхвнижнемрегистресподчёркиваниями.
-Убедитесь,чтофайлы`views.py`и`urls.py`содержаттольконужныйкод.

