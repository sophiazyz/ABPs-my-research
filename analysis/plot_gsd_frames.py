import os
import gsd.hoomd
import numpy as np
import matplotlib.pyplot as plt

filename = (
    "../simulations/"
    "random_init_test_003_runFor10.0.gsd"
)

output_dir = "../figures/random_init_test_003"
os.makedirs(output_dir, exist_ok=True)

with gsd.hoomd.open(filename, mode="r") as traj:

    n_frames = len(traj)

    # Plot all frames
    for frame_idx in range(n_frames):

        frame = traj[frame_idx]

        pos = frame.particles.position
        typeid = frame.particles.typeid

        box = frame.configuration.box
        Lx, Ly = box[0], box[1]

        fig, ax = plt.subplots(figsize=(7, 7))

        mask_A = typeid == 0
        mask_B = typeid == 1

        ax.scatter(
            pos[mask_A, 0],
            pos[mask_A, 1],
            s=5,
            color="#2878B5",
            label="A",
            alpha=0.8
        )

        ax.scatter(
            pos[mask_B, 0],
            pos[mask_B, 1],
            s=5,
            color="#E67E22",
            label="B",
            alpha=0.8
        )

        ax.set_xlim(-Lx / 2, Lx / 2)
        ax.set_ylim(-Ly / 2, Ly / 2)
        ax.set_aspect("equal")

        ax.set_title(
            f"Frame {frame_idx} | "
            f"Timestep {frame.configuration.step}"
        )

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.legend(markerscale=2)

        plt.tight_layout()

        plt.savefig(
            f"{output_dir}/frame_{frame_idx:03d}.png",
            dpi=180
        )

        plt.close()

print(f"Saved {n_frames} frames to {output_dir}")

