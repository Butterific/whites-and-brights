import csv
import shutil
from pathlib import Path

# Configuration
CSV_FILE = Path("images.csv")
SOURCE_DIR = Path("images")          # Change to Path("/images") if using an absolute path
OUTPUT_DIR = Path("sorted_images")   # Destination root folder
SEPARATE_KIDS = False                # Set to True to split into kids/ and adults/ subfolders

def sort_images():
    if not CSV_FILE.exists():
        print(f"Error: {CSV_FILE} not found.")
        return

    moved = 0
    missing = 0

    with CSV_FILE.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            image_id = row["image"].strip()
            label = row["label"].strip()
            is_kids = row["kids"].strip().lower() == "true"

            # Find the file in SOURCE_DIR matching the UUID (any extension: .jpg, .png, etc.)
            matches = list(SOURCE_DIR.glob(f"{image_id}.*"))
            if not matches:
                missing += 1
                continue

            src_file = matches[0]

            # Build destination folder path
            if SEPARATE_KIDS:
                dest_dir = OUTPUT_DIR / ("kids" if is_kids else "adults") / label
            else:
                dest_dir = OUTPUT_DIR / label

            dest_dir.mkdir(parents=True, exist_ok=True)

            # Move the file (change shutil.move to shutil.copy2 if you want to keep originals)
            shutil.move(str(src_file), str(dest_dir / src_file.name))
            moved += 1

    print(f"Done! Moved {moved} images. Missing: {missing}.")

if __name__ == "__main__":
    sort_images()