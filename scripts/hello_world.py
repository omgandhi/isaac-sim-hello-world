"""Minimal Isaac Sim standalone hello world example."""

import argparse

from omni.isaac.kit import SimulationApp


def parse_args():
    parser = argparse.ArgumentParser(description="Run an Isaac Sim hello world scene.")
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run without opening the Isaac Sim UI.",
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=240,
        help="Number of simulation frames to run.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    simulation_app = SimulationApp({"headless": args.headless})

    import numpy as np
    from omni.isaac.core import World
    from omni.isaac.core.objects import DynamicCuboid

    world = World(stage_units_in_meters=1.0)
    world.scene.add_default_ground_plane()

    cube = world.scene.add(
        DynamicCuboid(
            prim_path="/World/hello_cube",
            name="hello_cube",
            position=np.array([0.0, 0.0, 1.0]),
            size=0.5,
            color=np.array([0.1, 0.7, 1.0]),
        )
    )

    world.reset()
    print("Hello, Isaac Sim! Running a short simulation...")

    for frame in range(args.steps):
        world.step(render=not args.headless)
        if frame % 60 == 0:
            position, _ = cube.get_world_pose()
            print(f"frame={frame:04d} cube_z={position[2]:.3f}")

    simulation_app.close()


if __name__ == "__main__":
    main()
