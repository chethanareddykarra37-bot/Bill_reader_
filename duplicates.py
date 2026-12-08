import hashlib, io, re
import imagehash
from PIL import Image, ImageOps
import database as db

def prepare(raw):
    """Return (jpeg bytes, sha256, perceptual hash) for an uploaded image."""
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    img.thumbnail((1600, 1600))
    out = io.BytesIO()
    img.save(out, "JPEG", quality=88)
    return out.getvalue(), hashlib.sha256(raw).hexdigest(), str(imagehash.phash(img, hash_size=16))

def norm(name):
    return re.sub(r"[\W_]+", "", str(name).casefold())

def find(bill, sha=None, phash=None):
    matches = []
    for r in db.bills().itertuples():
        reasons = []
        if sha and r.sha == sha:
            reasons.append("same image file")
        elif phash and r.phash and imagehash.hex_to_hash(phash) - imagehash.hex_to_hash(r.phash) <= 20:
            reasons.append("very similar photo")
        if norm(r.shop) == norm(bill["shop"]) and r.date == bill["date"] and abs(r.total - bill["total"]) < 0.01:
            reasons.append("same shop, date and total")
        if reasons:
            matches.append(f"Bill #{r.id}: {r.shop}, {r.date}, ₹{r.total:,.2f} ({', '.join(reasons)})")
    return matches
