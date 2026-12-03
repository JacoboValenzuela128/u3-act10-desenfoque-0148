# ==============================================================================
# 0. IMPORTACIÓN DE LIBRERÍAS
# ==============================================================================
import cv2
import numpy as np
import sys

# Arath Valenzuela NC:0148

# ==============================================================================
# LECTURA DE LA IMAGEN ORIGINAL
# ==============================================================================
print("Cargando imagen original...")
img = cv2.imread('imagen-original-0148.jpg')

if img is None:
    print("Error: No se encontró 'imagen-original-0148.jpg' en la carpeta de trabajo.")
    sys.exit()

cv2.imshow('0. Imagen Original', img)
print("Presiona cualquier tecla sobre la imagen para aplicar el Filtro 1...")
cv2.waitKey(0)

# ==============================================================================
# 1. DESENFOQUE GAUSSIANO (GAUSSIAN BLUR)
# ==============================================================================
print("\n1. Aplicando Desenfoque Gaussiano...")

gauss_img = cv2.GaussianBlur(img, (15, 15), 0)

cv2.imshow('1. Desenfoque Gaussiano', gauss_img)
cv2.imwrite('1_desenfoque_gaussiano.jpg', gauss_img)
print("Guardada como '1_desenfoque_gaussiano.jpg'. Presiona una tecla...")
cv2.waitKey(0)

# ==============================================================================
# 2. CONVOLUCIÓN PERSONALIZADA (FILTER2D)
# ==============================================================================
print("\n2. Aplicando Convolución 2D...")

kernel = np.ones((9, 9), np.float32) / 81

conv_img = cv2.filter2D(img, -1, kernel)

cv2.imshow('2. Convolucion (Kernel 9x9)', conv_img)
cv2.imwrite('2_convolucion.jpg', conv_img)
print("Guardada como '2_convolucion.jpg'. Presiona una tecla...")
cv2.waitKey(0)

# ==============================================================================
# 3. DESENFOQUE DE CAJA (BOX FILTER / BLUR PROMEDIO)
# ==============================================================================
print("\n3. Aplicando Desenfoque de Caja...")

box_img = cv2.blur(img, (15, 15))

cv2.imshow('3. Desenfoque de Caja (Blur)', box_img)
cv2.imwrite('3_desenfoque_caja.jpg', box_img)
print("Guardada como '3_desenfoque_caja.jpg'. Presiona una tecla...")
cv2.waitKey(0)

# ==============================================================================
# 4. DESENFOQUE DE MEDIANA (MEDIAN BLUR)
# ==============================================================================
print("\n4. Aplicando Desenfoque de Mediana...")

median_img = cv2.medianBlur(img, 15)

cv2.imshow('4. Desenfoque de Mediana', median_img)
cv2.imwrite('4_desenfoque_mediana.jpg', median_img)
print("Guardada como '4_desenfoque_mediana.jpg'. Presiona una tecla para salir...")
cv2.waitKey(0)

# ==============================================================================
# CIERRE Y LIMPIEZA DE MEMORIA
# ==============================================================================
cv2.destroyAllWindows()
print("\n¡Práctica completada! Realizada por Arath Valenzuela NC:0148.")
print("Revisa las 4 imágenes generadas en tu carpeta.")
