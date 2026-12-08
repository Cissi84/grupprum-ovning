# Grupprum – övningsrepo

Övningsrepo för **Agil testautomatiserare, v.50 – Git i agila team** (IT-Högskolan).

Repot hör till grupprumstjänsten som vi har använt som exempel i kursen. Här övar du flödet som nästan alla utvecklingsteam använder: **fork → gren → commit → pull request → granskning → merge**.

> Allt i repot är påhittat. Skriv aldrig riktiga personuppgifter, lösenord eller nycklar här – repot är publikt.

## Uppgiften

Lägg till **en egen fil** med två eller tre testfall för grupprumstjänsten:

```
testfall/<ditt-github-namn>.md
```

Kopiera formatet från [`testfall/exempel.md`](testfall/exempel.md). Varje testfall börjar med `TC` och ett nummer:

```
TC1: En bokning på fyra timmar godkänns.
TC2: En bokning på fyra timmar och en minut nekas.
```

Ändra **bara i din egen fil**. Då krockar ingen med någon annan.

Steg-för-steg-instruktionen finns på Teams.

## Så går det till

1. **Forka** repot (knappen *Fork* uppe till höger). Då får du en egen kopia på ditt konto.
2. Skapa en **gren** i din fork, t.ex. `testfall-ditt-namn`.
3. Lägg till din fil och gör en **commit**.
4. Öppna en **pull request** till det här repot och fyll i mallen.
5. Läraren **granskar** och slår ihop. Svara på kommentarer med nya commits på samma gren – pull requesten uppdateras av sig själv.

## Pipelinen

Varje pull request kontrolleras automatiskt av GitHub Actions (fliken *Checks*):

- `tests/test_bokning.py` – automatiserade tester för bokningsregeln
- `tests/test_testfall_filer.py` – kontrollerar att varje fil i `testfall/` har minst två testfall i rätt format

Kör testerna själv (valfritt, kräver Python):

Mac och Linux:

```
python3 -m pip install -r requirements.txt
python3 -m pytest -q
```

Windows (Git Bash, PowerShell eller kommandotolken) – skriv `python` i stället för `python3`:

```
python -m pip install -r requirements.txt
python -m pytest -q
```

Fungerar inte `python` på Windows? Prova `py` i stället, t.ex. `py -m pytest -q`.

## Överenskommelser i repot

- `main` är skyddad: allt går via pull request, pipelinen ska vara grön och läraren godkänner.
- Pull requests slås ihop med *Squash and merge*.
- Testdata är syntetisk. Inga hemligheter, inga personuppgifter.
