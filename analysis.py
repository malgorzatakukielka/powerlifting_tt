import matplotlib.pyplot as plt
import pickle
import pandas as pd

try:
    with open('zawodnicy2.pkl', 'rb') as f:
        df = pickle.load(f)
    print("Dane wczytane")
except FileNotFoundError:
    print("Błąd: Plik 'zawodnicy2.pkl' nie istnieje. Uruchom najpierw transformację danych.")


# 1. TOP 10 DOTS
top10 = df.nlargest(10, 'DOTS').sort_values('DOTS', ascending=True)
colors = ['#ff9999' if g == 'female' else '#66b3ff' for g in top10['Płeć']]

fig1, ax1 = plt.subplots(figsize=(10, 7))
bars = ax1.barh(top10['Imie Nazwisko'], top10['DOTS'], color=colors)

for bar in bars:
    width = bar.get_width()
    ax1.text(width + 3, bar.get_y() + bar.get_height()/2, 
            f'{width:.1f}', ha='left', va='center', 
            fontweight='bold', color='black')

ax1.set_title('Ranking Top 10 Drużyny (Punkty DOTS)', fontsize=16, pad=20, fontweight='bold')
ax1.set_xlabel('Liczba punktów DOTS', fontsize=12)
ax1.set_xlim(0, max(top10['DOTS']) * 1.15) # dodajemy zapas na etykiety

from matplotlib.lines import Line2D
legend_elements = [
    Line2D([0], [0], color='#66b3ff', lw=6, label='Mężczyźni'),
    Line2D([0], [0], color='#ff9999', lw=6, label='Kobiety')
]
ax1.legend(handles=legend_elements, title="Płeć", loc='lower right')

plt.tight_layout()
fig1.savefig('ranking_dots.png', dpi=300)
plt.close(fig1)

# TOP 10 per kategoria wiekowa
import seaborn as sns

# Wybieramy kategorie, które mają co najmniej jednego zawodnika
categories = [c for c in df['Kategoria wiekowa'].unique() if isinstance(c, str)]
n_cats = len(categories)

# Tworzymy dynamiczną siatkę wykresów
fig2, axes = plt.subplots(n_cats, 1, figsize=(10, 5 * n_cats), sharex=True)
if n_cats == 1: axes = [axes] # Obsługa przypadku tylko jednej kategorii

for i, cat in enumerate(sorted(categories)):
    # Wybieramy Top 5 dla danej kategorii
    cat_data = df[df['Kategoria wiekowa'] == cat].nlargest(5, 'DOTS').sort_values('DOTS')
    
    # Wybór kolorów (te same co wcześniej)
    colors = ['#ff9999' if g == 'female' else '#66b3ff' for g in cat_data['Płeć']]
    
    ax = axes[i]
    bars = ax.barh(cat_data['Imie Nazwisko'], cat_data['DOTS'], color=colors)
    
    # Dodanie wartości
    for bar in bars:
        ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height()/2, 
                f'{bar.get_width():.1f}', va='center', fontweight='bold')
    
    ax.set_title(f'Kategoria: {cat}', loc='left', fontsize=14, fontweight='bold', color='#444444')
    ax.set_xlim(0, df['DOTS'].max() * 1.1)

plt.xlabel('Punkty DOTS')
plt.tight_layout()
fig2.savefig('ranking_wiekowy_dots.png', dpi=300)
plt.close(fig2)