| 'config/settings.py' | Configuratia proiectului: aplicatii instalate, middleware, baza de date, etc. |
| 'config/urls.py' | Tabelul principal de rute: 'admin/' merge la panoul de administrare, iar 'api/' este trimis de catre rutele aplicatiei 'students' |
| 'students/urls.py' | Rutele aplicatiei: leaga fiecare cale ('students/', 'students/<id>/', 'health/') de functia corespunzatoare din 'views.py' |
| 'students/views.py' | Logica aplicatiei: functiile care primesc cerere si returneaza raspunsul JSON, plus lista 'STUDENTS' |
| 'students/tests.py' | Teste automate care trimit cereri simulate si verifica codul HTTP si continutul raspunsului |

Traseul unei cereri HTTP: clientul trimite cererea, iar Django o primeste si o transforma intr-un obiect 'HttpRequest'. Cererea trece prin middleware, apoi Django foloseste fisierele de rute ('config/urls.py' si 'students/urls.py') ca sa gaseasca functia potrivita pentru URL. Functia din 'views.py' este executata si returneaza un raspuns ('JsonResponse'), care trece inapoi prin middleware si ajunge la client.
