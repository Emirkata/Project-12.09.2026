
import streamlit as st

# Настройки на страницата
st.set_page_config(
    page_title="Your Game Hub",
    page_icon="🎮",
    layout="wide"
)

# Дизайн с CSS
st.markdown("""
<style>
.stApp {
    background-color: #f5f6f8;
}

.navbar {
    background-color: #168bd2;
    padding: 18px;
    color: white;
    font-size: 19px;
    font-weight: bold;
    margin-bottom: 30px;
}

h1 {
    text-align: center;
    color: #435568;
}

.game-title {
    text-align: center;
    color: #435568;
    font-size: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Навигационна лента
st.markdown("""
<div class="navbar">
🎮 &nbsp; Your Game Hub
&nbsp;&nbsp;&nbsp; | &nbsp; Search game
&nbsp;&nbsp;&nbsp; | &nbsp; Your collection
&nbsp;&nbsp;&nbsp; | &nbsp; What do you want to play today?
</div>
""", unsafe_allow_html=True)

# Заглавие
st.title("Your list of games")

st.write(" ")

# Поле за търсене
search = st.text_input(
    "",
    placeholder="Pick up a game from your collection"
)

# Масиви с информация за игрите

# Масиви с информация за игрите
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

# Извеждане на игрите
st.write(" ")

cols = st.columns(5)

for i in range(len(games)):

    # Проверка за търсене
    if search.lower() in games[i].lower():

        with cols[i % 5]:

            # Карта на играта
            with st.container(border=True):

                st.markdown(
                    f"<p class='game-title'>{games[i]}</p>",
                    unsafe_allow_html=True
                )

                # Картинка
                st.image(images[i], use_container_width=True)

                # Жанр
                st.write("Genre:", genres[i])

                # Бутон
                if st.button(
                    "Check out",
                    key=f"game_{i}",
                    use_container_width=True
                ):
                    st.success(
                        "You selected " + games[i]
                    )

# for започва цикъл.
# i е променлива, която приема стойности от 0 до 4.
# len(games) преброява колко игри има в масива.
# range() създава поредица от индекси.
# Цикълът ще се изпълни 5 пъти.
