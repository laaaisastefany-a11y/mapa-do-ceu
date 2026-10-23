from skyfield.api import load, wgs84
import matplotlib.pyplot as plt
import numpy as np
import datetime as dt

planetas = load('de421.bsp')
terra = planetas['earth']

astros = {
    'Lua': planetas['moon'],
    'Venus': planetas['venus'],
    'Marte': planetas['mars barycenter'],
    'Jupiter': planetas['jupiter barycenter'],
    'Saturno': planetas['saturn barycenter'],
}

cores = {
    'Lua': 'silver',
    'Venus': 'gold',
    'Marte': 'red',
    'Jupiter': 'orange',
    'Saturno': 'goldenrod',
}

observador = terra + wgs84.latlon(-13.6, -42.9)
ts = load.timescale()
agora = ts.now()

# Horário local formatado, pra mostrar no título
horario_atual = dt.datetime.now().strftime("%H:%M")

visiveis = []

for nome, astro in astros.items():
    posicao = observador.at(agora).observe(astro).apparent()
    altitude, azimute, distancia = posicao.altaz()

    if altitude.degrees > 0:
        visiveis.append((nome, altitude.degrees, azimute.degrees))
        print(f"{nome} está visível! altitude={altitude}")
    else:
        print(f"{nome} não está visível.")

fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
ax.set_theta_zero_location('N')
ax.set_theta_direction(-1)
ax.set_rlim(90, 0)

for nome, alt, az in visiveis:
    az_rad = np.radians(az)
    ax.plot(az_rad, alt, 'o', markersize=10, color=cores.get(nome))
    ax.text(az_rad, alt, nome, fontsize=9)

plt.title(f"Mapa do Céu - {horario_atual}")
plt.show()