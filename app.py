import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random

st.title("🎅 Święty Mikołaj")

# Elementy interaktywne aplikacji
imie = st.text_input("Podaj swoje imię")

liczba_platkow = st.slider(
    "Liczba płatków śniegu", 0, 300, 150
)

kolor_tla = st.color_picker(
    "Wybierz kolor tła", "#191970"
)

# Funkcja rysująca Mikołaja
def rysuj_mikolaja(liczba_platkow, kolor_tla):

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_facecolor(kolor_tla)

    # Kolory
    czerwony = "red"
    bialy = "white"
    czarny = "black"
    skora = "peachpuff"

    # Funkcja rysująca koło
    def kolo(x, y, r, kolor):
        ax.add_patch(Circle((x, y), r, color=kolor))

    # Płatki śniegu
    for i in range(liczba_platkow):
        x = random.uniform(0, 10)
        y = random.uniform(0, 10)

        if i % 2 == 0:
            kolo(x, y, 0.035, bialy)
        else:
            kolo(x, y, 0.015, bialy)

    # Śnieg na ziemi
    ax.add_patch(Rectangle((0, 0), 10, 1.2, color=bialy))

    # Worek prezentów
    ax.add_patch(Ellipse((7, 3.5), 2.8, 4, color="saddlebrown"))

    # Buty Mikołaja
    ax.add_patch(Rectangle((3.5, 1), 1.3, 0.8, color=czarny))
    ax.add_patch(Rectangle((5.2, 1), 1.3, 0.8, color=czarny))

    # Czerwony strój
    ax.add_patch(Ellipse((5, 3.5), 3.8, 4.5, color=czerwony))

    # Ręce
    kolo(3.1, 3.8, 0.7, czerwony)
    kolo(6.9, 3.8, 0.7, czerwony)
    kolo(2.8, 3.3, 0.4, bialy)
    kolo(7.2, 3.3, 0.4, bialy)

    # Pasek i klamra
    ax.add_patch(Rectangle((3.3, 2.9), 3.4, 0.5, color=czarny))
    ax.add_patch(Rectangle((4.6, 2.85), 0.8, 0.6, color="gold"))
    ax.add_patch(Rectangle((4.8, 3), 0.4, 0.3, color=czarny))

    # Głowa
    kolo(5, 6, 1.3, skora)

    # Broda
    ax.add_patch(Ellipse((5, 5.3), 2.4, 1.9, color=bialy))

    # Oczy
    kolo(4.5, 6.3, 0.12, czarny)
    kolo(5.5, 6.3, 0.12, czarny)

    # Nos i policzki
    kolo(5, 5.9, 0.23, "salmon")
    kolo(4.1, 5.9, 0.18, "pink")
    kolo(5.9, 5.9, 0.18, "pink")

    # Czapka Mikołaja
    ax.add_patch(Polygon(
        [(3.6, 6.8), (6.4, 6.8), (5.5, 8.8)],
        color=czerwony
    ))

    # Białe obszycie i pompon
    ax.add_patch(Rectangle((3.5, 6.7), 3, 0.4, color=bialy))
    kolo(5.5, 8.8, 0.35, bialy)

    # Guziki
    for y in [2, 3.8, 4.2]:
        kolo(5, y, 0.12, bialy)

    # Świąteczny napis
    ax.text(
        5, 9.5, "Wesołych Świąt!",
        color="gold", fontsize=22,
        ha="center", fontweight="bold"
    )

    # Ustawienia końcowe
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    return fig

# Spersonalizowane życzenia
if imie:
    st.success(f"Wesołych Świąt, {imie}! Dużo zdrowia, szczęścia i prezentów! 🎁")
else:
    st.success("Wesołych Świąt! 🎄")

# Wyświetlenie rysunku
fig = rysuj_mikolaja(liczba_platkow, kolor_tla)
st.pyplot(fig)
plt.close(fig)
