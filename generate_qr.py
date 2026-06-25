import qrcode
import argparse

def generate_qr(url, output_file="scan_me_qr.png"):
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    # Add data
    qr.add_data(url)
    qr.make(fit=True)
    
    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save it
    img.save(output_file)
    print(f"QR code successfully generated for {url} and saved as '{output_file}'!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a QR code for your AR.js Web App.")
    parser.add_argument("--url", type=str, default="https://your-website.com/ar-menu", help="The URL where your AR page is hosted.")
    parser.add_argument("--output", type=str, default="scan_me_qr.png", help="The output file name for the QR code image.")
    
    args = parser.parse_args()
    generate_qr(args.url, args.output)
