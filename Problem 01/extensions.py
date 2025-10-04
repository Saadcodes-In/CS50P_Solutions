file = input("File name:").strip().lower()

if file.endswith(".gif"):
    print("image/gif")
elif file.endswith("jpg"):
    print("image/jpg")
elif file.endswith("jpeg"):
    print("image/jpeg")
elif file.endswith(".txt"):
    print("text/plain")
elif file.endswith(".png"):
    print("application/png")
elif file.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")