import tkinter as tk
import math

masa = 45000     # kg del tren (es un monstruo de pesado)
vi = 30          # m/s de velocidad inicial (unos 108 km/h, va rápido)
d = 120          # metros que tengo para frenarlo antes del desastre
fric_riel = 18000 # Newtons. El riel ayuda un poco por fricción propia
ang_telarana = 25 # Grados. Spidey no jala recto, tira las redes en diagonal hacia los edificios
max_tension_hebra = 9000 # Lo que aguanta una sola telaraña antes de romperse

# Ajuste con cinemática clásica: vf^2 = vi^2 + 2*a*d. Como vf es 0, despejo la aceleración
# Ojo: pongo el signo negativo porque está frenando (desaceleración)
acele = -(vi**2) / (2 * d)

# Segunda Ley de Newton pura: F = m * a. Uso abs() porque me interesa la magnitud de la fuerza para los cables
f_neta = masa * abs(acele)

# Por dinámica, la Fuerza Neta es = Fuerza de Spidey (horizontal) + Fricción. 
# Entonces, la fuerza horizontal que realmente debe hacer Spider-Man es:
f_h = f_neta - fric_riel

# Como las redes están inclinadas 25°, la tensión real en diagonal es mayor. 
# Despejando del triángulo de fuerzas: F_horizontal = Tensión * cos(ángulo)
t_total = f_h / math.cos(math.radians(ang_telarana)) # ¡No olvidar pasar el ángulo a radianes o revienta Tkinter!

# ¿Cuántos hilos necesita lanzar? Divido la tensión total entre lo que aguanta cada uno.
# Uso math.ceil para redondear hacia arriba. Si da 14.2, necesito 15 o se rompen.
hebras = math.ceil(t_total / max_tension_hebra)

root = tk.Tk()
root.title("Spider-Man Physics: Cinematic Edition")
root.geometry("1450x950")
root.config(bg="#1A1A2E")

cv = tk.Canvas(
    root,
    width=1450,
    height=950,
    bg="#1A1A2E",
    highlightthickness=0
)
cv.pack()

# Colores para que parezca cómic / película
C_VIVID_RED = "#E63946"
C_DEEP_BLUE = "#1D3557"
C_SKY_BLUE = "#A8DADC"
C_GOLD = "#F1FAEE"
C_TRAIN = "#457B9D"
C_WEB = "#F8F9FA"

def dibujar_ambiente():

    # Un truco flojo pero efectivo: hacer un degradado en el cielo usando líneas horizontales que cambian de color
    for i in range(600):
        color = "#%02x%02x%02x" % (
            int(26 + i * 0.1),
            int(26 + i * 0.05),
            int(46 + i * 0.02)
        )
        cv.create_line(0, i, 1450, i, fill=color)

    # Matriz de edificios al fondo (X, Altura, Color oscuro)
    edificios = [
        (80, 420, "#0F172A"),
        (320, 580, "#1E293B"),
        (600, 480, "#0F172A"),
        (950, 650, "#1E293B"),
        (1200, 480, "#0F172A")
    ]

    for x, h, col in edificios:
        cv.create_rectangle(
            x, 850-h, # Calculo el techo restándole la altura al nivel del suelo (850)
            x+210, 850,
            fill=col,
            outline="#334155"
        )

        # Ventanas aleatorias: si la suma de sus coordenadas es múltiplo de 3, la "enciendo"
        for vx in range(x+30, x+170, 50):
            for vy in range(850-h+40, 800, 70):
                color_v = "#FDE047" if (vx + vy) % 3 == 0 else "#1E293B"
                cv.create_rectangle(vx, vy, vx+30, vy+45, fill=color_v, outline="")

    # El suelo oscuro
    cv.create_rectangle(0, 820, 1450, 950, fill="#020617", outline="")

    # Los tablones de las vías (durmientes) espaciados cada 60 píxeles
    for i in range(0, 1450, 60):
        cv.create_rectangle(i, 830, i+30, 850, fill="#334155", outline="")

    # Riel izquierdo y derecho del metro
    cv.create_line(0, 825, 1450, 825, fill="#94A3B8", width=4)
    cv.create_line(0, 855, 1450, 855, fill="#94A3B8", width=4)

dibujar_ambiente()

cv.create_rectangle(30, 20, 1430, 225, fill="#0F172A", outline="")
cv.create_rectangle(25, 15, 1425, 220, fill="white", outline=C_VIVID_RED, width=3)

cv.create_text(
    725, 50,
    text="ANÁLISIS DE TENSIÓN: PROTOCOLO DE DETENCIÓN",
    font=("Impact", 26),
    fill=C_DEEP_BLUE
)

planteamiento = (
    "SITUACIÓN: El tren de la línea 2 ha perdido los frenos. "
    "Spider-Man debe aplicar una fuerza de oposición utilizando "
    "sus telarañas para evitar un accidente.\n\n"
    "DATOS DEL SISTEMA:\n"
    "Masa del tren: 45,000 kg | Velocidad inicial: 30 m/s | "
    "Distancia de frenado: 120 m | Fricción: 18,000 N\n\n"
    "ESPECIFICACIONES:\n"
    "Ángulo de anclaje: 25° | Resistencia máxima por hebra: 9,000 N"
)

cv.create_text(
    725, 140,
    text=planteamiento,
    font=("Arial", 12, "bold"),
    fill="#334155",
    width=1300,
    justify="center"
)

def info_box(x, titulo, contenido, color_accent):
    # Una pequeña sombra negra desplazada 5 píxeles para dar efecto 3D flotante
    cv.create_rectangle(x+5, 255, x+325, 445, fill="#0F172A", outline="")
    # Contenedor blanco
    cv.create_rectangle(x, 250, x+320, 440, fill="white", outline=color_accent, width=2)
    # Pestaña del título
    cv.create_rectangle(x, 250, x+320, 290, fill=color_accent, outline="")
    
    cv.create_text(x+160, 270, text=titulo, font=("Arial", 11, "bold"), fill="white")
    # Los cálculos reales formateados en strings interactivos
    cv.create_text(x+160, 365, text=contenido, font=("Consolas", 12, "bold"), fill=C_DEEP_BLUE, justify="center")

# Despliego los bloques calculados dinámicamente arriba en horizontal cambiando las 'x'
info_box(45, "I. ACELERACIÓN", f"a = -v² / 2d\n\n-30² / 240\n\n{acele:.2f} m/s²", C_TRAIN)
info_box(395, "II. FUERZA NETA", f"Fn = m · |a|\n\n45,000 × 3.75\n\n{f_neta:,.0f} N", C_TRAIN)
info_box(745, "III. TENSIÓN TOTAL", f"T = (Fn - Ff) / cosθ\n\n{f_h:,.0f} / 0.90\n\n{t_total:,.0f} N", C_TRAIN)

# El recuadro del resultado final (este va en rojo de alerta)
cv.create_rectangle(1095, 255, 1405, 445, fill="#450A0A", outline="")
cv.create_rectangle(1090, 250, 1400, 440, fill="white", outline=C_VIVID_RED, width=4)
cv.create_text(1245, 290, text="HEBRAS MÍNIMAS", font=("Arial", 12, "bold"), fill=C_VIVID_RED)
cv.create_text(1245, 365, text=f"{hebras}", font=("Impact", 60), fill=C_VIVID_RED)

sx = 420
sy = 700

def draw_vivid_spidey(x, y):
    # Sombra del personaje en el piso
    cv.create_oval(x-75, y+165, x+75, y+190, fill="#020617", outline="")

    # Piernas abiertas haciendo fuerza (líneas súper anchas para simular grosor)
    cv.create_line(x, y+40, x-70, y+190, fill="#0B2545", width=18, capstyle="round")
    cv.create_line(x, y+40, x+70, y+190, fill="#0B2545", width=18, capstyle="round")

    # Botas rojas
    cv.create_oval(x-92, y+178, x-48, y+205, fill=C_VIVID_RED, outline="")
    cv.create_oval(x+48, y+178, x+92, y+205, fill=C_VIVID_RED, outline="")

    # Torso (un óvalo estirado)
    cv.create_oval(x-45, y-25, x+45, y+95, fill=C_VIVID_RED, outline="#780000", width=3)
    # Un arco más oscuro encima para darle sombra y volumen a la musculatura
    cv.create_arc(x-40, y-18, x+40, y+88, start=180, extent=180, fill="#B91C1C", outline="")

    # El logo de la araña (un pequeño óvalo central y líneas cruzadas para las patas)
    cv.create_oval(x-5, y+20, x+5, y+40, fill="black", outline="")
    for i in [-1, 1]:
        cv.create_line(x, y+25, x+14*i, y+15, fill="black", width=2)
        cv.create_line(x, y+30, x+14*i, y+45, fill="black", width=2)

    # Brazos estirados horizontalmente soportando la tensión
    cv.create_line(x-15, y+5, x-170, y-65, fill=C_VIVID_RED, width=14, capstyle="round")
    cv.create_line(x+15, y+5, x+170, y-65, fill=C_VIVID_RED, width=14, capstyle="round")
    cv.create_oval(x-178, y-75, x-158, y-55, fill=C_VIVID_RED, outline="")
    cv.create_oval(x+158, y-75, x+178, y-55, fill=C_VIVID_RED, outline="")

    # Máscara y los ojos blancos con borde negro angular clásico de los cómics
    cv.create_oval(x-32, y-95, x+32, y-20, fill=C_VIVID_RED, outline="#780000", width=3)
    cv.create_polygon(x-22, y-68, x-6, y-73, x-8, y-42, fill="white", outline="black", width=2)
    cv.create_polygon(x+22, y-68, x+6, y-73, x+8, y-42, fill="white", outline="black", width=2)

draw_vivid_spidey(sx, sy)

tx = 1000  # Posición inicial del tren en el eje X
ty = 660

train_parts = [] # Lista vacía para guardar las partes del tren y poder moverlas juntas en la animación

# Chasis del tren (un polígono para hacerle la punta aerodinámica del metro moderno)
body = cv.create_polygon(
    tx, ty, tx+400, ty, tx+400, ty+160, tx, ty+160, tx-120, ty+80,
    fill=C_TRAIN, outline="white", width=2
)
train_parts.append(body)

# Ventanas de pasajeros
for i in range(4):
    v = cv.create_rectangle(tx+45+i*90, ty+35, tx+115+i*90, ty+80, fill="#CAF0F8", outline=C_DEEP_BLUE, width=2)
    train_parts.append(v)

# Franja estética roja del vagón
stripe = cv.create_rectangle(tx-85, ty+110, tx+400, ty+120, fill=C_VIVID_RED, outline="")
train_parts.append(stripe)

# El faro delantero brillante
light = cv.create_oval(tx-105, ty+70, tx-75, ty+100, fill="#FFFF00", outline="#EAB308", width=2)
train_parts.append(light)

# Las ruedas oscuras abajo
for i in range(4):
    rueda = cv.create_oval(tx+20+i*95, ty+145, tx+70+i*95, ty+195, fill="#111827", outline="#6B7280", width=2)
    train_parts.append(rueda)
telas = []

# Dibujo tantas líneas de telaraña como arrojó el cálculo matemático ('hebras')
for i in range(hebras):
    # Con este offset evito que todas las líneas se encimen rígidamente;
    # hace que se abran un poco en abanico al llegar al tren, se ve más realista
    offset = (i - hebras/2) * 6

    t = cv.create_line(
        sx+170, sy-60,       # Salen desde la mano derecha de Spider-Man
        tx-100, ty+80+offset, # Se anclan al frente del tren con su respectivo desfase
        fill=C_WEB,
        width=2
    )
    telas.append(t)

vel = 22.0 # Velocidad inicial en píxeles/frame para el renderizado animado

def animar():
    global vel, tx

    if vel > 0.1: # Mientras siga en movimiento...
        tx -= vel # Desplazo el tren hacia la izquierda (hacia Spidey)

        # Muevo cada maldita pieza que guardé en la lista del tren al mismo tiempo
        for p in train_parts:
            cv.move(p, -vel, 0)

        # Re-calculo las coordenadas de las telarañas. Como el tren avanza, las telarañas deben encogerse en vivo
        for i, t in enumerate(telas):
            offset = (i - hebras/2) * 6
            cv.coords(
                t,
                sx+170, sy-60,       # La mano se queda quieta
                tx-100, ty+80+offset  # El anclaje del tren se actualiza con la nueva 'tx'
            )

        # Multiplico la velocidad por un factor decimal menor a 1. 
        # Esto simula una pérdida de energía realista (frenado suave en lugar de un parón seco)
        vel *= 0.982

        # Llama a esta misma función de nuevo en 20 milisegundos (un bucle infinito controlado)
        root.after(20, animar)
    else:
        # Si la velocidad cae a cero, muestro el cartel de victoria de que salvamos el vagón
        cv.create_rectangle(525, 500, 925, 600, fill=C_DEEP_BLUE, outline=C_SKY_BLUE, width=3)
        cv.create_text(725, 550, text="ESTADO: DETENIDO", font=("Impact", 24), fill=C_SKY_BLUE)

# Arrancar la animación al abrir el programa
animar()
root.mainloop()