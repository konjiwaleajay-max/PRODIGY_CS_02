
from PIL import Image
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog


def encrypt_image():
    process_image(True)


def decrypt_image():
    process_image(False)


def process_image(encrypt):
    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[
            ("Image Files", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    if not file_path:
        return

    key = simpledialog.askinteger(
        "Secret Key",
        "Enter a key between 1 and 255:",
        minvalue=1,
        maxvalue=255
    )

    if key is None:
        return

    try:
        image = Image.open(file_path)

        if "A" in image.getbands():
            image = image.convert("RGBA")
        else:
            image = image.convert("RGB")

        pixels = image.load()

        for y in range(image.height):
            for x in range(image.width):

                pixel = pixels[x, y]

                if len(pixel) == 4:
                    r, g, b, a = pixel
                else:
                    r, g, b = pixel

                if encrypt:
                    r = (r + key) % 256
                    g = (g + key) % 256
                    b = (b + key) % 256
                else:
                    r = (r - key) % 256
                    g = (g - key) % 256
                    b = (b - key) % 256

                if len(pixel) == 4:
                    pixels[x, y] = (r, g, b, a)
                else:
                    pixels[x, y] = (r, g, b)

        save_path = filedialog.asksaveasfilename(
            title="Save Processed Image",
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")]
        )

        if save_path:
            image.save(save_path, format="PNG")
            messagebox.showinfo(
                "Success",
                "Image processed and saved successfully!"
            )

    except Exception as error:
        messagebox.showerror("Error", str(error))


root = tk.Tk()
root.title("Image Encryption Tool")
root.geometry("450x300")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="IMAGE ENCRYPTION TOOL",
    font=("Arial", 17, "bold")
)
heading.pack(pady=30)

encrypt_button = tk.Button(
    root,
    text="Encrypt Image",
    width=25,
    command=encrypt_image
)
encrypt_button.pack(pady=12)

decrypt_button = tk.Button(
    root,
    text="Decrypt Image",
    width=25,
    command=decrypt_image
)
decrypt_button.pack(pady=12)

exit_button = tk.Button(
    root,
    text="Exit",
    width=25,
    command=root.destroy
)
exit_button.pack(pady=12)

root.mainloop()
