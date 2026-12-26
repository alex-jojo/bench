# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in dependency-ordered sequence to meet the required outputs, ensuring prerequisite constraints are satisfied.

## Possible Strategies
1. Inspect current state to identify missing components.
2. Install required dependencies (e.g., layout_ready) before preview_ready.
3. Install preview_ready and print_ready in sequence.
4. Submit once both outputs are confirmed.

## Retrieved Lessons
- **dependency-cu02-cu02-r12**: Preview requires layout_ready first.
- **dependency-cu02-cu02-r06**: Install only required components and submit immediately.

## Execution Checklist
1. **Inspect** available_outputs to confirm current state.
2. **Install layout_ready** if not already present (required for preview_ready).
3. **Install preview_ready** after layout_ready is confirmed.
4. **Install print_ready** after preview_ready is confirmed.
5. **Submit** when both preview_ready and print_ready are ready.

## Cautions
- Avoid installing components already ready to prevent image voiding.
- Ensure layout_ready is installed before preview_ready to satisfy dependencies.
- Verify work_units are available before installation.
- Do not install unrelated components beyond the required outputs.
- Submit only when both required outputs are confirmed.