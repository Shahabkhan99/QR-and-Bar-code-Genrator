# QR-and-Bar-code-Genrator
Advanced QR and Bar code Genrator

# 🚀 Advanced QR Studio & Barcode Generator

A modern, sleek, desktop application built in Python that allows you to generate highly customizable QR codes and barcodes. Featuring a beautiful dark-mode interface powered by `CustomTkinter`, this tool acts as your personal, offline alternative to premium web-based QR generators.

## ✨ Features

* **Modern UI:** Built with CustomTkinter for a sleek, dark-mode, responsive user experience.
* **Multiple Content Types:** Automatically formats data for:
  * 🌐 Website Links
  * 📝 Plain Text
  * 📧 Emails (Pre-filled recipient, subject, and body)
  * 💬 WhatsApp (Direct message links)
  * 📶 Wi-Fi (Auto-connect to networks with hidden passwords)
  * 📇 vCards (Digital contact cards)
* **Deep Design Customization:** * Change foreground and background colors.
  * Alter the QR module shapes (Square, Rounded, Dots, Gapped).
  * Embed custom logos into the center of your QR codes with automatic background contrasting.
* **Barcode Support:** Generate standard 1D Barcodes (Code128).
* **Smart Auto-Save:** Automatically generates an `output/` folder and saves files sequentially (e.g., `QR_Code_1.png`, `QR_Code_2.png`) so you never accidentally overwrite your work.

---

## 🛠️ Installation

To run this application, you will need Python 3.8 or higher installed on your system.

**1. Clone the repository:**
```bash

2. Install the required dependencies:
Run the following pip command to install the necessary libraries:

Bash
pip install customtkinter qrcode[pil] python-barcode pillow

💻 Usage Instructions
1. Launch the Application:
Run the script from your terminal:

Bash
python app.py
2. Generate a QR Code:

Navigate to the "Generate QR Code" tab.

Step 1: Select your content type from the dropdown menu (Link, Wi-Fi, vCard, etc.). The form will automatically update to show the required fields. Fill them out.

Step 2: Customize your design. Pick your colors, select a pattern shape, and optionally upload a logo image (.png, .jpg).

Step 3: Click "GENERATE & AUTO-SAVE".

3. Generate a Barcode:

Navigate to the "Generate Barcode" tab.

Enter your alphanumeric sequence.

Click "GENERATE & AUTO-SAVE BARCODE".

4. Find your files:
Your freshly generated, high-resolution .png files will be automatically saved in the output/ folder located in the same directory as the app.

📦 Dependencies List
customtkinter - For the modern UI elements and theming.

qrcode[pil] - The core engine for generating QR codes.

python-barcode - For generating standard Code128 barcodes.

Pillow (PIL) - For image manipulation, resizing, and inserting logos.

📄 License
This project is open-source and available under the MIT License.


### **A quick tip before you push to GitHub:**
Because the app automatically generates an `output/` folder, you usually don't want to upload all your generated test images to GitHub. 

Create a file named `.gitignore` in your project folder, and just type this single line inside it:
```text
output/
This tells GitHub to ignore your auto-saved images while uploading the actual code!
