# Crypto ETL & AWS Cloud Integrator

System automatyzujący proces pobierania danych o kryptowalutach, ich transformacji oraz archiwizacji w chmurze AWS S3 wraz z modułem powiadomień mailowych.

## Funkcjonalność
* **Pobieranie danych**: Integracja z API CoinGecko w celu uzyskania kursów Bitcoin, Ethereum i Solana.
* **Przetwarzanie danych**: Konwersja cen na PLN, dodawanie znaczników czasowych i formatowanie tabelaryczne przy użyciu biblioteki Pandas.
* **Przechowywanie**: Generowanie raportów CSV i automatyczny upload do kontenera AWS S3 przy użyciu Boto3.
* **Monitorowanie**: System alertów wysyłający wiadomości e-mail w przypadku spadku ceny aktywów poniżej zdefiniowanego progu.

## Wymagania techniczne
* Python 3.x
* Biblioteki: `pandas`, `boto3`, `requests`, `python-dotenv`
* Aktywne konto AWS z dostępem do usługi S3
* Skonfigurowane hasło aplikacji dla konta e-mail (SMTP)

## Instalacja i uruchomienie
1. Zainstaluj biblioteki: `pip install pandas boto3 requests python-dotenv`
2. Skonfiguruj plik `.env` (użyj `.env.example` jako wzoru).
3. Uruchom program: `python main.py`
