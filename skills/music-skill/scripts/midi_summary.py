import argparse

import pretty_midi


def summarize(path: str) -> None:
    pm = pretty_midi.PrettyMIDI(path)

    print("=== MIDI SUMMARY ===")
    print(f"file: {path}")
    print(f"tempo_estimate_bpm: {pm.estimate_tempo():.2f}")
    print(f"duration_sec: {pm.get_end_time():.3f}")
    print(f"instruments: {len(pm.instruments)}")

    total_notes = 0
    for idx, inst in enumerate(pm.instruments):
        notes = inst.notes
        total_notes += len(notes)
        if notes:
            min_pitch = min(n.pitch for n in notes)
            max_pitch = max(n.pitch for n in notes)
            start = min(n.start for n in notes)
            end = max(n.end for n in notes)
        else:
            min_pitch = max_pitch = start = end = 0

        name = pretty_midi.program_to_instrument_name(inst.program)
        print("\n---")
        print(f"track: {idx}")
        print(f"name: {inst.name or '(unnamed)'}")
        print(f"program: {inst.program} ({name})")
        print(f"is_drum: {int(inst.is_drum)}")
        print(f"note_count: {len(notes)}")
        print(f"pitch_range: {min_pitch}..{max_pitch}")
        print(f"time_range_sec: {start:.3f}..{end:.3f}")

    print(f"\nTOTAL_NOTES {total_notes}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print compact MIDI structure summary."
    )
    parser.add_argument("midi_file", help="Input MIDI path")
    args = parser.parse_args()
    summarize(args.midi_file)


if __name__ == "__main__":
    main()
