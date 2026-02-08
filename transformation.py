import pickle
import pandas as pd

try:
    with open('zawodnicy.pkl', 'rb') as f:
        df = pickle.load(f)
    print("Dane wczytane")
except FileNotFoundError:
    print("Błąd: Plik 'zawodnicy.pkl' nie istnieje. Uruchom najpierw pobieranie.")

class GenderPredictor:
    def __init__(self):
        self.male_exceptions = {'kuba', 'barnaba', 'kosma', 'bonawentura', 'jarema'}
        self.female_exceptions = {'beatrice', 'noemi', 'nel'}

    def get_gender(self, name):
        if not name or not isinstance(name, str):
            return 'unknown'
        
        name = name.strip().lower()
        
        if name in self.male_exceptions:
            return 'male'
        if name in self.female_exceptions:
            return 'female'
        if name.endswith('a'):
            return 'female'
        
        return 'male'
    
def calculate_dots(gender, bw, total):
    # Współczynniki dla wzoru DOTS
    coeff = {
        "male" : [-0.000001093, 0.0007391293, -0.1918759221, 24.0900756, -307.75076],
        "female" : [-0.0000010706, 0.0005158568, -0.1126655495, 13.6175032, -57.96288]
    }
    
    c = coeff['male'] if gender == 'male' else coeff['female']
    

    # Wielomian: ax^4 + bx^3 + cx^2 + dx + e
    denominator = (c[0]*bw**4 + c[1]*bw**3 + c[2]*bw**2 + c[3]*bw + c[4])
    return total * (500 / denominator)

def age_class(age):
    if age <= 16:
        return 'T16'
    if age <= 19:
        return 'T19'
    if age <= 23:
        return 'J23'
    if pd.notna(age):
        return 'Open'
    

print(df.columns)
gp = GenderPredictor()
df['Płeć'] = df['Imie Nazwisko'].str.split(' ').str[0].apply(gp.get_gender)
df['Kategoria wiekowa'] = df['Wiek'].apply(age_class)

df['DOTS'] = df.apply(lambda row: calculate_dots(row['Płeć'], row['Waga'], row['Total']), axis=1)

with pd.option_context('display.max_rows', None, 'display.max_columns', None):
    print(df)

with open('zawodnicy2.pkl', 'wb') as f:
    pickle.dump(df, f)
print("Dane zapisane pomyślnie!")
