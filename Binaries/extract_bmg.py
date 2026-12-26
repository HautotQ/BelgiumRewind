from pathlib import Path
import struct

source = Path("ConfigRT.pul")
data = source.read_bytes()

if data[:4] != b"PULS":
    raise ValueError("Signature PULS absente : fichier inattendu")

# Recherche de l'offset BMG dans l'en-tête
offsets = [
    struct.unpack_from(">I", data, 0x10)[0],
    struct.unpack_from("<I", data, 0x10)[0],
]

bmg_offset = next(
    (offset for offset in offsets
     if 0 <= offset + 12 <= len(data)
     and data[offset:offset + 8] == b"MESGbmg1"),
    None
)

if bmg_offset is None:
    raise ValueError("BMG introuvable à l'offset indiqué")

# Taille du BMG, stockée en big-endian à +0x08
bmg_size = struct.unpack_from(">I", data, bmg_offset + 8)[0]

bmg = data[bmg_offset:bmg_offset + bmg_size]

if len(bmg) != bmg_size:
    raise ValueError("BMG incomplet")

Path("ConfigRT.bmg").write_bytes(bmg)

print(f"BMG extrait : offset 0x{bmg_offset:X}")
print(f"Taille : {bmg_size} octets")
print("Fichier créé : ConfigCT.bmg")
