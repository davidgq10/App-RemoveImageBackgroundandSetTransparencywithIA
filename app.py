from rembg import remove
from PIL import Image

# Cargar imagen (corregidas las rutas con barras invertidas)
input_path = r".\inputIMG.avif"  # o "./inputIMG.avif"
output_path = r".\output_image.png"  # o "./output_image.png"

# Remover fondo
input_img = Image.open(input_path)
output_img = remove(input_img)

# Aplicar transparencia del 85%
# Necesitamos asegurarnos de que la imagen tenga canal alpha
if output_img.mode != 'RGBA':
    output_img = output_img.convert('RGBA')

# Obtener los datos de la imagen
data = output_img.getdata()

# Crear nueva lista con la transparencia ajustada
new_data = []
for item in data:
    # item es una tupla (R, G, B, A)
    # Multiplicar el canal alpha existente por 0.85
    new_data.append((item[0], item[1], item[2], int(item[3] * 0.5)))

# Aplicar los nuevos datos
output_img.putdata(new_data)

# Guardar
output_img.save(output_path, "PNG")
print(f"Imagen guardada en: {output_path}")