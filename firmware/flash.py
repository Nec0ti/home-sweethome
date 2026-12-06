"""Flash the Revizyon 1 factory image to an ESP-01 with at least 1 MB flash."""

import argparse
from hashlib import md5
from pathlib import Path

import serial
from esptool.cmds import attach_flash, detect_flash_size, run_stub, write_flash
from esptool.targets.esp8266 import ESP8266ROM
from esptool.util import flash_size_bytes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", help="Örnek: COM5 veya /dev/ttyUSB0")
    arguments = parser.parse_args()
    image = Path(__file__).resolve().parent / "build" / "firmware.factory.bin"
    if not image.is_file():
        parser.error("Önce build.py ile firmware.factory.bin dosyasını oluştur")
    data = image.read_bytes()
    with serial.Serial(arguments.port, 115200, timeout=1, write_timeout=5) as port:
        rom = ESP8266ROM(port, 115200)
        rom.connect("no-reset", 5)
        target = run_stub(rom)
        attach_flash(target)
        size = detect_flash_size(target)
        if not size or flash_size_bytes(size) < 1024 * 1024:
            parser.error("Bu yapı en az 1 MB flash belleği olan ESP-01 gerektiriyor")
        write_flash(target, [(0, data)], flash_size="keep", flash_mode="keep", flash_freq="keep")
        if target.flash_md5sum(0, len(data)) != md5(data).hexdigest():
            raise RuntimeError("Yazılan veri doğrulanamadı")
    print("Firmware doğrulandı. UART bağlantılarını ayırıp ESP-01'i normal modda yeniden başlat.")


if __name__ == "__main__":
    main()
