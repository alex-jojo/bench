# Export Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (producing `export_ready`) on a workstation where `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` are already available in the starting stock.

## Possible Strategies
1. Verify that `runtime_ready` is already present in the starting stock.
2. Install the Export component directly (no additional dependencies are required for this task).
3. Submit the work order once `export_ready` is confirmed.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms that `runtime_ready` is already available in the starting stock, satisfying the foundational dependency for all component installations.
- **dependency-cu02-cu02-r08**: Suggests that while `layout_ready` might be a potential dependency for other components, it is not required for Export in this specific task.
- **dependency-cu02-cu02-r01**: Indicates that Export might have a sequence of dependencies, but this task only requires `runtime_ready` and the starting_stock already satisfies this.

## Execution Checklist
1. **Inspect** the available outputs to confirm `runtime_ready` is already present (as stated in `starting_stock`).
2. **Install Export** using the `install_export` tool to produce `export_ready`.
3. **Submit** the work order using `submit_installation` once `export_ready` is confirmed in the available outputs.

## Cautions
- Do not attempt to install components with unverified prerequisites (e.g., `layout_ready`, `pdf_ready`) unless explicitly required for `export_ready`.
- Confirm that no resource constraints (e.g., `work_units`, `release_candidates`) are exhausted before installation.
- If `export_ready` fails to appear after installation, inspect for missing prerequisites or resource conflicts.

Current observations and environment feedback always override this skill.