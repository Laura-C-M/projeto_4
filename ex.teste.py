# ARCO-ÍRIS MÁGICO COM A TUA MÃO 🎨🖐️
# Usa a webcam para detetar um objeto azul (caneta/tampa/cartão)
# e desenhar no ecrã como se fosse um pincel no ar.
# Teclas:
#   c -> limpar desenho
#   q -> sair
 
import cv2
import numpy as np
from collections import deque
 
# Abrir webcam
cap = cv2.VideoCapture(0)
 
if not cap.isOpened():
    print("Erro: não foi possível abrir a câmara.")
    exit()
 
# Canvas onde vamos desenhar
paint_window = None
 
# Guardar pontos do movimento
pts = deque(maxlen=1024)
 
# Cores para efeito arco-íris
rainbow_colors = [
    (255, 0, 0),    # Azul
    (255, 127, 0),  # Laranja
    (255, 255, 0),  # Amarelo
    (0, 255, 0),    # Verde
    (0, 0, 255),    # Vermelho
    (75, 0, 130),   # Índigo
    (148, 0, 211)   # Violeta
]
 
color_index = 0
 
print("Procura um objeto AZUL para desenhar no ar!")
print("Teclas: c = limpar | q = sair")
 
while True:
    ret, frame = cap.read()
 
    if not ret:
        break
 
    # Espelho para ficar natural
    frame = cv2.flip(frame, 1)
 
    # Criar canvas na primeira frame
    if paint_window is None:
        paint_window = np.zeros_like(frame)
 
    # Converter para HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
 
    # Intervalo de azul (ajustável)
    blue_lower = np.array([100, 150, 50])
    blue_upper = np.array([140, 255, 255])
 
    # Máscara azul
    mask = cv2.inRange(hsv, blue_lower, blue_upper)
 
    # Limpar ruído
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.erode(mask, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=2)
 
    # Encontrar contornos
    contours, _ = cv2.findContours(
        mask.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )
 
    center = None
 
    if len(contours) > 0:
        # Maior contorno
        c = max(contours, key=cv2.contourArea)
 
        # Círculo mínimo
        ((x, y), radius) = cv2.minEnclosingCircle(c)
 
        # Centro por momentos
        M = cv2.moments(c)
 
        if M["m00"] > 0:
            center = (
                int(M["m10"] / M["m00"]),
                int(M["m01"] / M["m00"])
            )
 
            # Mostrar deteção
            if radius > 10:
                cv2.circle(frame, (int(x), int(y)), int(radius), (0, 255, 255), 2)
                cv2.circle(frame, center, 5, (255, 255, 255), -1)
 
                # Guardar ponto
                pts.appendleft(center)
 
    else:
        # Se perder o objeto, separa o traço
        pts.appendleft(None)
 
    # Desenhar linhas arco-íris
    for i in range(1, len(pts)):
        if pts[i - 1] is None or pts[i] is None:
            continue
 
        thickness = int(np.sqrt(1024 / float(i + 1)) * 2)
 
        color = rainbow_colors[(i + color_index) % len(rainbow_colors)]
 
        cv2.line(
            paint_window,
            pts[i - 1],
            pts[i],
            color,
            thickness
        )
 
    color_index += 1
 
    # Misturar vídeo + desenho
    combined = cv2.add(frame, paint_window)
 
    # Texto
    cv2.putText(
        combined,
        "Magic Air Paint | Azul = pincel | C limpar | Q sair",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )
 
    # Mostrar
    cv2.imshow("🎨 Magic Air Paint", combined)
    cv2.imshow("Mascara Azul", mask)
 
    key = cv2.waitKey(1) & 0xFF
 
    # Limpar
    if key == ord("c"):
        paint_window = np.zeros_like(frame)
        pts.clear()
 
    # Sair
    elif key == ord("q"):
        break
 
# Fechar
cap.release()
cv2.destroyAllWindows()