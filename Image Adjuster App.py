import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
import os

class ImageAdjusterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Brightness & Contrast Adjuster")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")

        self.original_image = None
        self.display_image = None
        self.image_path = None

        self.brightness = 0
        self.contrast = 1.0

        self.create_widgets()

    def create_widgets(self):
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=10)

        load_btn = tk.Button(btn_frame, text="Load Image", command=self.load_image, width=15)
        load_btn.grid(row=0, column=0, padx=5)

        save_btn = tk.Button(btn_frame, text="Save Image", command=self.save_image, width=15)
        save_btn.grid(row=0, column=1, padx=5)

        slider_frame = tk.Frame(self.root, bg="#f0f0f0")
        slider_frame.pack(pady=15)

        tk.Label(slider_frame, text="Brightness", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10)
        self.brightness_slider = tk.Scale(
            slider_frame,
            from_=-100,
            to=100,
            orient=tk.HORIZONTAL,
            length=400,
            command=self.update_image,
            bg="#f0f0f0"
        )
        self.brightness_slider.set(0)
        self.brightness_slider.grid(row=0, column=1, padx=10)

        tk.Label(slider_frame, text="Contrast", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10)
        self.contrast_slider = tk.Scale(
            slider_frame,
            from_=0,
            to=300,
            orient=tk.HORIZONTAL,
            length=400,
            command=self.update_image,
            bg="#f0f0f0"
        )
        self.contrast_slider.set(100)
        self.contrast_slider.grid(row=1, column=1, padx=10)

        self.image_label = tk.Label(self.root, text="No image loaded", bg="white", relief="solid")
        self.image_label.pack(expand=True, padx=20, pady=10)

    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
        )
        if file_path:
            self.image_path = file_path
            self.original_image = cv2.imread(file_path)
            if self.original_image is None:
                messagebox.showerror("Error", "Could not load image!")
                return
            self.update_image()

    def adjust_brightness_contrast(self, img, brightness=0, contrast=1.0):
        return cv2.convertScaleAbs(img, alpha=contrast, beta=brightness)

    def update_image(self, *args):
        if self.original_image is None:
            return

        self.brightness = self.brightness_slider.get()
        contrast_percent = self.contrast_slider.get()
        self.contrast = contrast_percent / 100.0  

        adjusted = self.adjust_brightness_contrast(self.original_image, self.brightness, self.contrast)

        adjusted_rgb = cv2.cvtColor(adjusted, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(adjusted_rgb)

        max_width, max_height = 700, 500
        pil_image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)

        self.display_image = ImageTk.PhotoImage(pil_image)
        self.image_label.config(image=self.display_image, text="")

    def save_image(self):
        if self.original_image is None:
            messagebox.showwarning("Warning", "No image to save!")
            return

        adjusted = self.adjust_brightness_contrast(self.original_image, self.brightness, self.contrast)

        base, ext = os.path.splitext(self.image_path)
        save_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All Files", "*.*")],
            initialfile=base + "_adjusted"
        )

        if save_path:
            success = cv2.imwrite(save_path, adjusted)
            if success:
                messagebox.showinfo("Success", "Image saved successfully!")
            else:
                messagebox.showerror("Error", "Failed to save image!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageAdjusterApp(root)
    root.mainloop()