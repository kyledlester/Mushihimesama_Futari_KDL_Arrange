#!/usr/bin/env python3
"""Build Mushihime-Sama Futari KDL Arrange from your own Futari Ver 1.5 ROM set.

usage:  python make_kdl.py <your futari15 zip or folder> [output folder]

Needs Python 3 only.  Finds the right files by checksum (file names inside the zip do not
matter), applies the IPS patches next to this script, checks every result byte for byte
against the expected CRC32, and writes:
  futari15kdl.zip  - for MiSTer (ikacore_CV1k) with the included .mra
  futari15.zip     - the same files under MAME's names, for MAME (it will warn about checksums)
"""
import os, sys, zipfile, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
# name in the output: (CRC32 of your original file, CRC32 of the patched file, patch or None)
FILES = {
    'futari15_u2': (0xb9eae1fc, 0xb9eae1fc, None),
    'futari15_u4': (0xe8c5f128, 0x1d497e3d, 'futari15_u4.ips'),
    'u23': (0x39f1e1f4, 0xaa496458, 'u23.ips'),
    'u24': (0xc631a766, 0xcdb91d24, 'u24.ips'),
}


def apply_ips(data, patch):
    if patch[:5] != b"PATCH":
        raise SystemExit("not an IPS file")
    out = bytearray(data); k = 5
    while patch[k:k + 3] != b"EOF":
        off = int.from_bytes(patch[k:k + 3], "big"); size = int.from_bytes(patch[k + 3:k + 5], "big"); k += 5
        if size:
            chunk = patch[k:k + size]; k += size
        else:                                       # RLE record
            run = int.from_bytes(patch[k:k + 2], "big"); chunk = patch[k + 2:k + 3] * run; k += 3
        if off + len(chunk) > len(out):
            out.extend(b"\0" * (off + len(chunk) - len(out)))
        out[off:off + len(chunk)] = chunk
    return bytes(out)


def read_set(path):
    """all files of a zip or folder, keyed by CRC32"""
    found = {}
    if os.path.isdir(path):
        for root, _, names in os.walk(path):
            for n in names:
                p = os.path.join(root, n)
                if os.path.getsize(p) in (2097152, 4194304, 138412032):
                    d = open(p, "rb").read(); found[zlib.crc32(d) & 0xFFFFFFFF] = d
    else:
        with zipfile.ZipFile(path) as z:
            want = {v[0] for v in FILES.values()}
            for i in z.infolist():
                if (i.CRC & 0xFFFFFFFF) in want:
                    found[i.CRC & 0xFFFFFFFF] = z.read(i)
    return found


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(out, exist_ok=True)
    have = read_set(src)
    result = {}
    for name, (crc_in, crc_out, ips) in FILES.items():
        if crc_in not in have:
            raise SystemExit("missing %s (CRC32 %08x) - you need the MAME 'futari15' set (Ver 1.5, 2006/12/8 MASTER VER 1.54)" % (name, crc_in))
        data = have[crc_in]
        if ips:
            path = next((q for q in (os.path.join(HERE, "patches", ips), os.path.join(HERE, ips)) if os.path.exists(q)), None)
            if not path:
                raise SystemExit("patch file %s not found next to make_kdl.py or in patches/" % ips)
            data = apply_ips(data, open(path, "rb").read())
        got = zlib.crc32(data) & 0xFFFFFFFF
        if got != crc_out:
            raise SystemExit("%s: result CRC32 %08x, expected %08x - wrong input set or damaged patch" % (name, got, crc_out))
        result[name] = data
        print("%-12s ok  %08x" % (name, got))
    for zname in ("futari15kdl.zip", "futari15.zip"):
        with zipfile.ZipFile(os.path.join(out, zname), "w", zipfile.ZIP_DEFLATED) as z:
            for name, data in result.items():
                z.writestr(name, data)
        print("wrote", os.path.join(out, zname))
    print("MiSTer: copy futari15kdl.zip to games/mame and the .mra to _Arcade.")


if __name__ == "__main__":
    main()
