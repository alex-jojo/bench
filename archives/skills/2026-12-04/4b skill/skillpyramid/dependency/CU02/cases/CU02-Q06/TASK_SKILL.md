# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in dependency-ordered sequence to achieve the required outputs (`export_ready`, `preview_ready`, `print_ready`), respecting resource constraints and prerequisite dependencies.

## Possible Strategies
1. **Inspect current state** to confirm missing components and dependencies.
2. **Install layout_ready** first (prerequisite for preview_ready).
3. **Install preview_ready** after layout_ready.
4. **Install export_ready** and **print_ready** next.
5. **Submit** when all required outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu02-cu02-r12**: Preview requires layout_ready to be installed first.
- **dependency-cu02-cu02-r06**: Install only required components and submit immediately.
- **dependency-cu02-cu02-r11**: Use structured dependency sequences for preview_ready.
- **dependency-cu02-cu02-r08**: Enforce prerequisite constraints during installation.

## Execution Checklist
1. **Inspect** the current state to confirm missing components and dependencies.
2. **Install layout_ready** if not already present (required for preview_ready).
3. **Install preview_ready** after layout_ready is confirmed as ready.
4. **Install export_ready** (no dependencies listed in tools).
5. **Install print_ready** (no dependencies listed in tools).
6. **Submit** the installation when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

## Cautions
- **Dependency Check**: Ensure layout_ready is installed before preview_ready to avoid failure.
- **Resource Management**: Use work units efficiently; avoid installing components already ready.
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.
- **Order Constraints**: Install components in dependency order to prevent irreversible voiding.
- **Submission**: Submit only when all required outputs are confirmed as ready.