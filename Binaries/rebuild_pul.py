from pathlib import Path
import struct

pul_path = Path("ConfigRT.pul")
bmg_path = Path("ConfigRT.bmg")
output_path = Path("ConfigRT_modified.pul")

pul = bytearray(pul_path.read_bytes())
bmg = bmg_path.read_bytes()

# Lire l'offset du BMG dans l'en-tête PUL
bmg_offset = struct.unpack_from(">I", pul, 0x10)[0]

# Vérifier la signature BMG
if pul[bmg_offset:bmg_offset + 8] != b"MESGbmg1":
    raise ValueError("Signature BMG invalide")

# Lire la taille du BMG original
original_size = struct.unpack_from(">I", pul, bmg_offset + 8)[0]

print(f"Offset BMG : 0x{bmg_offset:X}")
print(f"Taille originale : {original_size}")
print(f"Taille modifiée : {len(bmg)}")

# Vérifier les tailles
if len(bmg) != original_size:
    raise ValueError("Les tailles sont différentes !")

# Vérifier la signature du nouveau BMG
if bmg[:8] != b"MESGbmg1":
    raise ValueError("Le fichier modifié n'est pas un BMG valide")

# Remplacer uniquement le BMG
pul[bmg_offset:bmg_offset + original_size] = bmg

output_path.write_bytes(pul)

print(f"\nFichier créé : {output_path}")
print("Les autres données du PUL ont été conservées.")
