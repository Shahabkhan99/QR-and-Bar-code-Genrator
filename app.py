import os
import urllib.parse
from tkinter import colorchooser, filedialog, messagebox
import customtkinter as ctk
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import (
    RoundedModuleDrawer, SquareModuleDrawer, 
    CircleModuleDrawer, GappedSquareModuleDrawer
)
import barcode
from barcode.writer import ImageWriter
from PIL import Image

# --- Configure Modern Theme ---
ctk.set_appearance_mode("Dark")  # Modes: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

# --- 1. The Backend Engine ---
class AdvancedCodeGenerator:
    def __init__(self):
        # Create output directory automatically
        self.output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(self.output_dir, exist_ok=True)

    def _get_next_filename(self, prefix, ext=".png"):
        """Finds the next available sequence number for auto-saving."""
        counter = 1
        while True:
            filename = f"{prefix}_{counter}{ext}"
            filepath = os.path.join(self.output_dir, filename)
            if not os.path.exists(filepath):
                return filepath
            counter += 1

    def generate_custom_qr(self, data, fill_color="#000000", back_color="#FFFFFF", 
                           logo_path=None, shape="square", size_scale=10):
        
        save_path = self._get_next_filename("QR_Code")
        
        qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=size_scale, border=4)
        qr.add_data(data)
        qr.make(fit=True)

        if shape == "rounded": module_drawer = RoundedModuleDrawer()
        elif shape == "dots": module_drawer = CircleModuleDrawer()
        elif shape == "gapped": module_drawer = GappedSquareModuleDrawer()
        else: module_drawer = SquareModuleDrawer()

        img = qr.make_image(
            image_factory=StyledPilImage,
            module_drawer=module_drawer,
            color_mask=qrcode.image.styles.colormasks.SolidFillColorMask(
                back_color=self._hex_to_rgb(back_color),
                front_color=self._hex_to_rgb(fill_color)
            )
        ).convert("RGBA")

        if logo_path and os.path.exists(logo_path):
            logo = Image.open(logo_path).convert("RGBA")
            max_logo_size = int(img.size[0] * 0.25)
            logo = logo.resize((max_logo_size, max_logo_size), Image.Resampling.LANCZOS)
            pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
            
            logo_bg = Image.new("RGBA", logo.size, "white")
            logo_bg.paste(logo, (0, 0), logo)
            img.paste(logo_bg, pos)

        img.save(save_path)
        return save_path

    def generate_barcode(self, data, barcode_type="code128"):
        save_path = self._get_next_filename("Barcode")
        BARCODE_CLASS = barcode.get_barcode_class(barcode_type)
        my_barcode = BARCODE_CLASS(data, writer=ImageWriter())
        
        # python-barcode appends .png automatically, so we strip it to prevent double extension
        clean_path = save_path.replace(".png", "")
        my_barcode.save(clean_path)
        return save_path

    def _hex_to_rgb(self, hex_color):
        hex_color = str(hex_color).strip().lower()
        if hex_color == "white": return (255, 255, 255)
        if hex_color == "black": return (0, 0, 0)
        hex_color = hex_color.lstrip('#')
        if len(hex_color) not in [6, 8]: return (0, 0, 0) 
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


# --- 2. The Modern User Interface ---
class AppUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Advanced QR Studio")
        self.geometry("650x700")
        
        self.generator = AdvancedCodeGenerator()
        
        # UI State Variables
        self.qr_type = ctk.StringVar(value="Link")
        self.fill_color = "#000000"
        self.back_color = "#FFFFFF"
        self.shape_type = ctk.StringVar(value="square")
        self.logo_path = ""
        self.input_widgets = {}

        self.setup_ui()

    def setup_ui(self):
        # Create TabView (Modern Tabs)
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)

        self.tab_qr = self.tabview.add("Generate QR Code")
        self.tab_barcode = self.tabview.add("Generate Barcode")

        self.build_qr_tab()
        self.build_barcode_tab()

    # --- NEW: Footer Signature ---
        self.footer = ctk.CTkLabel(
            self, 
            text="ver. 3.0 by SGAI.", 
            font=("Arial", 12, "italic"), 
            text_color="gray"
        )
        self.footer.pack(side="bottom", pady=(0, 10))

    # --- TAB 1: QR Code ---
    def build_qr_tab(self):
        # 1. Type Selection (Dropdown)
        type_frame = ctk.CTkFrame(self.tab_qr)
        type_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(type_frame, text="1. Select Content Type:", font=("Arial", 14, "bold")).pack(anchor="w", padx=10, pady=(10,5))
        types = ["Link", "Email", "Text", "WhatsApp", "Wi-Fi", "vCard"]
        self.dropdown = ctk.CTkOptionMenu(type_frame, values=types, variable=self.qr_type, command=self.update_dynamic_form)
        self.dropdown.pack(anchor="w", padx=10, pady=(0, 10))

        # 2. Dynamic Input Form
        self.form_frame = ctk.CTkFrame(self.tab_qr)
        self.form_frame.pack(fill="x", padx=10, pady=10)
        self.update_dynamic_form(self.qr_type.get()) # Load initial form

        # 3. Design Options
        design_frame = ctk.CTkFrame(self.tab_qr)
        design_frame.pack(fill="x", padx=10, pady=10)
        ctk.CTkLabel(design_frame, text="2. Customize Design:", font=("Arial", 14, "bold")).pack(anchor="w", padx=10, pady=(10,5))

        # Colors & Shape Row
        row_frame = ctk.CTkFrame(design_frame, fg_color="transparent")
        row_frame.pack(fill="x", padx=10, pady=5)
        
        self.btn_fg = ctk.CTkButton(row_frame, text="QR Color (Black)", fg_color="black", text_color="white", command=lambda: self.pick_color("fg"))
        self.btn_fg.pack(side="left", padx=5)

        self.btn_bg = ctk.CTkButton(row_frame, text="Background (White)", fg_color="white", text_color="black", command=lambda: self.pick_color("bg"))
        self.btn_bg.pack(side="left", padx=5)

        ctk.CTkOptionMenu(row_frame, values=["square", "rounded", "dots", "gapped"], variable=self.shape_type).pack(side="right", padx=5)

        # Logo Selection
        logo_frame = ctk.CTkFrame(design_frame, fg_color="transparent")
        logo_frame.pack(fill="x", padx=10, pady=10)
        ctk.CTkButton(logo_frame, text="Add Logo Image", command=self.pick_logo).pack(side="left", padx=5)
        self.lbl_logo = ctk.CTkLabel(logo_frame, text="No logo selected", text_color="gray")
        self.lbl_logo.pack(side="left", padx=10)
        ctk.CTkButton(logo_frame, text="Clear Logo", fg_color="transparent", border_width=1, command=self.clear_logo).pack(side="right", padx=5)

        # 4. Generate Button
        ctk.CTkButton(self.tab_qr, text="GENERATE & AUTO-SAVE", height=50, font=("Arial", 16, "bold"), 
                      command=self.generate_qr_action).pack(fill="x", padx=10, pady=10)

    def update_dynamic_form(self, q_type):
        for widget in self.form_frame.winfo_children():
            widget.destroy()
        self.input_widgets.clear()

        if q_type == "Link":
            self.add_entry("Website URL:", "url", "https://")
        elif q_type == "Text":
            self.add_textbox("Your Text Message:", "text")
        elif q_type == "Email":
            self.add_entry("Send To (Email):", "email")
            self.add_entry("Subject:", "subject")
            self.add_textbox("Message Body:", "body")
        elif q_type == "WhatsApp":
            self.add_entry("Phone Number (with country code):", "phone")
            self.add_textbox("Pre-filled Message:", "message")
        elif q_type == "Wi-Fi":
            self.add_entry("Network Name (SSID):", "ssid")
            self.add_entry("Password:", "password")
            ctk.CTkLabel(self.form_frame, text="Network Type:").pack(anchor="w", padx=10)
            combo = ctk.CTkOptionMenu(self.form_frame, values=["WPA/WPA2", "WEP", "None"])
            combo.pack(fill="x", padx=10, pady=(0, 10))
            self.input_widgets["wifi_type"] = combo
        elif q_type == "vCard":
            self.add_entry("First Name:", "fname")
            self.add_entry("Last Name:", "lname")
            self.add_entry("Phone:", "phone")
            self.add_entry("Email:", "email")

    def add_entry(self, label_text, dict_key, default=""):
        ctk.CTkLabel(self.form_frame, text=label_text).pack(anchor="w", padx=10)
        ent = ctk.CTkEntry(self.form_frame)
        ent.insert(0, default)
        ent.pack(fill="x", padx=10, pady=(0, 10))
        self.input_widgets[dict_key] = ent

    def add_textbox(self, label_text, dict_key):
        ctk.CTkLabel(self.form_frame, text=label_text).pack(anchor="w", padx=10)
        txt = ctk.CTkTextbox(self.form_frame, height=60)
        txt.pack(fill="x", padx=10, pady=(0, 10))
        self.input_widgets[dict_key] = txt

    # --- TAB 2: Barcode ---
    def build_barcode_tab(self):
        frame = ctk.CTkFrame(self.tab_barcode)
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(frame, text="Enter Barcode Data (Alphanumeric):", font=("Arial", 14, "bold")).pack(anchor="w", padx=10, pady=10)
        self.barcode_data = ctk.CTkEntry(frame, height=40, font=("Arial", 14))
        self.barcode_data.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkButton(frame, text="GENERATE & AUTO-SAVE BARCODE", height=50, font=("Arial", 14, "bold"), 
                      command=self.generate_barcode_action).pack(fill="x", padx=10, pady=20)

    # --- Actions ---
    def pick_color(self, target):
        color = colorchooser.askcolor(title="Choose Color")[1]
        if color:
            if target == "fg":
                self.fill_color = color
                self.btn_fg.configure(fg_color=color)
            else:
                self.back_color = color
                self.btn_bg.configure(fg_color=color)

    def pick_logo(self):
        filepath = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if filepath:
            self.logo_path = filepath
            self.lbl_logo.configure(text=os.path.basename(filepath))
            
    def clear_logo(self):
        self.logo_path = ""
        self.lbl_logo.configure(text="No logo selected")

    def format_data_string(self):
        q_type = self.qr_type.get()
        w = self.input_widgets
        
        get_val = lambda k: w[k].get("0.0", "end").strip() if isinstance(w[k], ctk.CTkTextbox) else w[k].get().strip()

        if q_type == "Link": return get_val("url")
        elif q_type == "Text": return get_val("text")
        elif q_type == "Email": return f"mailto:{get_val('email')}?subject={urllib.parse.quote(get_val('subject'))}&body={urllib.parse.quote(get_val('body'))}"
        elif q_type == "WhatsApp": return f"https://wa.me/{get_val('phone')}?text={urllib.parse.quote(get_val('message'))}"
        elif q_type == "Wi-Fi":
            enc = w["wifi_type"].get()
            t = "WPA" if enc == "WPA/WPA2" else ("WEP" if enc == "WEP" else "nopass")
            return f"WIFI:T:{t};S:{get_val('ssid')};P:{get_val('password')};;"
        elif q_type == "vCard":
            return f"BEGIN:VCARD\nVERSION:3.0\nFN:{get_val('fname')} {get_val('lname')}\nTEL:{get_val('phone')}\nEMAIL:{get_val('email')}\nEND:VCARD"
        return ""

    def generate_qr_action(self):
        data = self.format_data_string()
        if not data or data == "https://":
            messagebox.showwarning("Empty Fields", "Please enter data to encode.")
            return

        try:
            saved_to = self.generator.generate_custom_qr(
                data=data, 
                fill_color=self.fill_color, back_color=self.back_color,
                shape=self.shape_type.get(), logo_path=self.logo_path if self.logo_path else None
            )
            messagebox.showinfo("Success!", f"Saved successfully to:\n{saved_to}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def generate_barcode_action(self):
        data = self.barcode_data.get().strip()
        if not data:
            messagebox.showwarning("Empty", "Enter barcode data.")
            return
        
        try:
            saved_to = self.generator.generate_barcode(data)
            messagebox.showinfo("Success", f"Barcode saved to:\n{saved_to}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = AppUI()
    app.mainloop()
