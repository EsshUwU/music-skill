# MusicGen Skill

This project provides an AI agent skill for **procedural music generation** and **MIDI remixing/re-orchestration**. It utilizes Python to construct compositions note-by-note, allowing precise control over timing, velocity, articulation, and instrument layers. You can use it to generate representations of concepts (like an "LLM thought process") or create brand-new tracks from natural language prompts.

## System Prerequisites

To run this skill successfully, you will need the following system dependencies installed and accessible in your system's `PATH`:

*   **Python:** 3.8 or newer.
*   **FluidSynth:** Required to render MIDI files into high-quality WAV audio. (Can be installed via `apt` on Linux, `brew` on macOS, or via pre-compiled binaries for Windows).
*   **FFmpeg:** Required for audio format conversion (e.g., converting the generated `.wav` to `.mp3` or `.mp4`).

## Python Dependencies

Install the required Python packages using `pip`:

```bash
pip install pretty_midi numpy scipy mido pyfluidsynth
```

*Note: For the `pyfluidsynth` wrapper to function, the FluidSynth system library must be properly installed on your machine.*

## Soundfonts Setup

FluidSynth requires a SoundFont (`.sf2`) file to synthesize the MIDI notes into actual instrument-sounding audio. 

1. Create a `soundfonts/` directory in the root of this project.
2. Download an `.sf2` SoundFont file and place it in that directory.

**Recommended Free SoundFonts:**
*   **FluidR3_GM**: The best general-purpose General MIDI soundfont (~141 MB).
*   **GeneralUser GS**: A lighter, excellent alternative (~30 MB).
*   **MuseScore_General**: High-quality soundfont that ships with the MuseScore software.

## How It Works

The skill operates primarily via two workflows:

1.  **Create-Music:** Generates brand-new procedural compositions based on a text prompt. It handles section structure, harmony/chord progressions, melody development, and orchestration density—intelligently picking appropriate instruments for genres ranging from Cinematic Orchestral to Lo-Fi Chill Hip-Hop.
2.  **Remix-Music:** Re-orchestrates or rearranges an existing MIDI file. It preserves the rhythm and timing of the original while adding new layers, harmony, and instrument palettes.

### Output Structure
For each composition or remix request, a descriptive subfolder will be created. All generated scripts (e.g., `generate.py`), MIDI files (`.mid`), and final rendered audio outputs (`.wav`, `.mp3`) will be saved directly into that folder.
