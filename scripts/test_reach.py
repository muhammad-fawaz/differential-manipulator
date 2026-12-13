import time
import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("models/manipulator_sim.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:
    start = time.time()
    while viewer.is_running():
        t = time.time() - start
        target_motor = 3.14 * min(t / 3.0, 1.0)
        data.ctrl[1] = target_motor
        data.ctrl[2] = target_motor
        
        mujoco.mj_step(model, data)
        viewer.sync()
        
        if int(t * 100) % 50 == 0:
            print(f"t={t:.2f}s | Pitch={data.qpos[1]:.2f} rad | Torques (Nm): {np.round(data.actuator_force, 2)}")
        
        time.sleep(model.opt.timestep)
