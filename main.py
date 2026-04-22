import os
from dotenv import load_dotenv

load_dotenv()

import requests
import smtplib
from email.message import EmailMessage
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def crypto_etl():
    print("Pobieram dane...")
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {'vs_currency': 'usd', 'ids': 'bitcoin,ethereum,solana', 'order': 'market_cap_desc'}
    data = requests.get(url, params=params).json()
    df = pd.DataFrame(data)

    print("Transformuję...")
    df = df[['id', 'symbol', 'current_price']]
    df['price_pln'] = (df['current_price'] * 4.0).round(2)
    df['updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    nazwa_pliku = "crypto_report.csv"
    df.to_csv(nazwa_pliku, index=False)
    print(f"Zapisano lokalnie jako {nazwa_pliku}")

    wyslij_do_s3(nazwa_pliku)

def wyslij_do_s3(plik):
    print(f"Wysłam {plik} do AWS...")
    try:
        s3 = boto3.client(
            's3',
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY'),
            aws_secret_access_key=os.getenv('AWS_SECRET_KEY')
        )
        s3.upload_file(plik, os.getenv('BUCKET_NAME'), plik)
        print("--- BRAWO! Plik jest już w chmurze AWS! ---")
    except Exception as e:
        print(f"Błąd AWS: {e}")

if __name__ == "__main__":
    crypto_etl()
    wyslij_do_s3("crypto_report.csv")
    
    import boto3

def wyslij_do_s3(nazwa_pliku):
    print(f"Wysyłam {nazwa_pliku} do AWS S3...")
    try:
        s3 = boto3.client(
            's3',
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY'),
            aws_secret_access_key=os.getenv('AWS_SECRET_KEY')
        )
        s3.upload_file(nazwa_pliku, os.getenv('BUCKET_NAME'), nazwa_pliku)
        print("--- SUKCES! Plik jest w chmurze! ---")
    except Exception as e:
        print(f"Błąd wysyłki: {e}")

        import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

def wyslij_email(symbol, cena):
    msg = EmailMessage()
    msg.set_content(f"ALERM KRYPTO! {symbol} spadł poniżej Twojego progu! Aktualna cena: {cena} USD.")
    msg['Subject'] = f"ALERT: OKAZJA NA {symbol}!"
    msg['From'] = os.getenv('EMAIL_SENDER')
    msg['To'] = os.getenv('EMAIL_RECEIVER')

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(os.getenv('EMAIL_SENDER'), os.getenv('EMAIL_PASSWORD'))
            smtp.send_message(msg)
            print("--- E-MAIL WYSŁANY POMYŚLNIE! ---")
    except Exception as e:
        print(f"Błąd wysyłki maila: {e}")

def sprawdz_ceny_i_powiadom(df):
    PROG_BTC = 65000.00 
    
    btc_row = df[df['symbol'] == 'btc']
    if not btc_row.empty:
        aktualna_cena = btc_row.iloc[0]['current_price']
        
        print(f"Sprawdzam cenę BTC: {aktualna_cena}...")
        if aktualna_cena < PROG_BTC:
            wyslij_email("Bitcoin", aktualna_cena)
        else:
            print("Cena stabilna, nie wysyłam maila.")