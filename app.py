import json
import os
import streamlit as st

st.set_page_config(
    page_title="NEXUS | Game Hub",
    page_icon="🎮",
    layout="wide"
)

# LUXURY GAMING DESIGN
st.markdown("""
<style>

/* Черен фон */
.stApp {
    background: radial-gradient(
        circle at top,
        #191923 0%,
        #09090d 45%,
        #030305 100%
    );
    color: white;
}

/* Скриване на Streamlit менюта */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Основен контейнер */
.block-container {
    padding-top: 1rem;
    max-width: 1500px;
}

/* Навигация */
.navbar {
    background: linear-gradient(90deg, #101018, #20202c);
    border: 1px solid #343443;
    border-radius: 15px;
    padding: 20px;
    color: white;
    font-size: 19px;
    font-weight: bold;
    box-shadow: 0 0 25px #7b2cff22;
    margin-bottom: 45px;
}

/* Главно заглавие */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 900;
    letter-spacing: 5px;
    color: white;
    text-shadow: 0 0 15px #8b5cf6,
                 0 0 35px #6d28d9;
    animation: glow 3s infinite alternate;
}

.subtitle {
    text-align: center;
    color: #9999aa;
    letter-spacing: 3px;
    margin-bottom: 40px;
}

/* Анимация на заглавието */
@keyframes glow {
    from {
        text-shadow: 0 0 10px #7c3aed;
    }
    to {
        text-shadow: 0 0 25px #a855f7,
                     0 0 50px #7c3aed;
    }
}

/* Карти */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #191923, #0d0d13);
    border: 1px solid #39394b;
    border-radius: 18px;
    padding: 12px;
    box-shadow: 0 5px 20px #000000aa;
    transition: all 0.35s ease;
}

/* Ефект при посочване */
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-9px) scale(1.02);
    border-color: #a855f7;
    box-shadow: 0 0 25px #9333ea66;
}

/* Имена на игрите */
.game-title {
    color: white;
    text-align: center;
    font-size: 19px;
    font-weight: bold;
    min-height: 48px;
    text-shadow: 0 0 10px #9333ea55;
}

/* Снимки */
div[data-testid="stImage"] img {
    border-radius: 12px;
    border: 1px solid #44445a;
    transition: 0.4s;
}

div[data-testid="stImage"] img:hover {
    transform: scale(1.04);
    box-shadow: 0 0 20px #9333ea;
}

/* Бутони */
.stButton button {
    background: linear-gradient(90deg, #6d28d9, #9333ea);
    color: white;
    border: 1px solid #a855f7;
    border-radius: 10px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #9333ea, #c084fc);
    color: white;
    box-shadow: 0 0 20px #9333ea99;
    transform: scale(1.04);
}

/* Търсачка */
.stTextInput input {
    background-color: #15151f;
    color: white;
    border: 1px solid #7040a5;
    border-radius: 12px;
    padding: 14px;
}

.stTextInput input:focus {
    border-color: #c084fc;
    box-shadow: 0 0 15px #9333ea66;
}

/* Разделител */
hr {
    border-color: #393044;
}

</style>
""", unsafe_allow_html=True)


# НАВИГАЦИЯ
st.markdown("""
<div class="navbar">
🎮 &nbsp; NEXUS GAMING
&nbsp;&nbsp; | &nbsp; EXPLORE
&nbsp;&nbsp; | &nbsp; MY COLLECTION
&nbsp;&nbsp; | &nbsp; DISCOVER
</div>
""", unsafe_allow_html=True)


# ЗАГЛАВИЕ
st.markdown("""
<div class="main-title">
NEXUS GAME HUB
</div>

<div class="subtitle">
YOUR ULTIMATE GAMING COLLECTION
</div>
""", unsafe_allow_html=True)


# МАСИВИ С ИГРИ
games = [
    "SOMA",
    "Quake III Arena",
    "Baldur's Gate",
    "DOOM (2016)",
    "Borderlands",
    "Fallout 2",
    "Baldur's Gate II",
    "Outlast",
    "Wolfenstein",
    "Alien: Isolation",
    "Minecraft",
    "GTA V"
]

genres = [
    "Horror",
    "Action",
    "RPG",
    "Action",
    "Shooter",
    "RPG",
    "RPG",
    "Horror",
    "Action",
    "Horror",
    "Adventure",
    "Action"
]

images = [
    "images/soma.jpg",
    "images/quake.jpg",
    "images/baldursgate.jpg",
    "images/doom.jpg",
    "images/borderlands.jpg",
    "images/fallout.jpg",
    "images/baldursgate2.jpg",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR780ghrRjZhyHtJ4oPB4clTr-Q3WSdpDm4f96awTK3Kw&s=10",
    "images/wolfenstein.jpg",
    "images/alien.jpg",
    "https://store-images.s-microsoft.com/image/apps.17382.13510798885735219.9735d495-578c-4a4c-b892-3eb3a780b3a0.d3792486-cf98-40c0-a2c1-d6443f0e2b70",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS-a-8DVzZI07SIAn2c6GbyqjlhqapaAI-ZuNcYe7Vk4Q&s=10"
]

# Файл за запазване на любимите игри
FAVORITES_FILE = "favorites.json"

# Зареждане на любимите игри
def load_favorites():
    if os.path.exists(FAVORITES_FILE):
        with open(FAVORITES_FILE, "r") as file:
            return json.load(file)
    return []

# Запазване на любимите игри
def save_favorites(favorites):
    with open(FAVORITES_FILE, "w") as file:
        json.dump(favorites, file)

# Зареждаме любимите
if "favorites" not in st.session_state:
    st.session_state.favorites = load_favorites()


# Заглавие на любимите


# MY FAVORITES
st.markdown("## ❤️ MY FAVORITES")

if not st.session_state.favorites:
    st.info("Your favorites collection is empty ❤️")

else:
    favorite_cols = st.columns(5)

    for position, favorite_game in enumerate(
        st.session_state.favorites
    ):

        # Намираме индекса на конкретната игра
        game_index = games.index(favorite_game)

        with favorite_cols[position % 5]:

            with st.container(border=True):

                st.markdown(
                    f"<div class='game-title'>{favorite_game}</div>",
                    unsafe_allow_html=True
                )

                st.image(
                    images[game_index],
                    use_container_width=True
                )

                st.caption("✦ " + genres[game_index])

                if st.button(
                    "💔 REMOVE",
                    key=f"remove_favorite_{position}"
                ):
                    st.session_state.favorites.remove(
                        favorite_game
                    )

                    save_favorites(
                        st.session_state.favorites
                    )

                    st.rerun()

st.divider()

st.markdown("## 🎮 ALL GAMES")

# ТЪРСАЧКА
st.write("")
search = st.text_input(
    " ",
    placeholder="🔍 Search your favorite game..."
)

st.write("")

st.markdown("### ✦ YOUR GAME COLLECTION")

st.write("")


# ПОКАЗВАНЕ НА ИГРИТЕ
cols = st.columns(5)

for i in range(len(games)):

    if search.lower() in games[i].lower():

        with cols[i % 5]:

            with st.container(border=True):

                st.markdown(
                    f'<div class="game-title">{games[i]}</div>',
                    unsafe_allow_html=True
                )

                st.image(
                    images[i],
                    use_container_width=True
                )

                st.caption("✦ " + genres[i])

                
# Бутон за разглеждане
if st.button(
    "EXPLORE GAME",
    key=f"game_{i}",
    use_container_width=True
):
    st.success("🎮 You selected " + games[i])


# Бутон за любими

# Бутон за любими
if st.button(
    "❤️ ADD TO FAVORITES",
    key=f"favorite_{i}",
    use_container_width=True
):

    selected_game = games[i]

    if selected_game not in st.session_state.favorites:

        st.session_state.favorites.append(selected_game)

        save_favorites(st.session_state.favorites)

    st.rerun()
    
is_favorite = games[i] in st.session_state.favorites

if is_favorite:
    favorite_label = "❤️ ADDED TO FAVORITES"
else:
    favorite_label = "🤍 ADD TO FAVORITES"

if st.button(
    favorite_label,
    key=f"favorite_{i}",
    use_container_width=True
):
    selected_game = games[i]

    if selected_game in st.session_state.favorites:
        st.session_state.favorites.remove(selected_game)
    else:
        st.session_state.favorites.append(selected_game)

    save_favorites(st.session_state.favorites)
    st.rerun()

# ДОЛЕН ТЕКСТ
st.write("")
st.divider()

st.markdown("""
<div style="
text-align:center;
color:#777788;
padding:25px;
letter-spacing:3px;
">
NEXUS GAMING © 2026
<br><br>
POWERED BY YOUR PASSION FOR GAMES
</div>
""", unsafe_allow_html=True)
