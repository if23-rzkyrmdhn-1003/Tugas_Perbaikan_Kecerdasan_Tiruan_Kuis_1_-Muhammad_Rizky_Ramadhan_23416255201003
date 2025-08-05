import cv2
import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import filedialog

# Membuat window Tkinter (tidak perlu tampilkan window)
root = tk.Tk()
root.withdraw()

# Menampilkan dialog file untuk memilih gambar
img_path = filedialog.askopenfilename(title="Pilih gambar", filetypes=[("Image files", ".jpg;.jpeg;.png;.bmp")])

if not img_path:
    print("Tidak ada gambar yang dipilih. Program dihentikan.")
    exit()

# Membaca gambar dengan OpenCV
img = cv2.imread(img_path)

# Variabel global (digunakan nanti)
clicked = False
r = g = b = xpos = ypos = 0

# Membaca file CSV dengan pandas dan memberi nama pada setiap kolom
index = ["color", "color_name", "hex", "R", "G", "B"]
csv = pd.read_csv('colors.csv', names=index, header=None)

# Fungsi untuk menghitung jarak minimum dari semua warna dan mendapatkan warna yang paling cocok
def getColorName(R, G, B):
    minimum = 10000
    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        if(d <= minimum):
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname

# Fungsi untuk mendapatkan koordinat x,y dari double click mouse
def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked
    if event == cv2.EVENT_LBUTTONDBLCLK:  # Jika double-click mouse
        clicked = True
        xpos = x
        ypos = y
        b, g, r = img[y, x]  # Menyimpan warna di titik tersebut
        b = int(b)
        g = int(g)
        r = int(r)

# Menyeting window dan callback mouse
cv2.namedWindow('image')
cv2.setMouseCallback('image', draw_function)

while True:
    cv2.imshow("image", img)  # Menampilkan gambar
    
    if clicked:
        # Menggambar kotak berwarna di atas gambar untuk menandakan warna yang dipilih
        cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)
        
        # Membuat teks yang menampilkan nama warna dan nilai RGB
        text = getColorName(r, g, b) + ' R=' + str(r) + ' G=' + str(g) + ' B=' + str(b)

        # Menampilkan teks di gambar
        cv2.putText(img, text, (50, 50), 2, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

        # Untuk warna terang, teks ditampilkan dengan warna hitam
        if (r + g + b >= 600):
            cv2.putText(img, text, (50, 50), 2, 0.8, (0, 0, 0), 2, cv2.LINE_AA)

        clicked = False

    # Keluar dari loop saat menekan tombol 'esc'
    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()
