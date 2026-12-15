"""Write the retriever cartoon to /output/entry.png (MAKEFUN_OUTPUT_DIR override)."""
import os
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "retriever.jpg"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.png"
shutil.copyfile(src, dst)
os.chmod(dst, 0o644)  # judge reads the file as another user
