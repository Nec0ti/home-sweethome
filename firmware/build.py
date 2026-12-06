"""Build ESPHome images with separate credentials for each installation."""

import argparse
import base64
from importlib.util import find_spec
import json
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "build"
YAML = ROOT / "home-sweethome.yaml"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", help="2-23 karakter, küçük harf, rakam veya tire")
    args = parser.parse_args()
    if args.name and not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,21}[a-z0-9]", args.name):
        parser.error("--name 2-23 karakter olmalı; harf ya da rakamla başlayıp bitmeli")
    if find_spec("esphome") is None:
        parser.error("Önce python -m pip install -r requirements.txt çalıştır")

    private = ROOT / "secrets.yaml"
    if not private.exists():
        values = {
            "hsh_device_name": args.name or "home-sweethome",
            "hsh_api_key": base64.b64encode(secrets.token_bytes(32)).decode(),
            "hsh_setup_password": secrets.token_urlsafe(12),
        }
        with private.open("x", encoding="utf-8") as file:
            file.write("".join(f"{key}: {json.dumps(value)}\n" for key, value in values.items()))

    import yaml

    values = yaml.safe_load(private.read_text(encoding="utf-8"))
    name = values["hsh_device_name"]
    if args.name and name != args.name:
        parser.error("Bu klasörde başka bir cihazın anahtarları var. Yeni cihaz için ayrı bir kopya kullan.")
    subprocess.run([sys.executable, "-m", "esphome", "compile", str(YAML)], cwd=ROOT, check=True)
    images = ROOT / ".esphome" / "build" / name / ".pioenvs" / name
    OUTPUT.mkdir(exist_ok=True)
    for filename in ("firmware.factory.bin", "firmware.ota.bin"):
        shutil.copyfile(images / filename, OUTPUT / filename)
        print(OUTPUT / filename)
    print("Cihaza özel anahtarlar:", private)


if __name__ == "__main__":
    main()
