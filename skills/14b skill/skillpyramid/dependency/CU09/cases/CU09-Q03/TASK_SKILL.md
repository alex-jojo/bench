# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) on a workstation with existing glyph_ready and runtime_ready, using minimal calls and ensuring no image voiding.

## Possible Strategies
1. Verify current available outputs and resources using inspect.
2. Install Print component if prerequisites are satisfied (assumed to be minimal based on existing runtime_ready and glyph_ready).
3. Submit immediately upon achieving print_ready.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Verify prerequisites before installation and reuse existing outputs (runtime_ready, glyph_ready) to avoid redundant work.
- **dependency-cu09-cu09-r08**: Submit immediately after required output (print_ready) is confirmed to avoid unnecessary installations and resource waste.
- **dependency-cu09-cu09-r16**: Be cautious of potential dependencies (e.g., print_ready might require other components, though not explicitly stated in this task).

## Execution Checklist
1. **Inspect** the current state to confirm available outputs (glyph_ready, runtime_ready) and remaining resources (11 work units, 13 calls).
2. **Install Print** using `install_print` only if no unmet prerequisites are detected (based on current knowledge, no explicit dependencies are listed for print_ready).
3. **Submit** via `submit_installation` immediately when print_ready is confirmed in available_outputs.

## Cautions
- Installing Print may require unlisted prerequisites not present in starting_stock; use inspect to confirm before installation.
- Work units are limited (11 available); avoid redundant installations that could exhaust resources.
- Submission must occur only when print_ready is explicitly confirmed in available_outputs to prevent voiding the image.

Current observations and environment feedback always override this skill.