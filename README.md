# AR.js Image Tracking Application

This project provides a web-based Augmented Reality (AR) experience using [AR.js](https://ar-js-org.github.io/AR.js-Docs/) and A-Frame. It scans a target image and pops up a 3D model. Users can access this AR experience by scanning a QR code with their mobile phone's camera.

## Folder Structure

- `index.html`: The main AR application.
- `generate_qr.py`: A Python script to generate a QR code that points to your hosted AR application.
- `assets/nft/`: Folder where you will place your generated NFT (Natural Feature Tracking) markers for the target image.
- `assets/models/`: Folder where you will place your 3D model (`.gltf` or `.glb` format).

## Step 1: Generate Image Tracking Markers (NFT)

AR.js uses Natural Feature Tracking (NFT) to recognize real-world images. You need to convert your "target image" into NFT markers.

1. Go to the [AR.js NFT Creator Web Tool](https://carnaux.github.io/NFT-Marker-Creator/).
2. Upload your target image (the image you want people to scan).
3. The tool will process the image and download three files automatically (e.g., `target_image.fset`, `target_image.fset3`, `target_image.iset`).
4. Create an `assets/nft/` folder in your project directory and place those three files inside it.
5. In `index.html`, ensure the `<a-nft url="...">` path matches the path and name of your files (without the extension). By default, the code looks for `assets/nft/target_image`.

## Step 2: Add your 3D Model

1. Get a 3D model in `.gltf` or `.glb` format.
2. Create an `assets/models/` folder in your project and place your model inside (e.g., `model.gltf`).
3. In `index.html`, ensure the `<a-entity gltf-model="...">` path matches your model's location. By default, it looks for `assets/models/model.gltf`.

## Step 3: Host the Application

AR.js requires a secure context (`https://`) or `localhost` to access the device's camera. You must host this project on a web server. You can use free services like:
- GitHub Pages
- Vercel
- Netlify

Once hosted, you will have a URL (e.g., `https://your-username.github.io/ar-menu/`).

## Step 4: Generate the QR Code

We've provided a Python script to generate a QR code that people will scan to open your hosted AR app.

1. Make sure you have the `qrcode` library installed:
   ```bash
   pip install qrcode[pil]
   ```
2. Run the script with your hosted URL:
   ```bash
   python generate_qr.py --url "https://your-username.github.io/ar-menu/"
   ```
3. This will create a `scan_me_qr.png` file. Print this QR code or show it on a screen.

## How it Works for the User

1. The user points their phone's native camera app at the printed **QR Code**.
2. Their browser opens your beautifully designed landing page (`index.html`).
3. The user taps the **Launch Scanner** button, which brings them to the actual AR View (`ar_view.html`).
4. The browser asks for camera permissions. Once accepted, the camera feed is displayed.
5. The user then points their camera at the **Target Image**.
6. The AR.js system recognizes the target image and displays your 3D model seamlessly on top of it.
