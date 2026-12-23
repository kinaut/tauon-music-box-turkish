#!/usr/bin/env python3
"""Zero-dependency GNU gettext PO -> MO compiler for the Tauon Turkish locale pack."""

from __future__ import annotations

import argparse
import ast
import gettext
import pathlib
import struct
import sys


ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_PO = ROOT / "locale" / "tr" / "LC_MESSAGES" / "tauon.po"
DEFAULT_MO = ROOT / "locale" / "tr" / "LC_MESSAGES" / "tauon.mo"


def unquote_po(raw: str) -> str:
    """Decode a single PO double-quoted string literal."""
    raw = raw.strip()
    if not (raw.startswith('"') and raw.endswith('"')):
        raise ValueError(f"Expected quoted PO string, got: {raw!r}")
    return ast.literal_eval(raw)


def parse_po(po_path: pathlib.Path) -> dict[str, str]:
    """Parse msgid/msgstr entries from a UTF-8 PO file (no plural/msgctxt entries)."""
    entries: dict[str, str] = {}
    state: str | None = None
    msgid_parts: list[str] = []
    msgstr_parts: list[str] = []

    def flush() -> None:
        if state is None:
            return
        msgid = "".join(msgid_parts)
        msgstr = "".join(msgstr_parts)
        if msgid in entries:
            raise ValueError(f"Duplicate msgid in PO file: {msgid!r}")
        entries[msgid] = msgstr

    for lineno, raw_line in enumerate(po_path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            if not line and state == "msgstr":
                flush()
                state = None
                msgid_parts = []
                msgstr_parts = []
            continue
        if line.startswith("msgid "):
            if state == "msgstr":
                flush()
                msgid_parts = []
                msgstr_parts = []
            state = "msgid"
            msgid_parts.append(unquote_po(line[6:]))
        elif line.startswith("msgstr "):
            if state != "msgid":
                raise ValueError(f"Line {lineno}: unexpected msgstr before msgid")
            state = "msgstr"
            msgstr_parts.append(unquote_po(line[7:]))
        elif line.startswith('"'):
            if state == "msgid":
                msgid_parts.append(unquote_po(line))
            elif state == "msgstr":
                msgstr_parts.append(unquote_po(line))
            else:
                raise ValueError(f"Line {lineno}: unexpected continuation string")
        else:
            raise ValueError(f"Line {lineno}: unrecognized PO syntax: {line!r}")

    if state == "msgstr":
        flush()

    if "" not in entries:
        raise ValueError("PO file is missing the empty-string header entry.")
    return entries


def build_mo_bytes(catalog: dict[str, str]) -> bytes:
    """Serialize a catalog dictionary into GNU gettext little-endian binary .mo format."""
    keys = sorted(catalog.keys(), key=lambda s: s.encode("utf-8"))
    ids_bytes = [k.encode("utf-8") for k in keys]
    strs_bytes = [catalog[k].encode("utf-8") for k in keys]

    n = len(keys)
    key_table_offset = 28
    val_table_offset = key_table_offset + n * 8
    key_data_offset = val_table_offset + n * 8

    k_offsets: list[tuple[int, int]] = []
    k_blob = bytearray()
    for b in ids_bytes:
        k_offsets.append((len(b), key_data_offset + len(k_blob)))
        k_blob.extend(b)
        k_blob.append(0)

    val_data_offset = key_data_offset + len(k_blob)
    v_offsets: list[tuple[int, int]] = []
    v_blob = bytearray()
    for b in strs_bytes:
        v_offsets.append((len(b), val_data_offset + len(v_blob)))
        v_blob.extend(b)
        v_blob.append(0)

    header = struct.pack(
        "<IIIIIII",
        0x950412DE,  # GNU gettext magic (little-endian)
        0,           # format revision
        n,           # entry count
        key_table_offset,
        val_table_offset,
        0,           # hash table size
        0,           # hash table offset
    )

    out = bytearray(header)
    for length, offset in k_offsets:
        out.extend(struct.pack("<II", length, offset))
    for length, offset in v_offsets:
        out.extend(struct.pack("<II", length, offset))
    out.extend(k_blob)
    out.extend(v_blob)
    return bytes(out)


def verify_mo(mo_path: pathlib.Path, expected: dict[str, str]) -> None:
    """Round-trip check the compiled .mo file using Python's gettext module."""
    with mo_path.open("rb") as fh:
        tr = gettext.GNUTranslations(fh)
    mismatches = 0
    for k, v in expected.items():
        if k == "":
            continue
        if tr.gettext(k) != v:
            print(f"Mismatch for {k!r}: got {tr.gettext(k)!r}, expected {v!r}", file=sys.stderr)
            mismatches += 1
    if mismatches:
        raise SystemExit(f"Verification failed with {mismatches} mismatches.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile tauon.po into binary tauon.mo.")
    parser.add_argument("--po", type=pathlib.Path, default=DEFAULT_PO, help="Input .po path")
    parser.add_argument("--mo", type=pathlib.Path, default=DEFAULT_MO, help="Output .mo path")
    parser.add_argument("--check", type=pathlib.Path, default=None, help="Verify compiled output matches an existing .mo catalog")
    args = parser.parse_args()

    catalog = parse_po(args.po)
    mo_bytes = build_mo_bytes(catalog)
    args.mo.parent.mkdir(parents=True, exist_ok=True)
    args.mo.write_bytes(mo_bytes)
    verify_mo(args.mo, catalog)

    if args.check is not None:
        with args.check.open("rb") as fh:
            other_cat = {k: v for k, v in gettext.GNUTranslations(fh)._catalog.items()}
        if other_cat != catalog:
            diffs = [k for k in set(other_cat) | set(catalog) if other_cat.get(k) != catalog.get(k)]
            raise SystemExit(f"Catalog mismatch against {args.check}: {len(diffs)} diffs")
        byte_eq = args.check.read_bytes() == mo_bytes
        print(f"Check OK against {args.check} (catalog equal, byte-identical={byte_eq})")

    print(f"Compiled {args.mo} ({len(mo_bytes)} bytes, {len(catalog) - 1} translations + header)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
