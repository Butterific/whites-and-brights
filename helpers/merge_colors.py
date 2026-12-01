import shutil
from pathlib import Path

# =============================================================================
# Configuration
# =============================================================================
SOURCE_DIR = Path(".")                 # Current folder ('archive') containing black_dress, etc.
OUTPUT_DIR = Path("../merged_clothes") # Destination folder for Dress, Pants, Shirt, etc.
COPY_FILES = True                      # True = copy (safe), False = move originals
CAPITALIZE_LABELS = True               # True -> "Dress", "Pants" | False -> "dress", "pants"
MAX_IMAGES_PER_TYPE = None             # Optional cap (e.g., 500) to keep classes balanced, or None for all

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def merge_by_clothing_type():
    if not SOURCE_DIR.exists() or not SOURCE_DIR.is_dir():
        print(f"Error: Source directory '{SOURCE_DIR}' not found.")
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    counts = {}

    # Iterate through all subfolders (e.g., black_dress, blue_shoes, red_hoodie)
    for folder in sorted(SOURCE_DIR.iterdir()):
        if not folder.is_dir() or "_" not in folder.name:
            continue

        # Extract the clothing type after the underscore (e.g., "black_dress" -> "dress")
        _, clothing_type = folder.name.rsplit("_", 1)
        target_name = clothing_type.capitalize() if CAPITALIZE_LABELS else clothing_type.lower()

        target_dir = OUTPUT_DIR / target_name
        target_dir.mkdir(parents=True, exist_ok=True)
        counts.setdefault(target_name, 0)

        for img_path in sorted(folder.iterdir()):
            if not img_path.is_file() or img_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            # Stop adding to this category if we hit the optional cap
            if MAX_IMAGES_PER_TYPE is not None and counts[target_name] >= MAX_IMAGES_PER_TYPE:
                break

            # Prefix filename with original folder name (e.g., "black_dress_0001.jpg")
            # to prevent duplicate filenames from overwriting each other
            new_filename = f"{folder.name}_{img_path.name}"
            dest_path = target_dir / new_filename

            try:
                if COPY_FILES:
                    shutil.copy2(str(img_path), str(dest_path))
                else:
                    shutil.move(str(img_path), str(dest_path))
                counts[target_name] += 1
            except Exception as e:
                print(f"Failed to process {img_path}: {e}")

    # Print summary
    print("\nMerge Complete! Summary by clothing type:")
    print("-" * 40)
    for label, total in sorted(counts.items()):
        print(f"{label:<15}: {total} images")
    print("-" * 40)
    print(f"Total merged   : {sum(counts.values())} images -> '{OUTPUT_DIR}/'")


if __name__ == "__main__":
    merge_by_clothing_type()