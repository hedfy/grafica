import math
from vpython import canvas, sphere, vector, color, rate

# 1. Configurare Scenă și Fereastră WebGL
scene = canvas(
    title="Sistem Solar Interactiv 3D (Extins)",
    width=1000, height=700,
    center=vector(0, 0, 0), background=color.black
)
scene.camera.pos = vector(0, 15, 20) # Cameră plasată deasupra scenei

# 2. Creare Soare
soare = sphere(pos=vector(0, 0, 0), radius=1.8, color=color.orange, emissive=True)

# 3. Dicționar Parametri Planete: [rază, culoare, distanță, viteză_revoluție]
proprietati_planete = {
    "Mercur": [0.30, color.gray(0.6), 3.0, 0.040],
    "Venus":  [0.55, color.yellow, 4.5, 0.030],
    "Pamant": [0.60, color.blue,   6.5, 0.020],
    "Marte":  [0.45, color.red,    8.5, 0.015]
}

planete = {}
for nume, date in proprietati_planete.items():
    planete[nume] = sphere(
        pos=vector(date[2], 0, 0), radius=date[0], color=date[1],
        make_trail=True, trail_color=color.gray(0.2)
    )

# 4. Creare Lună (satelitul Pământului)
luna = sphere(pos=planete["Pamant"].pos + vector(0.8, 0, 0), radius=0.15, color=color.gray(0.8))
# 5. Variabile de control unghiular pentru orbite
unghiuri = {nume: 0 for nume in proprietati_planete.keys()}
unghi_luna = 0
viteza_luna = 0.15
raza_luna = 0.9

# 6. Bucla infinită de simulare fizică (Animație)
while True:
    rate(60)  # Menținere stabilă la 60 cadre pe secundă

    soare.rotate(angle=0.005, axis=vector(0, 1, 0))  # Rotație Soare

    # Actualizare mișcare planete
    for nume, planeta in planete.items():
        date = proprietati_planete[nume]
        raza_orbita = date[2]
        viteza = date[3]

        # Calcul unghiular nou
        unghiuri[nume] += viteza

        # Mișcare circulară trigonometrică pe planul orizontal X-Z
        planeta.pos = vector(
            math.cos(unghiuri[nume]) * raza_orbita,
            0,
            math.sin(unghiuri[nume]) * raza_orbita
        )
        planeta.rotate(angle=0.03, axis=vector(0, 1, 0))  # Rotație planetă

    # Actualizare Lună: poziție relativă în funcție de Pământ
    unghi_luna += viteza_luna
    offset_luna = vector(
        math.cos(unghi_luna) * raza_luna,
        0,
        math.sin(unghi_luna) * raza_luna
    )
    luna.pos = planete["Pamant"].pos + offset_luna  # Adăugare offset la poziția Pământului