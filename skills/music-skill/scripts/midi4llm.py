import argparse
from typing import Optional

import pretty_midi

STEP_RESOLUTION = 4


def note_to_step(note_start_sec: float, bpm: float) -> int:
    beat = note_start_sec * bpm / 60.0
    return round(beat * STEP_RESOLUTION)


def convert(path: str, max_seconds: Optional[float]) -> None:
    pm = pretty_midi.PrettyMIDI(path)
    bpm = pm.estimate_tempo()

    print("MIDI_LLM_V2")
    print(f"FILE {path}")
    print(f"BPM {bpm:.4f}")
    print("STEP_UNIT 1/16_BEAT")
    print(f"INSTRUMENTS {len(pm.instruments)}")

    for idx, inst in enumerate(pm.instruments):
        notes = sorted(inst.notes, key=lambda n: (n.start, n.pitch))
        if max_seconds is not None:
            notes = [n for n in notes if n.start <= max_seconds]
        if not notes:
            continue

        instrument_name = pretty_midi.program_to_instrument_name(inst.program)

        melody_notes = []
        rhythm_steps = []
        start_steps = []
        durations = []

        prev_step = None
        for note in notes:
            step = note_to_step(note.start, bpm)
            end_step = note_to_step(note.end, bpm)

            melody_notes.append(note.pitch)
            start_steps.append(step)
            durations.append(max(1, end_step - step))

            if prev_step is None:
                rhythm_steps.append(step)
            else:
                rhythm_steps.append(step - prev_step)
            prev_step = step

        print("\n---")
        print(f"TRACK {idx}")
        print(f"NAME {inst.name or '(unnamed)'}")
        print(f"PROGRAM {inst.program}")
        print(f"PROGRAM_NAME {instrument_name}")
        print(f"IS_DRUM {int(inst.is_drum)}")
        print(f"NOTE_COUNT {len(melody_notes)}")
        print("MELODY_NOTES " + " ".join(map(str, melody_notes)))
        print("START_STEPS " + " ".join(map(str, start_steps)))
        print("RHYTHM_STEPS " + " ".join(map(str, rhythm_steps)))
        print("DURATION_STEPS " + " ".join(map(str, durations)))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert MIDI into an LLM-friendly timing and pitch format."
    )
    parser.add_argument("midi_file", help="Input MIDI file")
    parser.add_argument(
        "max_seconds",
        nargs="?",
        type=float,
        default=None,
        help="Optional cutoff time in seconds",
    )
    args = parser.parse_args()
    convert(args.midi_file, args.max_seconds)


if __name__ == "__main__":
    main()
