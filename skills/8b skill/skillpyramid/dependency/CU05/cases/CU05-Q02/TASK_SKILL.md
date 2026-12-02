# Export Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` component and submit the workstation when all prerequisites are met, ensuring efficient use of work units and avoiding irreversible installation failures.

## Possible Strategies
1. Verify `runtime_ready` is available from starting stock
2. Install `layout_ready` as a prerequisite for `export_ready` (per dependency-cu05-cu05-r02)
3. Install `export_ready` using `install_export` tool
4. Submit installation when all required outputs are confirmed

## Retrieved Lessons
- **dependency-cu05-cu05-r02**: `export_ready` requires both `runtime_ready` and `layout_ready` as prerequisites
- **runtime-installation**: Ensure `runtime_ready` is installed before any dependent components
- **dependency-cu05-cu05-r05**: Installing components with missing prerequisites voids the image

## Execution Checklist
1. **Check runtime availability**: Use `inspect` to confirm `runtime_ready` is in `available_outputs` (already present in starting_stock)
2. **Install layout_ready**: Execute `install_layout` to produce `layout_ready` (required by export)
3. **Verify layout installation**: Confirm `layout_ready` appears in `available_outputs` after installation
4. **Install export_ready**: Execute `install_export` to produce `export_ready`
5. **Final verification**: Use `inspect` to confirm `export_ready` is available
6. **Submit installation**: Execute `submit_installation` when all required outputs are ready

## Cautions
- **Prerequisite validation**: Installing `export_ready` without `layout_ready` will void the image
- **Work unit management**: Each installation consumes 1 work unit (11 available)
- **Single-use installation**: Installing components already present will void the image
- **Submission timing**: Only submit when all required outputs (`export_ready`) are confirmed

Current observations and environment feedback always override this skill.