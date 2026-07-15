try:
    import qrcode
except ImportError:
    print("Module 'qrcode' is not installed. Install it with 'pip install qrcode[pil]'.")
    raise

url=input("enter your url:")
filename=input("filename you want to save it as:")
if not(filename.endswith(".png")):
    filename= filename + ".png"
img=qrcode.make(url)
img.save(filename)
