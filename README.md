- 'config/settings.py': configuratia proiectului: aplicatii instalate, middleware, baza de date, etc. 
- 'config/urls.py': tabelul principal de rute: 'admin/' merge la panoul de administrare, iar 'api/' este trimis de catre rutele aplicatiei 'students' 
- 'students/urls.py': rutele aplicatiei: leaga fiecare cale ('students/', 'students/<id>/', 'health/') de functia corespunzatoare din 'views.py' 
- 'students/views.py': logica aplicatiei: functiile care primesc cerere si returneaza raspunsul JSON, plus lista 'STUDENTS'
- 'students/tests.py': teste automate care trimit cereri simulate si verifica codul HTTP si continutul raspunsului

Traseul unei cereri HTTP: clientul trimite cererea, iar Django o primeste si o transforma intr-un obiect 'HttpRequest'. Cererea trece prin middleware, apoi Django foloseste fisierele de rute ('config/urls.py' si 'students/urls.py') ca sa gaseasca functia potrivita pentru URL. Functia din 'views.py' este executata si returneaza un raspuns ('JsonResponse'), care trece inapoi prin middleware si ajunge la client.


Rezultatul executarii testelor automate (`python manage.py test students`). Cele 3 teste au trecut: lista studentilor, respingerea cererii POST cu 405 si testul pentru `/api/health/` (cod 200 si JSON `{"status": "ok"}`).

```text
Found 3 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
...
----------------------------------------------------------------------
Ran 3 tests in 0.006s

OK
Destroying test database for alias 'default'...
```

GET `/api/students/`:

```text
> curl.exe -i http://127.0.0.1:8000/api/students/
HTTP/1.1 200 OK
Content-Type: application/json

{"items": [{"id": 1, "name": "Ana Popescu", "year": 3}, {"id": 2, "name": "Radu Ionescu", "year": 3}]}
```

GET `/api/students/2/`:

```text
> curl.exe -i http://127.0.0.1:8000/api/students/2/
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 2, "name": "Radu Ionescu", "year": 3}
```

GET `/api/students/999/`:

```text
> curl.exe -i http://127.0.0.1:8000/api/students/999/
HTTP/1.1 404 Not Found
Content-Type: application/json

{"detail": "Student inexistent"}
```

GET `/api/health/`:

```text
> curl.exe -i http://127.0.0.1:8000/api/health/
HTTP/1.1 200 OK
Content-Type: application/json

{"status": "ok"}
```
## E4
1. GET este metoda standard pentru citirea datelor, nu modifica nimic pe server.
2. 'HttpResponse' returneaza continut generic (text sau HTML), iar 'JsonResponse' transforma automat un dictionar Python in JSON.
3. Django ia adresa ceruta si o compara, pe rand, cu rutele definite in 'config/urls.py'.
4. Codul 404 arata ca resursa ceruta nu exista pe server. Cererea este corecta, dar studentul cu acel identificator nu a fost gasit, iar clientul poate trata cazul separat
