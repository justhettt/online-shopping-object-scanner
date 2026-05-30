# 🛍️ Product Lens — OpenCV Product Scanner & Price Finder

> Upload a photo of any product and instantly find the best prices on Google Shopping.

---

## 📌 Overview

**Product Lens** is a Python-based computer vision application that allows users to upload an image of a physical product. The app uses OpenCV to preprocess and analyze the image, extracts product identifiers (barcodes, QR codes, or visual features), and automatically redirects the user to a Google Shopping search to compare prices across retailers.

---

## ✨ Features

- 📷 **Image Upload** — Accepts JPG, PNG, and WebP product photos
- 🔍 **Barcode & QR Code Detection** — Scans and decodes product barcodes using OpenCV and `pyzbar`
- 🧠 **Visual Product Recognition** — Falls back to image-based Google Lens search when no barcode is detected
- 🛒 **Google Shopping Redirect** — Automatically opens a Google Shopping results page for the scanned product
- 🖼️ **Image Preprocessing** — Enhances image clarity before scanning (grayscale, denoising, thresholding)
- 🌐 **Web Interface** — Simple browser-based UI for uploading images and viewing results

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Computer Vision | OpenCV (`cv2`) |
| Barcode Decoding | `pyzbar`, `opencv-contrib-python` |
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Search Integration | Google Shopping URL API |

---

## 📋 Requirements

- Python 3.8+
- pip
- A webcam or product image file
- Internet connection (for Google Shopping redirect)

---

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/product-lens.git
cd product-lens
```

**2. Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Install system dependencies for pyzbar** (Linux/macOS)

```bash
# Ubuntu / Debian
sudo apt-get install libzbar0

# macOS
brew install zbar
```

---

## 🚀 Usage

**Start the Flask server**

```bash
python app.py
```

Then open your browser and navigate to:

```
http://localhost:5000
```

**Steps:**

1. Click **Upload Image** and select a photo of your product
2. The app scans the image for barcodes or QR codes
3. If a barcode is found, the product name/ID is extracted
4. You are automatically redirected to Google Shopping results for that product
5. If no barcode is detected, the image is used for a Google Lens visual search

---

## 📁 Project Structure

```
product-lens/
│
├── app.py                  # Flask application entry point
├── scanner.py              # OpenCV image processing & barcode detection
├── shopping.py             # Google Shopping URL builder & redirect logic
├── requirements.txt        # Python dependencies
│
├── static/
│   ├── css/
│   │   └── styles.css      # Frontend styles
│   └── js/
│       └── upload.js       # Image upload handling
│
├── templates/
│   └── index.html          # Main UI template
│
├── uploads/                # Temporary storage for uploaded images
└── README.md
```

---

## 🔬 How It Works

```
User uploads image
        │
        ▼
OpenCV preprocesses image
(grayscale → denoise → threshold)
        │
        ▼
pyzbar scans for barcode / QR code
        │
   ┌────┴────┐
Found?       Not Found?
   │              │
   ▼              ▼
Decode       Use image as
barcode      Google Lens query
   │              │
   └────┬─────────┘
        ▼
Build Google Shopping URL
        │
        ▼
Redirect user to price results
```

---

## 📦 requirements.txt

```
flask==3.0.3
opencv-python==4.10.0.84
opencv-contrib-python==4.10.0.84
pyzbar==0.1.9
Pillow==10.4.0
requests==2.32.3
```

---

## 🔗 Google Shopping URL Format

The app builds the redirect URL in the following format:

```
https://www.google.com/search?tbm=shop&q={product_name_or_barcode}
```

For Google Lens (visual search fallback):

```
https://lens.google.com/uploadbyurl?url={image_url}
```

---

## 🖼️ Supported Image Formats

| Format | Supported |
|---|---|
| JPG / JPEG | ✅ |
| PNG | ✅ |
| WebP | ✅ |
| BMP | ✅ |
| GIF (first frame) | ⚠️ Partial |

---

## ⚠️ Limitations

- Accuracy depends on image quality — ensure good lighting and a clear product label
- Google Shopping results may vary by region and availability
- Some product barcodes may not be publicly indexed in search databases
- Google Lens redirect requires a publicly accessible image URL

---

## 🛡️ Privacy

- Uploaded images are stored temporarily in `/uploads/` and deleted after processing
- No image data is sent to third-party services except Google (for the Shopping/Lens redirect)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. 

---

## 📬 Contact

Made with ❤️ by HET PATEL[https://github.com/justhettt] 
