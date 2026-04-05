# Isaac Sim Hello World
Minimal starter repo for learning Isaac Sim with a standalone Python script.

## What this includes
- A standalone script (`scripts/hello_world.py`) that:
  - starts Isaac Sim,
  - creates a world with a ground plane,
  - spawns one dynamic cube,
  - steps the simulation and prints basic state.

## Prerequisites
- Isaac Sim installed locally (recommended via NVIDIA Omniverse Launcher or NVIDIA Isaac Sim install docs).

## Run
1. Set your Isaac Sim installation path:
   - macOS/Linux example:
     - `export ISAAC_SIM_PATH=/path/to/isaac-sim`
2. From this repo, run:
   - GUI mode:
     - `$ISAAC_SIM_PATH/python.sh scripts/hello_world.py --steps 240`
   - Headless mode:
     - `$ISAAC_SIM_PATH/python.sh scripts/hello_world.py --headless --steps 240`

## Next steps
- Add more objects to `scripts/hello_world.py`.
- Try sensors (camera/lidar) and save outputs.
- Build a custom task using `World` and scene utilities.
