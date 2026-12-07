import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Ustawienia strony Streamlit
st.set_page_config(page_title="Świąteczna Kraina", page_icon="❄️", layout="centered")

st.title("᎐ Świąteczny Generator Obrazków")
st.write("Spersonalizuj swój świąteczny obrazek z Mikołajem i reniferem!")

# 1. Panel boczny z kontrolkami wejściowymi
st.sidebar.header("Ustawienia obrazka")

imie = st.sidebar.text_input("Wpisz swoje imię:", value="Hubert")
liczba_platkow = st.sidebar.slider("Liczba płatków śniegu:", min_value=0, max_value=100, value=25)
kolor_tla = st.sidebar.color_picker("Wybierz kolor nieba:", value="#1A1A3A")
kolor_mikolaja = st.sidebar.color_picker("Wybierz kolor stroju Mikołaja:", value="#FF0000")
kolor_renifera = st.sidebar.color_picker("Wybierz kolor renifera:", value="#8B4513")

# 2. Generowanie rysunku Matplotlib
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(-10, 10)
ax.set_ylim(-2, 12)
ax.set_aspect('equal')
ax.axis('off')  # Ukrycie osi

# Tło nieba wybrane przez uűytkownika
ax.set_facecolor(kolor_tla)
fig.patch.set_facecolor(kolor_tla)

# Śnieżne podłože
snieg = patches.Rectangle((-10, -2), 20, 3, color='#f0f8ff', zorder=1)
ax.add_patch(snieg)

# MIKOŁAJ
# Czerwony strój (brzuch/ciało) - użycje wybranego koloru
tulow = patches.Ellipse((-3, 2.5), 3, 4, color=kolor_mikolaja, zorder=2)
ax.add_patch(tulow)

# Pas
pas = patches.Rectangle((-4.3, 2.2), 2.6, 0.5, color='black', zorder=3)
ax.add_patch(pas)
klamra = patches.Rectangle((-3.3, 2.1), 0.6, 0.7, color='gold', zorder=4)
ax.add_patch(klamra)

# Głowa
glowa = patches.Circle((-3, 5), 1, color='#ffd1b3', zorder=2)
ax.add_patch(glowa)

# Broda
broda = patches.Polygon([(-4, 4.8), (-3, 3), (-2, 4.8)], color='white', zorder=3)
ax.add_patch(broda)

# Oczy i nos
oko_l = patches.Circle((-3.4, 5.2), 0.1, color='black', zorder=4)
oko_p = patches.Circle((-2.6, 5.2), 0.1, color='black', zorder=4)
nos = patches.Circle((-3, 4.9), 0.15, color='red', zorder=4)
ax.add_patch(oko_l)
ax.add_patch(oko_p)
ax.add_patch(nos)

# Czapka - użycje wybranego koloru
czapka = patches.Polygon([(-4, 5.7), (-3, 7.5), (-2, 5.7)], color=kolor_mikolaja, zorder=3)
pompon = patches.Circle((-3, 7.6), 0.25, color='white', zorder=4)
futro = patches.Rectangle((-4.1, 5.6), 2.2, 0.3, color='white', zorder=4)
ax.add_patch(czapka)
ax.add_patch(pompon)
ax.add_patch(futro)

# Worek prezentów
worek = patches.Circle((-5, 2), 1.3, color='#8b5a2b', zorder=3)
ax.add_patch(worek)
wiązanie = patches.Circle((-4.2, 3), 0.4, color='#704214', zorder=4)
ax.add_patch(wiązanie)

# RENIFER
# Tułów - użycje wybranego koloru
tulow_r = patches.Ellipse((3, 2), 2, 1.2, color=kolor_renifera, zorder=2)
ax.add_patch(tulow_r)

# Nogi
noga1 = patches.Rectangle((2.3, 0.5), 0.2, 1.2, color=kolor_renifera, zorder=2)
noga2 = patches.Rectangle((3.5, 0.5), 0.2, 1.2, color=kolor_renifera, zorder=2)
ax.add_patch(noga1)
ax.add_patch(noga2)

# Szyja i głowa
szyja = patches.Rectangle((3.4, 2.1), 0.4, 1.4, angle=-30, color=kolor_renifera, zorder=2)
glowa_r = patches.Ellipse((4.2, 3.4), 0.8, 1.2, angle=-15, color=kolor_renifera, zorder=3)
ax.add_patch(szyja)
ax.add_patch(glowa_r)

# Czerwony nos (Rudolf)
os_x, os_y = 4.6, 3.5
nos_r = patches.Circle((os_x, os_y), 0.15, color='red', zorder=4)
ax.add_patch(nos_r)

# Rogi
rog1 = patches.Polygon([(4.1, 3.9), (3.9, 4.8), (4.2, 4.0)], color='#5c2c16', zorder=4)
rog2 = patches.Polygon([(4.3, 3.9), (4.5, 4.8), (4.4, 4.0)], color='#5c2c16', zorder=4)
ax.add_patch(rog1)
ax.add_patch(rog2)

# Dynamiczne generowanie płatków śniegu w zależności od suwaka
random.seed(42) # Stałe ziarno dla stabilności przy zmianie innych kontrolek
for _ in range(liczba_platkow):
    x_s = random.uniform(-10, 10)
    y_s = random.uniform(1.5, 11)
    ax.add_patch(patches.Circle((x_s, y_s), 0.12, color='white', zorder=1))

# 3. Wyświetlanie spersonalizowanych życzeń i rysunku w aplikacji
st.subheader(f"❄️ Wesołych Świąt, {imie}! ❄️")
st.pyplot(fig)
