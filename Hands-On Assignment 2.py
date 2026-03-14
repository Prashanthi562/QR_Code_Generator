

# Importing necessary libraries
import qrcode

# Defining function to generate QR code
def generate_qr_code(url):
    # Creating a QR code object with specific settings
    qr = qrcode.QRCode(
        version=1, 
        error_correction=qrcode.constants.ERROR_CORRECT_L, 
        box_size=10,  
        border=4,  
    )
    
    # Adding the URL data to the QR code object
    qr.add_data(url)
    qr.make(fit=True)

    # Creating an image from the QR code object
    img = qr.make_image(fill='black', back_color='white')

    # Saving the QR code image as a PNG file
    img.save("qr_code_output.png")
    # Print a message indicating the QR code has been generated
    print(f"QR Code for {url} has been generated and saved as 'qr_code_output.png'.")

# Asking user to input a URL for QR code generation
url = input("Enter the URL to generate a QR code: ")

# Calling the function to generate the QR code for the given URL
generate_qr_code(url)