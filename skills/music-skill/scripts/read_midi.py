import argparse
from typing import Optional

import pretty_midi


def read_midi(path: str, max_seconds: Optional[float]) -> None:
    pm = pretty_midi.PrettyMIDI(path)
    tempo = pm.estimate_tempo()

    print("=== MIDI INFO ===")
    print(f"file: {path}")
    print(f"tempo_estimate_bpm: {tempo:.2f}")
    print(f"duration_sec: {pm.get_end_time():.3f}")
    print(f"instruments: {len(pm.instruments)}")

    for idx, inst in enumerate(pm.instruments):
        notes = sorted(inst.notes, key=lambda n: (n.start, n.pitch))
        if max_seconds is not None:
            notes = [n for n in notes if n.start <= max_seconds]

        inst_name = pretty_midi.program_to_instrument_name(inst.program)
        drum_tag = " (drum)" if inst.is_drum else ""

        print("\n---")
        print(f"track: {idx}")
        print(f"name: {inst.name or '(unnamed)'}")
        print(f"program: {inst.program} ({inst_name}){drum_tag}")
        print(f"notes: {len(notes)}")

        for i, note in enumerate(notes, start=1):
            print(
                f"{i:04d} start={note.start:.4f} end={note.end:.4f} "
                f"dur={note.end - note.start:.4f} pitch={note.pitch} vel={note.velocity}"
            )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Read MIDI and print detailed note and timing info."
    )
    parser.add_argument("midi_file", help="Input MIDI file path")
    parser.add_argument(
        "max_seconds",
        nargs="?",
        type=float,
        default=None,
        help="Optional max start time in seconds (example: 30)",
    )
    args = parser.parse_args()
    read_midi(args.midi_file, args.max_seconds)


if __name__ == "__main__":
    main()
