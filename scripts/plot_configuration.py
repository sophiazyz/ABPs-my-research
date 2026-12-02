from pathlib import Path
import gsd.hoomd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. 路径配置
# ==========================================

# 当前脚本所在目录
SCRIPT_DIR = Path(__file__).resolve().parent

# 作者仓库的位置
REPO_DIR = SCRIPT_DIR.parents[1] / "ABPs"

# 样例 GSD 文件
gsd_path = (
    REPO_DIR
    / "test"
    / "sample_sim"
    / "random_pa80_pb500_phi60_eps1.0_xa0.5_pNum50000_dtau1.0e-06.gsd"
)

# ==========================================
# 2. 读取 GSD 数据
# ==========================================

print("Reading:", gsd_path)

with gsd.hoomd.open(str(gsd_path), "r") as traj:
    frame = traj[-1]

positions = frame.particles.position
type_ids = frame.particles.typeid
type_names = frame.particles.types

Lx, Ly = frame.configuration.box[:2]

print("Particle types:", type_names)
print("Particle counts:", np.unique(type_ids, return_counts=True))
print("Particles:", frame.particles.N)
print("Simulation step:", frame.configuration.step)

# ==========================================
# 3. 绘制粒子构型
# ==========================================

fig, ax = plt.subplots(figsize=(8, 8))

for type_id, type_name in enumerate(type_names):
    mask = type_ids == type_id

    ax.scatter(
        positions[mask, 0],
        positions[mask, 1],
        s=0.5,
        alpha=0.8,
        label=type_name,
        rasterized=True
    )

ax.set_xlim(-Lx / 2, Lx / 2)
ax.set_ylim(-Ly / 2, Ly / 2)
ax.set_aspect("equal")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title(f"Binary ABPs Configuration (Step {frame.configuration.step})")
ax.legend(markerscale=8)

plt.tight_layout()

# ==========================================
# 4. 保存图片
# ==========================================

OUTPUT_DIR = SCRIPT_DIR.parent / "results" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "first_configuration.png"

plt.savefig(output_path, dpi=300)
plt.show()

print("Saved:", output_path)