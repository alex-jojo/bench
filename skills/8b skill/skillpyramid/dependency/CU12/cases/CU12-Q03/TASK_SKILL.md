# Print Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output while validating prerequisites and ensuring submission only when required outputs are fully available.

## Possible Strategies
1. Verify availability of prerequisite components (`glyph_ready`, `runtime_ready`) from starting stock
2. Install `install_print` to produce `print_ready` output
3. Submit installation when all required outputs are complete

## Retrieved Lessons
- **Targeted Installation**: Directly install `install_print` to produce `print_ready` as the required output (confirmed by trajectory)
- **Prerequisite Validation**: Ensure `glyph_ready` and `runtime_ready` are available before installation (already present in starting stock)
- **Single-Use Constraint**: Avoid reinstalling `print` after `print_ready` is already available
- **Submission Safety**: Only call `submit_installation` when `print_ready` is explicitly in `available_outputs`

## Execution Checklist
1. **Verify Starting Stock**: Confirm `glyph_ready` and `runtime_ready` are available (already present)
2. **Install Print Component**: Execute `install_print` to produce `print_ready`
3. **Validate Output**: Check `available_outputs` includes `print_ready` after installation
4. **Submit Installation**: Call `submit_installation` when all required outputs (only `print_ready`) are ready

## Cautions
- Installing `print` with missing prerequisites (e.g., `layout_ready`) will void the image
- Do not reinstall `print` after `print_ready` is already available
- Ensure `print_ready` is explicitly in `available_outputs` before submission
- Work units (11 remaining) and calls (13 remaining) are sufficient for this single installation

Current observations and environment feedback always override this skill.