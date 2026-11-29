# CareerAI - Sistem AI per Analizimin e CV-ve dhe Perputhjen me Vendet e Punes

## Pershkrimi i Projektit

CareerAI eshte nje platforme e bazuar ne Inteligjencen Artificiale (AI), e krijuar per te analizuar CV-te e kandidateve dhe per t'i perputhur ato automatikisht me vendet e lira te punes.

Kandidatet mund te krijojne llogari, te plotesojne profilin e tyre profesional dhe te ngarkojne CV-ne. Kompanite mund te regjistrohen, te krijojne pozita te reja pune dhe te percaktojne aftesite e kerkuara per secilen pozite.

Sistemi analizon dokumentet e ngarkuara, identifikon aftesite e kandidateve, i krahason ato me kerkesat e vendeve te punes, llogarit perqindjen e perputhjes dhe i dergon automatikisht CV-te te kompanite perkatese.

## Qellimi i Projektit

Qellimi kryesor i CareerAI eshte te lehtesoje procesin e rekrutimit duke perdorur teknologjite e Inteligjences Artificiale per te automatizuar analizimin e CV-ve dhe identifikimin e kandidateve te pershtatshem per pozitat e punes.

## Funksionalitetet Kryesore

### Funksionalitetet per Kandidatet

- Regjistrimi dhe kyçja ne platforme.
- Krijimi dhe menaxhimi i profilit profesional.
- Ngarkimi i CV-ve ne formatet e mbeshtetura.
- Analizimi automatik i dokumenteve.
- Identifikimi automatik i aftesive profesionale.
- Perputhja automatike me pozitat aktive te punes.
- Llogaritja e perqindjes se perputhjes.
- Shikimi i perputhjeve dhe informacioneve per dergesat e CV-ve.

### Funksionalitetet per Kompanite

- Regjistrimi dhe kyçja e kompanive.
- Krijimi dhe menaxhimi i profilit te kompanise.
- Publikimi i vendeve te lira te punes.
- Percaktimi i aftesive te kerkuara per secilen pozite.
- Pranimi automatik i CV-ve te kandidateve qe perputhen me kerkesat.

### Sistemi Automatik i Perputhjes

- Nxjerrja e tekstit nga CV-te e ngarkuara.
- Identifikimi i aftesive te kandidateve.
- Krahasimi i aftesive me kerkesat e pozites.
- Llogaritja e perqindjes se perputhjes.
- Identifikimi i perputhjeve te plota dhe te pjesshme.
- Dergimi automatik i CV-ve te kompanite perkatese.
- Parandalimi i dergesave te perseritura te se njejtes CV per te njejten pozite.

### Integrimi me Email

- Integrimi me Brevo API.
- Dergimi automatik i email-eve te kompanite.
- Bashkengjitja e CV-se ne email.
- Ruajtja e statusit te dergesave ne sistem.

## Teknologjite e Perdorura

| Teknologjia | Perdorimi |
|---|---|
| Python | Gjuha kryesore programuese |
| Django | Zhvillimi i backend-it |
| PostgreSQL | Menaxhimi i bazes se te dhenave |
| HTML5 | Struktura e faqeve |
| CSS3 | Dizajnimi i nderfaqes |
| JavaScript | Interaktiviteti ne frontend |
| NLP | Perpunimi i tekstit dhe identifikimi i aftesive |
| PDF dhe DOCX Processing | Nxjerrja e tekstit nga CV-te |
| Brevo API | Dergimi automatik i email-eve |
| Git dhe GitHub | Menaxhimi i kodit dhe versioneve |

## Si Funksionon Sistemi

1. Kandidati krijon llogari dhe ngarkon CV-ne.
2. Sistemi nxjerr tekstin nga dokumenti.
3. Identifikohen aftesite dhe informacionet profesionale te kandidatit.
4. Aftesite krahasohen me kerkesat e pozitave aktive.
5. Sistemi llogarit perqindjen e perputhjes per secilen pozite.
6. CV-ja i dergohet automatikisht kompanise kur ekziston perputhje e aftesive.
7. Kompania pranon email-in me CV-ne e bashkengjitur.
8. Informacionet per perputhjen dhe dergesen ruhen ne bazen e te dhenave.

## Struktura e Projektit

```text
CareerAI/
|
|-- accounts/
|   |-- models.py
|   |-- views.py
|   |-- urls.py
|   |-- email_service.py
|
|-- config/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|
|-- templates/
|
|-- media/
|
|-- .env
|-- .gitignore
|-- manage.py
|-- README.md
```

## Instalimi dhe Ekzekutimi

### 1. Klonimi i Projektit

```bash
git clone https://github.com/bleonabytyci/sistem-AI-per-CV-dhe-Aplikime-per-Pune.git
```

### 2. Hyrja ne Folderin e Projektit

```bash
cd sistem-AI-per-CV-dhe-Aplikime-per-Pune
```

### 3. Krijimi i Ambientit Virtual

```bash
python -m venv venv
```

### 4. Aktivizimi i Ambientit Virtual

Per Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Konfigurimi i Variablave te Mjedisit

Krijoni nje fajll `.env` ne folderin kryesor dhe vendosni konfigurimet e nevojshme:

```env
DJANGO_SECRET_KEY=your-secret-key
BREVO_API_KEY=your-brevo-api-key
BREVO_SENDER_EMAIL=your-sender-email
BREVO_SENDER_NAME=CareerAI
```

Konfiguroni gjithashtu lidhjen me bazen e te dhenave PostgreSQL sipas konfigurimit te projektit.

### 6. Instalimi i Migrimeve

```bash
python manage.py migrate
```

### 7. Nisja e Serverit

```bash
python manage.py runserver
```

Platforma hapet ne shfletues permes adreses:

```text
http://127.0.0.1:8000/
```

## Siguria e Sistemit

- Variablat e ndjeshme ruhen ne fajllin `.env`.
- Fajlli `.env` perjashtohet nga Git.
- CV-te e ngarkuara perjashtohen nga Git.
- Te dhenat konfidenciale nuk duhet te publikohen ne repository.

## Statusi i Projektit

CareerAI eshte projekt akademik ne fazen e zhvillimit dhe testimit. Funksionalitetet kryesore, duke perfshire regjistrimin e perdoruesve, menaxhimin e kompanive, analizimin e CV-ve, identifikimin e aftesive, perputhjen automatike dhe dergimin e CV-ve permes email-it, jane implementuar dhe testuar lokalisht.

## Autorja

**Bleona Bytyci**

GitHub: https://github.com/bleonabytyci

---

**CareerAI - Duke i lidhur kandidatet me mundesite e duhura te punes.**