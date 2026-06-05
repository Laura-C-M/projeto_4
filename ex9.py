'''
import cv2
import numpy as np

#carrega a imagem
img = cv2.imread("mm.png")

if img is None:
    print("Erro:Não foi possível carregar a imagem. Verifique o caminho do ficheiro.")
else: 
    #converte a imagem para a escala de cinza
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #aplica um limiar para binarizar a imagem
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    #remove o ruido com operaçoes morfologicas(abertura)
    kernel = np.ones ((3,3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations= 2)

    #encontra a area de fundo(sure background)
    sure_bg = cv2.dilate(opening, kernel, iterations= 3)

    #encontra a area de primeiro plano(sure foreground)
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)

    #encontra a regiao desconhecida
    sure_fg = np.uint(sure_fg)
    unknown = cv2.subtract(sure_bg, sure_fg)

    #marca os marcadores
    ret, markers = cv2.connectedComponents(sure_fg)
    #adiciona 1 a todos os marcadores para que o fundo não seja 0, mas 1
    markers = markers + 1
    #marca a região desconhecida com 0
    markers[unknown == 255] = 0

    #aplica o algoritmo watershed
    markers = cv2.watershed(img, markers)
    img[markers == -1] = [0,0, 255]#marca as fronteiras com vermelho

    cv2.namedWindow("Segmentacao Watershed", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Segmentacao Watershed", 800, 600)
    cv2.imshow("Segmentacao Watershed", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows
    '''
import cv2
import numpy as np
 
#carrega a imagem
img = cv2.imread("mm.png")
 
if img is None:
    print("Erro: Não foi possível carregar a imagem.")
else:
    # converte a imagem para a escala de cinza
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
    # aplica um limiar para binarizar a imagem    f
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
 
    #remove o ruido com operaçoes morfologicas( abertura)
    kernel = np.ones((3,3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations = 2)
 
    # Encontra a área de fundo (sure background)
    sure_bg = cv2.dilate(opening, kernel, iterations = 3)
 
    # Encontra a área de primeiro plano (sure foreground)
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
 
     # Encontra a região desconhecida
    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(sure_bg, sure_fg)
 
    # Marca os marcadores
    ret, markers = cv2.connectedComponents(sure_fg)
    # Adiciona 1 a todos os marcadores para que o fundo não seja 0, mas 1
    markers = markers + 1
    # Marca a região desconhecida com 0
    markers[unknown == 255] = 0
 
    # Aplica o algoritmo Watershed
    markers = cv2.watershed(img, markers)
    img[markers == -1] = [0, 0, 255] # Marca as fronteiras com vermelho
 
    cv2.namedWindow("Segmentacao Watershed", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Segmentacao Watershed", 800, 600)
    cv2.imshow("Segmentacao Watershed", img)
 
    cv2.waitKey(0)
    cv2.destroyAllWindows()