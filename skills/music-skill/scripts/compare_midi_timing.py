import argparse

import pretty_midi


def extract_note_timing(pm: pretty_midi.PrettyMIDI):
    rows = []
    for track_idx, inst in enumerate(pm.instruments):
        for note in inst.notes:
            rows.append((track_idx, note.pitch, note.start, note.end))
    rows.sort(key=lambda x: (x[0], x[2], x[1], x[3]))
    return rows


def compare_timing(original: str, remix: str, tolerance: float) -> int:
    a = extract_note_timing(pretty_midi.PrettyMIDI(original))
    b = extract_note_timing(pretty_midi.PrettyMIDI(remix))

    if len(a) != len(b):
        print(f"FAIL: note count mismatch original={len(a)} remix={len(b)}")
        return 1

    mismatches = 0
    for i, (na, nb) in enumerate(zip(a, b), start=1):
        ta = (na[2], na[3])
        tb = (nb[2], nb[3])
        if abs(ta[0] - tb[0]) > tolerance or abs(ta[1] - tb[1]) > tolerance:
            mismatches += 1
            print(
                f"mismatch #{mismatches} at note {i}: "
                f"orig(start={ta[0]:.6f}, end={ta[1]:.6f}) "
                f"remix(start={tb[0]:.6f}, end={tb[1]:.6f})"
            )

    if mismatches:
        print(f"FAIL: timing mismatches={mismatches} tolerance={tolerance}")
        return 1

    print(f"PASS: all note start/end timings match within tolerance={tolerance}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare note start/end timing between original and remix MIDI."
    )
    parser.add_argument("original_midi", help="Original MIDI")
    parser.add_argument("remix_midi", help="Remix MIDI")
    parser.add_argument(
        "--tolerance",
        type=float,
        default=1e-4,
        help="Allowed absolute timing difference in seconds",
    )
    args = parser.parse_args()
    raise SystemExit(
        compare_timing(args.original_midi, args.remix_midi, args.tolerance)
    )


if __name__ == "__main__":
    main()
