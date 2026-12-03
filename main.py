import tkinter as tk
from PIL import Image, ImageDraw, ImageFont
from tkinter import filedialog
import os
import random


# Inputs and offset of the most recent template, used by the Move button.
last_template = None


def create_template(logo_path, phone, instagram, text, photos_list, offset=(0, 0)):
    """Create a template and return the saved filename, or None on failure."""
    ox, oy = offset
    img = Image.new('RGB', (1200, 628), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle([200 + ox, 100 + oy, 600 + ox, 500 + oy],
                   fill=(255, 255, 255), outline=(0, 0, 0))
    draw.line([200 + ox, 100 + oy, 600 + ox, 500 + oy], fill=(255, 0, 0), width=5)

    info = Image.new('RGB', (400, 200), color=(255, 255, 255))
    info_draw = ImageDraw.Draw(info)
    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    info_draw.text((10, 10), "Phone: " + phone, (0, 0, 0), font=font)
    info_draw.text((10, 30), "Instagram: " + instagram, (0, 0, 0), font=font)
    info_draw.text((10, 50), text, (0, 0, 0), font=font)
    img.paste(info, (25, 500))

    photos = [path for path in photos_list if path]
    if photos:
        try:
            with Image.open(random.choice(photos)) as photo:
                img.paste(photo.resize((800, 400)), (200 + ox, 100 + oy))
        except (OSError, ValueError) as exc:
            print("Error opening photo files:", exc)
    if logo_path:
        try:
            with Image.open(logo_path) as logo:
                img.paste(logo.resize((250, 250)), (50 + ox, 50 + oy))
        except (OSError, ValueError) as exc:
            print("Error opening logo file:", exc)

    file_name = "template_with_information.jpg"
    i = 1
    while os.path.exists(file_name):
        file_name = "template_with_information_" + str(i) + ".jpg"
        i += 1
    try:
        img.save(file_name)
    except OSError as exc:
        print("Error saving template:", exc)
        return None
    print("Template created successfully and saved as " + file_name)
    return file_name


def select_logo():
    logo_path = filedialog.askopenfilename()
    logo_path_label.config(text=logo_path or "No logo selected.")
    return logo_path


def select_photos():
    photos_path = filedialog.askopenfilenames()
    photos_path_label.config(text=",".join(photos_path) or "No photos selected.")
    return photos_path


def create_template_gui():
    global last_template
    logo_path = logo_path_label.cget("text")
    if logo_path == "No logo selected.":
        logo_path = ""
    photos_label = photos_path_label.cget("text")
    photos_list = [] if photos_label == "No photos selected." else photos_label.split(',')
    phone = phone_entry.get()
    instagram = instagram_entry.get()
    text = text_entry.get()
    if not logo_path and not any(photos_list):
        success_label.config(text="Select a logo or at least one photo first.")
        return
    file_name = create_template(logo_path, phone, instagram, text, photos_list)
    if file_name:
        last_template = {
            "logo_path": logo_path,
            "phone": phone,
            "instagram": instagram,
            "text": text,
            "photos": photos_list,
            "offset": (0, 0),
        }
        success_label.config(text="Saved " + file_name)
    else:
        success_label.config(text="Could not save the template; see the console for details.")


def move_element(dx, dy):
    """Regenerate the last template with the shapes shifted by dx/dy."""
    global last_template
    if last_template is None:
        success_label.config(text="Create a template first.")
        return
    ox, oy = last_template["offset"]
    offset = (ox + dx, oy + dy)
    file_name = create_template(
        last_template["logo_path"], last_template["phone"],
        last_template["instagram"], last_template["text"],
        last_template["photos"], offset,
    )
    if file_name:
        last_template["offset"] = offset
        success_label.config(text="Moved and saved " + file_name)
    else:
        success_label.config(text="Could not save the moved template.")


root = tk.Tk()
root.title("Image Template Creator")

logo_path_label = tk.Label(root, text="No logo selected.")
logo_path_label.pack()

select_logo_button = tk.Button(root, text="Select logo", command=select_logo)
select_logo_button.pack()

photos_path_label = tk.Label(root, text="No photos selected.")
photos_path_label.pack()

select_photos_button = tk.Button(root, text="Select photos", command=select_photos)
select_photos_button.pack()

phone_label = tk.Label(root, text="Phone number:")
phone_label.pack()

phone_entry = tk.Entry(root)
phone_entry.pack()

instagram_label = tk.Label(root, text="Instagram handle:")
instagram_label.pack()

instagram_entry = tk.Entry(root)
instagram_entry.pack()

text_label = tk.Label(root, text="Text:")
text_label.pack()

text_entry = tk.Entry(root)
text_entry.pack()

move_button = tk.Button(root, text="Move", command=lambda: move_element(10, 10))
move_button.pack()

create_template_button = tk.Button(root, text="Create template", command=create_template_gui)
create_template_button.pack()

success_label = tk.Label(root, text="")
success_label.pack()

root.mainloop()
