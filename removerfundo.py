from PIL import Image

# Abra a imagem
img = Image.open('imagem.jpg').convert('RGBA')

datas = img.getdata()
new = []

# Remove fundo branco (ou quase branco)
for item in datas:
    if item[0] > 240 and item[1] > 240 and item[2] > 240:
        new.append((255, 255, 255, 0))  # Transparente
    else:
        new.append(item)

img.putdata(new)

# Salve o resultado
img.save('imagem_sem_fundo.png')
print("Imagem sem fundo salva como imagem_sem_fundo.png")
