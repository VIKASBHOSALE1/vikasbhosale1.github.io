"""Step 1 for make_portrait.py: remove the photo background (needs: pip install rembg onnxruntime)."""
from rembg import remove, new_session
from PIL import Image
im = Image.open("../assets/source/vikas-original.jpg").convert("RGB")
remove(im, session=new_session("u2net_human_seg")).save("cut.png")
