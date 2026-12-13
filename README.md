# Manipulators 6DoF Project (Project Name Here)

## Initial setup

### 1. Git clone the project

```bash
git clone <git-url>
cd <repo_name>
```

### 2. Install dependencies and set up the virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. From the base folder <dir_name>/ run this command

```bash
python -m mujoco.viewer --mjcf=models/manipulator_sim.xml
```
---

## How to test out the scripts

from the base folder <dir_name>/, run:

```bash
python scripts/<script_name>.py
```