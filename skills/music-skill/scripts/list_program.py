import argparse
from typing import Optional


def list_programs(
    sf2_path: str, bank_filter: Optional[int], contains: Optional[str]
) -> None:
    try:
        import fluidsynth
    except ImportError as exc:
        raise RuntimeError(
            "pyFluidSynth is required: pip install pyfluidsynth"
        ) from exc

    fs = fluidsynth.Synth()
    try:
        sfid = fs.sfload(sf2_path)
        print(f"Loaded soundfont: {sf2_path}")
        print("Available presets:")

        total = 0
        banks = [bank_filter] if bank_filter is not None else list(range(129))
        contains_l = contains.lower() if contains else None

        for bank in banks:
            for program in range(128):
                name = fs.sfpreset_name(sfid, bank, program)
                if not name:
                    continue
                if contains_l and contains_l not in name.lower():
                    continue
                total += 1
                print(f"Bank {bank:3} Program {program:3} -> {name}")

        print(f"\nTotal presets listed: {total}")
    finally:
        fs.delete()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="List available programs in an SF2 file."
    )
    parser.add_argument("sf2_file", help="Path to .sf2 soundfont")
    parser.add_argument("--bank", type=int, default=None, help="Optional bank filter")
    parser.add_argument(
        "--contains",
        default=None,
        help="Only show preset names containing this text",
    )
    args = parser.parse_args()
    list_programs(args.sf2_file, args.bank, args.contains)


if __name__ == "__main__":
    main()
