# Wyszukiwanie wartosci w zbiorze danych

Projekt jest lokalna aplikacja desktopowa do wyszukiwania rekordow w syntetycznym zbiorze danych pracownikow. Program pozwala generowac dane, wybierac warunki wyszukiwania, uruchamiac rozne strategie oraz porownywac ich czas dzialania.

## Funkcje

- generowanie syntetycznych danych do pliku CSV,
- wczytywanie datasetow CSV,
- wyszukiwanie po polach: `id`, `first_name`, `last_name`, `age`, `city`, `department`, `salary`, `years_experience`, `is_manager`, `skill_level`, `join_year`,
- operatory: `==`, `!=`, `>`, `>=`, `<`, `<=`, `contains`,
- laczenie warunkow przez `AND` oraz `OR`,
- strategie wyszukiwania: liniowa, indeksowana, rownolegla,
- tabela wynikow w GUI,
- eksport wynikow do CSV,
- benchmark strategii.

## Uruchomienie gotowego programu

Gotowy plik EXE znajduje sie w glownym folderze projektu:

```text
DataSearchApp.exe
```

Mozna go uruchomic dwuklikiem albo z terminala:

```powershell
DataSearchApp.exe
```

Ikona programu jest w folderze:

```text
assets\app_icon.ico
```

To jest plik zrodlowy ikony uzywany podczas budowania programu.

## Uruchomienie z Pythona

Wymagany jest Python 3.10 lub nowszy. Program uzywa standardowej biblioteki Pythona, wiec nie wymaga instalowania dodatkowych paczek do zwyklego uruchomienia.

```powershell
python app.py
```

Mozna tez uzyc skryptu:

```powershell
run_app.bat
```

## Szybki test

```powershell
python smoke_test.py
```

Poprawny wynik powinien zawierac:

```text
Benchmark OK: True
```

## Budowanie EXE

Do budowania EXE potrzebny jest PyInstaller. Najprosciej uruchomic:

```powershell
build_exe.bat
```

Skrypt zainstaluje PyInstaller i utworzy:

```text
DataSearchApp.exe
```

## Jak uzywac aplikacji

1. Uruchom program.
2. Wpisz liczbe rekordow, np. `1000`, `100000` albo `1000000`.
3. Kliknij `Generuj/wczytaj`.
4. Ustaw warunek, np. `city == Warszawa` albo `salary > 12000`.
5. Wybierz strategie `linear`, `indexed` albo `parallel`.
6. Kliknij `Szukaj`.
7. Wyniki pojawia sie w tabeli.
8. Opcjonalnie kliknij `Benchmark`, aby porownac strategie.

## Strategie wyszukiwania

`linear` sprawdza kazdy rekord po kolei.

`indexed` buduje indeks po wybranym polu i szybciej obsluguje zapytania rownosciowe.

`parallel` dzieli dane na partycje i przeszukuje je w kilku procesach. Liczba workerow oznacza liczbe procesow roboczych. Dla duzych danych zwykle wystarczy `2`, `4` albo `8`.

## Struktura projektu

```text
data_search_repo_ready/
|-- app.py
|-- smoke_test.py
|-- run_app.bat
|-- build_exe.bat
|-- README.md
|-- requirements-build.txt
|-- assets/
|   |-- app_icon.ico
|   `-- app_icon.png
|-- data/
|-- output/
|-- DataSearchApp.exe
`-- data_search/
    |-- benchmark.py
    |-- conditions.py
    |-- desktop.py
    |-- engine.py
    |-- generator.py
    |-- loader.py
    `-- strategies.py
```