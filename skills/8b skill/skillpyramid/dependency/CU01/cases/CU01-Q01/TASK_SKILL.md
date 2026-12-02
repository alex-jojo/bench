# Export and Preview Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `preview_ready` components on a workstation with existing `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` components, then submit the completed installation.

## Possible Strategies
1. Verify `layout_ready` is available (required for Export)
2. Install `export_ready` using `install_export`
3. Verify `screen_ready` is available (required for Preview)
4. Install `preview_ready` using `install_preview`
5. Submit the work order when both required outputs are ready

## Retrieved Lessons
- **Runtime Foundation**: `runtime_ready` is already available from starting_stock, eliminating the need for separate runtime installation (retrieved from `runtime-installation`)
- **Export Dependency**: `layout_ready` is a mandatory prerequisite for `export_ready` (from `dependency-cu01-cu01-r02`)
- **Preview Dependency**: `screen_ready` is a mandatory prerequisite for `preview_ready` (from `dependency-cu01-cu01-r11`)
- **Single-Use Rule**: Installing components that are already available will void the image, so inspections are critical before each installation (from `dependency-cu01-cu01-r02`)

## Execution Checklist
1. **Verify layout_ready availability**:
   - Use `inspect` to check if `layout_ready` is in `available_outputs`
   - If missing, install `layout_ready` using `install_layout` (consumes 1 work unit)

2. **Install export_ready**:
   - Execute `install_export` to produce `export_ready`
   - Verify `export_ready` is in `available_outputs` via `inspect`

3. **Verify screen_ready availability**:
   - Use `inspect` to check if `screen_ready` is in `available_outputs`
   - If missing, install `screen_ready` using `install_screen` (consumes 1 work unit)

4. **Install preview_ready**:
   - Execute `install_preview` to produce `preview_ready`
   - Verify `preview_ready` is in `available_outputs` via `inspect`

5. **Submit installation**:
   - Confirm both `export_ready` and `preview_ready` are in `available_outputs`
   - Execute `submit_installation` to finalize the work order

## Cautions
- **Prerequisite Validation**: Missing `layout_ready` or `screen_ready` will void the installation (from `dependency-cu01-cu01-r02` and `dependency-cu01-cu01-r11`)
- **Work Unit Management**: 4 work units will be consumed during installation (1 for each component)
- **Remaining Calls**: 13 calls available - ensure installation completes before call limit is reached
- **Single-Use Constraint**: Reinstalling any component after it's already available will void the image

Current observations and environment feedback always override this skill.