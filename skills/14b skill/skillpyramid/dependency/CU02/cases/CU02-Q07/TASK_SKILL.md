# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a workstation with both Export and Print components ready for use by installing them in sequence after ensuring foundational dependencies are met.

## Possible Strategies
1. Install foundational Runtime component first (required for all component installations).
2. Install Export component directly if no prerequisites are explicitly required.
3. Install Print component directly if no prerequisites are explicitly required.
4. Submit when both export_ready and print_ready are confirmed.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms Runtime must be installed first as a foundational dependency for all components.
- **dependency-cu02-cu02-r14**: Indicates Print can be installed directly after Runtime without intermediate dependencies.
- **dependency-cu02-cu02-r01**: Highlights potential Export dependencies, but task instructions allow focusing only on required outputs.

## Execution Checklist
1. **Inspect** to confirm no components are preloaded (starting_stock has no ready outputs).
2. **Install Runtime** if not already ready (`runtime_ready`).
3. **Install Export** if not already ready (`export_ready`).
4. **Install Print** if not already ready (`print_ready`).
5. **Inspect** to confirm both `export_ready` and `print_ready` are available.
6. **Submit** when both required outputs are ready.

## Cautions
- Never reinstall components that are already ready (voids the image).
- Verify prerequisites via `inspect` before installation.
- Submit only when both export_ready and print_ready are confirmed simultaneously.
- Avoid installing unrelated components (e.g., Font, Layout) unless explicitly required by the task.

Current observations and environment feedback always override this skill.