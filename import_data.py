import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
import pickle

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

# Lista kolumn do konwersji
cols_to_fix = ['Siad', 'Bencz', 'Ciąg', 'Total', 'Wiek', 'Waga']

for col in cols_to_fix:
    df[col] = pd.to_numeric(df[col].astype(str).str.replace(',', '.'), errors='coerce')

# Jeśli wartość w boju > 600 lub Total > 1500, dzielimy przez 10
def fix_decimal_error(val, threshold):
    if val > threshold:
        return val / 10
    return val
df['Siad'] = df['Siad'].apply(lambda x: fix_decimal_error(x, 600))
df['Bencz'] = df['Bencz'].apply(lambda x: fix_decimal_error(x, 600))
df['Ciąg'] = df['Ciąg'].apply(lambda x: fix_decimal_error(x, 600))
df['Total'] = df['Total'].apply(lambda x: fix_decimal_error(x, 1500))
df['Waga'] = df['Waga'].apply(lambda x: fix_decimal_error(x, 250))

print(df)

with open('zawodnicy.pkl', 'wb') as f:
    pickle.dump(df, f)
print("Dane zapisane pomyślnie!")