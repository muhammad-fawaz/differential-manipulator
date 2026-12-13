import time
import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("models/manipulator_sim.xml")
data = mujoco.MjData(model)

GEAR_RATIO = 2.0  # 2:1 pulley reduction

def set_differential(pitch_rad: float, roll_rad: float):
    # Mix pitch and roll into left/right motor commands
    data.ctrl[1] = GEAR_RATIO * (pitch_rad + roll_rad)  # M2_diff_left
    data.ctrl[2] = GEAR_RATIO * (pitch_rad - roll_rad)  # M3_diff_right

with mujoco.viewer.launch_passive(model, data) as viewer:
    start = time.time()
    while viewer.is_running():
        t = time.time() - start

        # Hold pitch at 0 rad (upright) and smoothly sweep roll from 0 to 2*pi (360 deg) over 4 seconds
        target_pitch = 0.0
        target_roll = 2 * np.pi * min(t / 4.0, 1.0)

        set_differential(target_pitch, target_roll)
        mujoco.mj_step(model, data)
        viewer.sync()
        time.sleep(model.opt.timestep)
