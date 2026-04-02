from PIL import Image

# Rutas de las imágenes
img1_path = "/home/deck/Documents/coigt/dnie-1.jpeg"
img2_path = "/home/deck/Documents/coigt/dnie-2.jpeg"

# Abrir imágenes
img1 = Image.open(img1_path).convert("RGB")
img2 = Image.open(img2_path).convert("RGB")

# Guardar como PDF (img2 se añade como segunda página)
output_pdf = "/home/deck/Documents/coigt/dnie.pdf"
img1.save(
    output_pdf,
    save_all=True,
    append_images=[img2]
)

print(f"PDF creado correctamente: {output_pdf}")
