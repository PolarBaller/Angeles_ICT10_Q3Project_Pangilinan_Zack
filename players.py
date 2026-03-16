from pyscript import document  

players = [
"Ayson, K.",
"Basilio, B.",
"Basilio, S",
"Becker, Y.",
"Buñag, E.",
"Castro, S.",
"Capati, M",
"Chua, J.",
"Crisostomo, A.",
"David, V.",
"Dizon, S.",
"Dumandan, M.",
"Ferrer, S.",
"Galang, G.",
"Garcia, A.",
"Gorospe, K.",
"Joson, M.",
"Marcelo, C.",
"Manaloto, Z.",
"Muyrong, A.",
"Pangilinan, Z",
"Panlaqui, M",
"Pare, T.",
"Ponio, M.",
"Sunga, Q.",
"Sze, D.",
"Wijangco, P.",
"Yabut, T."
]


def show_players(event):

    player_list = document.getElementById("players")
    player_list.innerHTML = ""

    for player in players:
        li = document.createElement("li")
        li.innerText = player
        player_list.appendChild(li)

    document.getElementById("count").innerText = str(len(players))
