"""Milo Rain Lantern Formula v3 - make.fun entry text generator.

Writes the final entry text (a scene-locked animation formula) to
$OUTPUT_DIR/entry.txt (default /output). Standard library only, no
network access, deterministic: the same input always yields the same
output file byte for byte.
"""

import os
import sys

_FORMULA = "MILO FORMULA: LOCK-A + LOCK-B + HERO + ACTION + CAMERA + LIGHT + SOUND."
_LOCKS = """LOCK-A CAT (verbatim): 'Milo, plump orange tabby #E8823A, cream chest, green eyes, white socks, navy collar, brass bell, body:head 1.6:1.'
LOCK-B SET (verbatim): 'Wet 1950s cobbles, teal dusk #0E3A3A, one rain lantern, amber #FFB347.'"""
_HERO = "HERO: one frame, seed 77, image-to-video ref all scenes."
_SCENES = """S1 0-8s: Milo hunched under awning, rain. Wide, static, motion 3.
S2 8-18s: Milo touches lantern, glow rises, rim-light. Close-up push-in, motion 4.
S3 18-30s: lantern floats, amber vs teal. Dolly-in, motion 4.
S4 30-45s: Milo walks under lantern, street glows. Crane back, motion 5."""
_SOUND = "SOUND (45s bed, no dialogue): rain -12dB; hum 120Hz sine -18dB S2-S4 unbroken; cello D minor, 72 BPM; purr S4."
_TOOLS = "TOOLS: Midjourney v6.1 --ar 16:9 --seed 77 --style raw; Runway Gen-4; DaVinci, LUT teal/amber, -14 LUFS, 24fps."
_QC = "QC: check each scene vs hero - design, lantern amber, rain continuity. Drift? Re-roll first frame, seed 77."


def build_entry_text():
    """Assemble the entry text from its sections, in bounty order."""
    return "\n".join([_FORMULA, _LOCKS, _HERO, _SCENES, _SOUND, _TOOLS, _QC])


ENTRY_TEXT = build_entry_text()


def check_text(text):
    """Validate entry text: non-empty, 1-1000 chars, at most 1000 UTF-8 bytes."""
    if not isinstance(text, str):
        return False, "not a string"
    if not text:
        return False, "empty text"
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    if n_chars < 1 or n_chars > 1000:
        return False, "char count out of range: %d" % n_chars
    if n_bytes > 1000:
        return False, "byte count out of range: %d" % n_bytes
    return True, "ok (%d chars, %d bytes UTF-8)" % (n_chars, n_bytes)


def main():
    ok, msg = check_text(ENTRY_TEXT)
    if not ok:
        print("check_text FAILED: " + msg, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print("wrote %s (%s)" % (path, msg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
