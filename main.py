"""A reusable formula for keeping one animated character on model.

The idea is simple: freeze everything that defines the character --
look, outfit, palette, voice, and finishing settings -- into a fixed
anchor block, then reuse that block verbatim in every prompt. Only the
action changes from shot to shot, so the character cannot drift into a
new outfit, a new face, or a new voice halfway through a sequence. A
short consistency gate catches the drift that still slips through, and
a small fix list maps each common failure to one concrete repair.
"""

import os

ENTRY = """LOCK-LOOK: paste anchor in every prompt; change [ACTION].
1 ANCHOR: sheet front/side/back, 6 expressions, 4 poses. "Moss, green frog 3 heads tall, cream belly, gold tooth, red scarf, satchel, cel shading." Palette/outfit fixed; LoRA (20 crops)/IP-Adapter 0.75; lock model+seed.
2 SHOT: "[ANCHOR] [ACTION+expression], [SET], [shot], [camera], [light]; negative: new outfit, extra fingers, morph." E.g. "[ANCHOR] Moss waves, worried, rainy market, medium shot, push-in, lanterns; negative: as above." Approve still, then video 4-6s; chain last frame onward; cut on action, match eyeline.
3 VOICE: one cloned/preset voice, fixed pitch/pace; dialogue first, lip-sync to audio (<80ms); ambience -28dB, music -18dB ducked, SFX on contact.
4 GATE: tooth/scarf/satchel/belly match sheet or regen (max 3x, raise ref weight); still wrong, simplify action.
5 FINISH: denoise>deflicker>24fps>2x upscale; 1080x1920 CRF18, AAC 48kHz, -14 LUFS.
FIX: flicker=deflicker first; outfit swap=seed+1; lips=re-time audio."""


def write_entry(text, path="/output/entry.txt"):
    """Write the entry text to disk, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    """Save the entry, then show it along with its character count."""
    write_entry(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
