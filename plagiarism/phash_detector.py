from pathlib import Path
from PIL import Image
import imagehash

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

def find_similar(query_image, database_dir, max_distance=8):
    query_hash = imagehash.phash(Image.open(query_image).convert("RGB"))
    results = []
    database_dir = Path(database_dir)
    if not database_dir.exists():
        return results

    for path in database_dir.rglob("*"):
        if path.is_file() and path.suffix.lower() in SUPPORTED:
            try:
                candidate_hash = imagehash.phash(Image.open(path).convert("RGB"))
                distance = query_hash - candidate_hash
                if distance <= max_distance:
                    similarity = max(0.0, 100.0 * (1.0 - distance / len(query_hash.hash.flatten())))
                    results.append((path, distance, similarity))
            except Exception:
                continue

    return sorted(results, key=lambda item: item[1])
