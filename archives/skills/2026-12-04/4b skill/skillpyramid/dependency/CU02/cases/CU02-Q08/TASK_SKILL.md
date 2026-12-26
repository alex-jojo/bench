# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to fulfill the workstation's operational requirements, leveraging existing starting_stock components and available work units.

## Possible Strategies
1. **Inspect** the current state to confirm the availability of required outputs.
2. **Install** the Export component if not already ready.
3. **Install** the Print component if not already ready.
4. **Submit** the installation once both outputs are confirmed.

## Retrieved Lessons
- Use the installation-sequence-with-dependency-constraints skill for ordered component installation when dependencies exist.
- Avoid redundant installations of already-ready components.
- Ensure work units are allocated efficiently to minimize calls.

## Execution Checklist
1. **Inspect** the current available_outputs to verify that `export_ready` and `print_ready` are not already present.
2. **Install Export** using `install_export` if it is not ready (confirmed via inspection).
3. **Install Print** using `install_print` if it is not ready (confirmed via inspection).
4. **Submit** the installation using `submit_installation` once both `export_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- **Do not install components already present in starting_stock** (e.g., `runtime_ready`, `font_ready`, etc.).
- **Ensure prerequisites are met** before installing any component; failing to do so voids the image.
- **Monitor work units** to avoid exceeding the limit (11 work units available).
- **Submit only when both required outputs are confirmed** to avoid invalid actions.

Current observations and environment feedback always override this skill.