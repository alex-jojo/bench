# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output using available prerequisites from starting_stock and submit when complete.

## Possible Strategies
1. Verify `glyph_ready` and `runtime_ready` are available from starting_stock
2. Install Print component using `install_print` tool
3. Submit installation when `print_ready` is achieved

## Retrieved Lessons
- **Prerequisite Validation**: `install_print` requires `runtime_ready` (already in starting_stock) and may depend on `glyph_ready` (also in starting_stock). No additional components are needed for this task.
- **Single-Use Constraint**: Installing `print_ready` with missing prerequisites would void the image, but all required components are already available.
- **Work Unit Management**: 11 work units are available, sufficient for this single installation.

## Execution Checklist
1. **Initial Inspection**: Use `inspect` to confirm `glyph_ready` and `runtime_ready` are in `available_outputs` (already guaranteed by starting_stock)
2. **Install Print**: Execute `install_print` to produce `print_ready`
3. **Final Submission**: Use `submit_installation` when `print_ready` is confirmed in `available_outputs`

## Cautions
- No missing prerequisites exist in starting_stock
- No additional components need installation for this task
- Remaining calls (13) allow for inspection and submission without risk of exceeding limits
- Direct installation of `print_ready` is valid as no dependency chain extends beyond starting_stock components

Current observations and environment feedback always override this skill.