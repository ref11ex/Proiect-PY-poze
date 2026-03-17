import cv2
#citim imaginea din directorul curent
imagine = cv2.imread("ceva.jpg")
#afisam imaginea pe ecran cu titlul Imagine
cv2.imshow("Imagine", imagine)

#facem legatura cu imaginea noastra (citim imaginea)
imagine = cv2.imread("ceva.jpg")

#convertim imaginea in gri folosind functia din cv2 - COLOR_BGR2GRAY
gri = cv2.cvtColor(imagine, cv2.COLOR_BGR2GRAY)

#afisam imaginea convertita si dam un nume figurii
cv2.imshow("Imagine convertita in gri", gri)




#importam biblioteca matplotlib
from matplotlib import pyplot as plt

#facem legatura cu imaginea noastra (citim imaginea)
imagine = cv2.imread("ceva.jpg")

#convertim imaginea in gri folosind functia din cv2 - COLOR_BGR2GRAY
gri = cv2.cvtColor(imagine, cv2.COLOR_BGR2GRAY)

#construim histograma imaginii convertite
hist = cv2.calcHist([gri], [0], None, [256], [0,256])

#plotam histograma
plt.figure('Histograma') #numele figurii
plt.title("Grayscale Histogram") #numele histogramei
plt.xlabel("Valori") #nume axa x
plt.ylabel("Pixeli") #nume axa y
plt.plot(hist) #plotarea histogramei
plt.xlim([0, 256]) #valorile axei x intre 0 si 256
plt.show() #afisam histograma

imagine = cv2.imread("ceva.jpg")

#accesam valoarea pixelului de pe randul 200 coloana 500
pixel = imagine[200, 500]




#afisam valoarea pixelului (b g r)
print(pixel)
imagine = cv2.imread("ceva.jpg", 0)
rows, cols = imagine.shape
#cream/deschidem fisierul text cu numele fisier
f = open("fisier.txt", "w")
for i in range(rows):
    for j in range(cols):
        k = imagine[i, j]
        #scriem in fisierul text valoarea fiecarui pixel
        f.write("%d\n" % k)
#inchidem conexiunea cu fisierul
f.close()



imagine = cv2.imread("ceva.jpg")

#afisam imaginea pe unul dintre cele 3 canale: 0, 1 sau 2
cv2.imshow('Imagine', imagine[:, :, 1])
imgagine = cv2.imread('ceva.jpg', 0)



#afisam numarul de linii si coloane ale imaginii
print(imgagine.shape)
imagine = cv2.imread('ceva.jpg')
scale_percent = 30 #procentul de redimensionare

width = int(imagine.shape[1] * scale_percent / 100) #setarea latimii
height = int(imagine.shape[0] * scale_percent / 100) #setarea inaltimii
dim = (width, height) #setarea dimensiunii

resized = cv2.resize(imagine, dim, interpolation = cv2.INTER_AREA) #redimensionarea imaginii

imagine_noua = cv2.imwrite('ceva_redimensionat.jpg', resized) #salvarea noii imagini

print('Dimensiune veche : ', imagine.shape) #afisarea vechii dimensiuni
print('Dimensiune noua : ', resized.shape) #afisarea noii dimensiuni

cv2.imshow('Imagine veche', imagine) #afisarea vechii imagini
cv2.imshow('Imagine redimensionata', resized) #afisarea noii imagini




import imutils

unghi = 15 #unghiul de rotire al imaginii
imagine = cv2.imread('ceva.jpg')

imagine_rotita = imutils.rotate(imagine, unghi) #rotirea imaginii deschise
imagine_noua = cv2.imwrite('ceva_rotire.jpg', imagine_rotita) #salvarea noii imagini

cv2.imshow("Imagine Rotita", imagine_rotita)



imagine = cv2.imread('ceva.jpg')
imagine[:, 100] = 255 #desenarea unei linii albe pe imagine (coloana 100)
cv2.imshow('Imagine noua', imagine)



imagine = cv2.imread('ceva.jpg')
imagine[:, 200:205] = 0 #desenarea unei linii negre pe imagine (coloanele 200 - 205)
imagine_noua = cv2.imwrite('ceva_linie.jpg', imagine) #salvam noua imagine

cv2.imshow('Imagine noua', imagine)


imagine = cv2.imread('ceva.jpg')
imagine[:100] = 255 #taierea imaginii pana la linia 100
imagine_noua = cv2.imwrite('ceva_taiat.jpg', imagine) #salvam noua imagine

cv2.imshow('Imagine noua', imagine)





imagine = cv2.imread('ceva.jpg')

imagine_opusa = cv2.bitwise_not(imagine) #inversam fiecare pixel (obtinem opusul acestuia)

imagine_noua = cv2.imwrite('ceva_opus.jpg', imagine_opusa) #salvarea noii imagini

cv2.imshow('Imagine opusa', imagine_opusa)


imagine = cv2.imread('ceva.jpg')

c_imagine = imagine.copy() #copiem imaginea

masca = imagine[:, :, 0] < 30 #setam masca pentru toti pixelii care sunt mai mici decat 30

c_imagine[masca] = [100, 0, 0] #masca rgb peste toti pixelii care sunt mai mici decat 30

imagine_noua = cv2.imwrite('ceva_masca_albastru.jpg', c_imagine) #salvarea noii imagini

cv2.imshow('Imagine RGB', c_imagine)





import numpy as np
import cv2

imagine = cv2.imread('ceva.jpg')
# redimensionarea imaginii initiale
imagine = cv2.resize(imagine, (0, 0), None, .25, .25)

#filtru gri pe imagine
grey = cv2.cvtColor(imagine, cv2.COLOR_BGR2GRAY)

#punerea filtrului gri pe toate cele 3 canalele
grey_3_channel = cv2.cvtColor(grey, cv2.COLOR_GRAY2BGR)

#concatenarea imaginii initiale cu cea gri pe verticala
imagine_verticala = np.vstack((imagine, grey_3_channel))

#concatenarea imaginii initiale cu cea gri pe orizontala
imagine_orizontala = np.hstack((imagine, grey_3_channel))

imagine_noua1 = cv2.imwrite('ceva_verticala.jpg', imagine_verticala) #salvarea noii imagini1
imagine_noua2 = cv2.imwrite('ceva_orizontala.jpg', imagine_orizontala) #salvarea noii imagini2

cv2.imshow('Imagine initiala', imagine) #afisam imaginea initiala
cv2.imshow('Imagine concatenata pe verticala', imagine_verticala)
cv2.imshow('Imagine concatenata pe orizontala', imagine_orizontala)





imagine = cv2.imread('ceva.jpg')
#initializam de unde pornim desenarea
start = (800, 400)

#initializam unde se termina desenarea
stop = (1100, 600)

#initializam culoarea dreptunghiului
culoare = (0, 0, 255)

#initializam grosimea dreptunghiului
grosime = 3

#desenam dreptunghiul pe imagine
imagine_noua = cv2.rectangle(imagine, start, stop, culoare, grosime)

cv2.imwrite('ceva_dreptunghi.jpg', imagine_noua) #salvarea noii imagini2

cv2.imshow('Imagine cu dreptunghi', imagine_noua)



imagine = cv2.imread('ceva.jpg')
#initializam de unde pornim desenarea
centrul_cercului = (950, 500)

#initializam unde se termina desenarea
raza = 100

#initializam culoarea cercului
culoare = (0, 0, 255)

#initializam grosimea cercului
grosime = 2

#desenam cercul pe imagine
imagine_noua = cv2.circle(imagine, centrul_cercului, raza, culoare, grosime)

cv2.imwrite('ceva_cerc.jpg', imagine_noua) #salvarea noii imagini

cv2.imshow('Imagine cu cerc', imagine_noua)




imagine = cv2.imread('ceva.jpg')
#initializam de unde pornim desenarea
centrul_cercului = (950, 500)

#initializam unde se termina desenarea
raza = 100

#initializam culoarea cercului
culoare = (0, 0, 0)

#initializam grosimea cercului
grosime = -1

#desenam cercul pe imagine
imagine_noua = cv2.circle(imagine, centrul_cercului, raza, culoare, grosime)

cv2.imwrite('ceva_cerc_plin.jpg', imagine_noua) #salvarea noii imagini

cv2.imshow('Imagine cu cerc plin', imagine_noua)
