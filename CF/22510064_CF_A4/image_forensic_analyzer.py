import hashlib
from PIL import Image
from PIL.ExifTags import TAGS
import cv2
import numpy as np
import os


# -----------------------------
# Hash Calculation
# -----------------------------
def calculate_hashes(file_path):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        data = f.read()
        md5.update(data)
        sha256.update(data)

    return md5.hexdigest(), sha256.hexdigest()


# -----------------------------
# EXIF Metadata Extraction
# -----------------------------
def extract_exif(image_path):
    exif_data = {}

    try:
        image = Image.open(image_path)
        info = image._getexif()

        if info:
            for tag, value in info.items():
                tag_name = TAGS.get(tag, tag)
                exif_data[tag_name] = value
        else:
            exif_data["Status"] = "No EXIF Data Found"

    except Exception as e:
        exif_data["Error"] = str(e)

    return exif_data


# -----------------------------
# Manipulation Detection (Basic)
# -----------------------------
def detect_manipulation(image_path):
    result = {}

    img = cv2.imread(image_path)

    if img is None:
        result["Error"] = "Unable to load image"
        return result

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Noise analysis
    noise = np.std(gray)

    # Edge detection
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.sum(edges > 0) / edges.size

    result["Noise Level"] = round(noise, 2)
    result["Edge Density"] = round(edge_density, 4)

    # Simple heuristic
    if noise > 40 or edge_density > 0.15:
        result["Manipulation Status"] = "Possible Editing Detected"
    else:
        result["Manipulation Status"] = "No Strong Editing Signs"

    return result


# -----------------------------
# Main Function
# -----------------------------
def main():
    print("\n=== Image Forensic Analyzer ===\n")

    image_path = input("Enter Image File Path: ").strip()

    if not os.path.exists(image_path):
        print("❌ File Not Found!")
        return

    print("\nProcessing Image...\n")

    # Hash Values
    md5, sha256 = calculate_hashes(image_path)

    # EXIF Data
    exif_data = extract_exif(image_path)

    # Manipulation Detection
    manipulation = detect_manipulation(image_path)

    # -----------------------------
    # Display Results
    # -----------------------------
    print("===================================")
    print("        FORENSIC REPORT")
    print("===================================")

    print("\n📌 File Information")
    print("-------------------")
    print("File Name :", os.path.basename(image_path))
    print("File Size :", os.path.getsize(image_path), "bytes")

    print("\n📌 Hash Values")
    print("-------------------")
    print("MD5    :", md5)
    print("SHA256 :", sha256)

    print("\n📌 EXIF Metadata")
    print("-------------------")

    if "Status" in exif_data:
        print(exif_data["Status"])
    else:
        for key, value in exif_data.items():
            print(f"{key} : {value}")

    print("\n📌 Manipulation Analysis")
    print("-------------------")

    for key, value in manipulation.items():
        print(f"{key} : {value}")

    print("\n===================================")
    print("      Analysis Completed")
    print("===================================")


# -----------------------------
# Run Program
# -----------------------------
if __name__ == "__main__":
    main()