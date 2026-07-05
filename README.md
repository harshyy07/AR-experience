# 🌀 AR Experience — Image Tracking with AR.js & A-Frame

> A browser-based Augmented Reality experience that brings images to life with 3D models — no app install required. Just scan, point, and watch the magic unfold.

🔗 **Live Demo:** [harshyy07.github.io/AR-experience](https://harshyy07.github.io/AR-experience)  
📦 **Repo:** [github.com/harshyy07/AR-experience](https://github.com/harshyy07/AR-experience)

---

## ✨ What It Does

Users scan a **QR code** with their phone camera, which opens a beautifully designed landing page. From there, they tap a button to launch the AR scanner. When they point their camera at a **target image**, a **3D model** appears floating on top of it — all in real time, right in the browser.

---

## 🗂️ Project Structure

```
ar-experience/
├── index.html          # Glassmorphic landing page with launch button
├── ar_view.html        # Full-screen AR scanner powered by AR.js + A-Frame
├── generate_qr.py      # Python script to generate a QR code for the hosted URL
└── assets/
    ├── nft/            # NFT marker files (target_image.fset, .fset3, .iset)
    ├── models/         # 3D model file (model.glb / model.gltf)
    └── target.jpg      # The target image users must scan
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| AR Engine | [AR.js](https://ar-js-org.github.io/AR.js-Docs/) (NFT / Image Tracking) |
| 3D Scene | [A-Frame 1.3.0](https://aframe.io/) |
| Styling | Vanilla CSS — Glassmorphism, animated blobs, dark mode |
| Typography | [Outfit](https://fonts.google.com/specimen/Outfit) via Google Fonts |
| QR Generation | Python `qrcode` library |
| Hosting | GitHub Pages (HTTPS required for camera access) |

---

## 🚀 Getting Started

### Step 1 — Generate NFT Image Markers

AR.js uses **Natural Feature Tracking (NFT)** to recognize real-world images. You need to convert your target image into NFT descriptor files.

1. Go to the [AR.js NFT Marker Creator](https://carnaux.github.io/NFT-Marker-Creator/)
2. Upload your target image
3. Download the three generated files: `.fset`, `.fset3`, `.iset`
4. Place them in `assets/nft/` — keeping the same base name (e.g., `target_image`)
5. In `ar_view.html`, make sure the `<a-nft url="...">` attribute points to `assets/nft/target_image` (no extension)

> **Tip:** Use a high-contrast image with clear features for best tracking accuracy.

---

### Step 2 — Add Your 3D Model

1. Get a `.glb` or `.gltf` 3D model (try [Sketchfab](https://sketchfab.com) or [Poly Pizza](https://poly.pizza))
2. Place it in `assets/models/` as `model.glb`
3. In `ar_view.html`, verify the `gltf-model` attribute path matches

You can tweak the scale, position, and rotation in `ar_view.html`:
```html
<a-entity
  gltf-model="url(assets/models/model.glb)"
  scale="50 50 50"
  position="0 0 0"
  rotation="-90 0 0"
>
```

---

### Step 3 — Host the Application

AR.js requires a **secure context (HTTPS)** to access the device camera. Host for free using any of:

| Platform | Notes |
|---|---|
| **GitHub Pages** | Free, HTTPS by default — recommended |
| **Vercel** | Instant deploy from repo |
| **Netlify** | Drag-and-drop deploy |

Once hosted, your URL will look like:
```
https://your-username.github.io/ar-experience/
```

---

### Step 4 — Generate the QR Code

Use the included Python script to create a scannable QR code:

```bash
# Install dependency
pip install qrcode[pil]

# Generate the QR code
python generate_qr.py --url "https://your-username.github.io/ar-experience/"
```

This creates a `scan_me_qr.png` file. Print it out or display it on a screen for users to scan.

**Optional:** Customize the output filename:
```bash
python generate_qr.py --url "https://..." --output "my_qr.png"
```

---

## 📱 User Flow

```
Phone Camera
    ↓ scans QR code
Landing Page (index.html)
    ↓ taps "Launch Scanner"
AR View (ar_view.html)
    ↓ camera opens + AR.js initializes
Target Image recognized
    ↓
3D Model appears on top of image 🎉
```

---

## 🎨 UI Design Highlights

The landing page (`index.html`) was built with a premium feel in mind:

- **Dark mode** base (`#0f172a` deep navy background)
- **Animated gradient blobs** — two soft glowing orbs (indigo + pink) that drift in the background
- **Glassmorphism card** — frosted glass effect with `backdrop-filter: blur`
- **Gradient CTA button** — indigo-to-pink gradient with hover lift animation
- **"View Target Image" modal** — lets users preview the scan target on the same device

The AR view (`ar_view.html`) includes:
- A loading overlay ("Initializing AR Scanner...") that disappears once NFT markers are ready
- A floating **"← Go Back"** button with glassmorphism styling
- A bottom instruction pill: *"Point your camera at the target image"*

---

## 🐛 Troubleshooting

| Issue | Fix |
|---|---|
| Camera not opening | Ensure the app is served over HTTPS or `localhost` |
| 3D model not appearing | Double-check NFT file paths and model file path in `ar_view.html` |
| Tracking is jittery | Use a higher-quality target image with distinct, high-contrast features |
| QR code not scanning | Try increasing contrast or print size of the QR code |
| Long AR initialization | Normal — NFT descriptor loading takes a few seconds on first load |

---

## 📅 Journey

| Date | Milestone |
|---|---|
| Jun 25, 2026 | 🚀 Initial commit — full AR experience shipped (glassmorphic landing page, AR scanner view, Python QR generator) |

---

## 🙌 Credits

- [AR.js](https://github.com/AR-js-org/AR.js) — open-source AR for the web
- [A-Frame](https://aframe.io/) — WebVR/WebXR framework by Mozilla
- [NFT Marker Creator](https://carnaux.github.io/NFT-Marker-Creator/) — by [@carnaux](https://github.com/carnaux)
- Built by [harshyy07](https://github.com/harshyy07) 💜
