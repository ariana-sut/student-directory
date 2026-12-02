| 'config/settings.py' | Configuratia proiectului: aplicatii instalate, middleware, baza de date, etc. |
| 'config/urls.py' | Tabelul principal de rute: 'admin/' merge la panoul de administrare, iar 'api/' este trimis de catre rutele aplicatiei 'students' |
| 'students/urls.py' | Rutele aplicatiei: leaga fiecare cale ('students/', 'students/<id>/', 'health/') de functia corespunzatoare din 'views.py' |
| 'students/views.py' | Logica aplicatiei: functiile care primesc cerere si returneaza raspunsul JSON, plus lista 'STUDENTS' |
| 'students/tests.py' | Teste automate care trimit cereri simulate si verifica codul HTTP si continutul raspunsului |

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
