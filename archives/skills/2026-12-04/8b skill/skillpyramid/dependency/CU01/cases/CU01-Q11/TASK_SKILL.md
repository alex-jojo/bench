# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `preview_ready` and `print_ready` components using available tools, verify prerequisite availability from starting_stock, and submit when both outputs are ready.

## Possible Strategies
1. Confirm `runtime_ready` is already available from starting_stock.
2. Install `preview_ready` using `install_preview` tool.
3. Install `print_ready` using `install_print` tool.
4. Submit installation when both required outputs are complete.

## Retrieved Lessons
- **runtime-installation**: `runtime_ready` is already present in starting_stock, eliminating the need for reinstallation.
- **dependency-cu01-cu01-r12**: `preview_ready` requires `runtime_ready` (already satisfied).
- **dependency-cu01-cu01-r02**: `print_ready` may require `runtime_ready` (already satisfied).

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `runtime_ready` is in `available_outputs` (already present in starting_stock).
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`. 
   - Verify `preview_ready` appears in `available_outputs` via `inspect`.
3. **Install Print**: Execute `install_print` to produce `print_ready`. 
   - Verify `print_ready` appears in `available_outputs` via `inspect`.
4. **Submit Installation**: Use `submit_installation` when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **No Additional Prerequisites**: Assume no further dependencies beyond `runtime_ready` (already satisfied).
- **Single-Use Installation**: Avoid reinstalling components already in `available_outputs` to prevent voiding the image.
- **Resource Management**: Each installation consumes 1 work unit (total 2 units used, leaving 9 work units remaining).

Current observations and environment feedback always override this skill.