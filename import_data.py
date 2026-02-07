import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

# 1. Konfiguracja dostępu
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# 2. Otwarcie arkusza
sheet = client.open("arkusz1").sheet1

# 3. Pobranie danych
data = sheet.get_all_records()
df = pd.DataFrame(data)
df = df.drop(df.columns[[7,8]], axis=1)