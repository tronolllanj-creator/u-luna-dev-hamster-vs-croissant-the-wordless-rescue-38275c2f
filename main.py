import os
import pathlib

def main():
    src = pathlib.Path(__file__).with_name("entry.png")
    if not src.is_file():
        raise FileNotFoundError(f"Source not found: {src}")
    size = src.stat().st_size
    if size > 1048576:
        raise ValueError(f"File too large: {size} bytes")
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    dest.write_bytes(src.read_bytes())
    print(f"Successfully copied {src.name} to {dest} ({size} bytes)")
    try:
        fallback = pathlib.Path("/output/entry.png")
        if dest.resolve() != fallback.resolve():
            fallback.parent.mkdir(parents=True, exist_ok=True)
            fallback.write_bytes(src.read_bytes())
    except Exception:
        pass

if __name__ == "__main__":
    main()
