# Export and Preview Installation with Dependency Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components while validating dependencies, avoiding irreversible failures, and ensuring submission only when both target outputs are available.

## Possible Strategies
1. **Prerequisite Validation**: Confirm starting stock includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (already provided)
2. **Install Export**: Execute `install_export` to produce `export_ready` (no known dependencies)
3. **Install Preview**: Execute `install_preview` to produce `preview_ready` (potential dependencies: `layout_ready`/`raster_ready` not in starting stock)
4. **Submission**: Only call `submit_installation` when both `export_ready` and `preview_ready` are explicitly in `available_outputs`

## Retrieved Lessons
- **Prerequisite Checks**: Missing dependencies void the image (from `component-installation-dependency-verification`)
- **Preview Dependencies**: May require `layout_ready`/`raster_ready` (from `dependency-cu12-cu12-r12`), but these are not in starting stock
- **Installation Safety**: Avoid redundant installs and ensure prerequisites before installation (from `install-component-with-dependency-verification`)

## Execution Checklist
1. **Initial Inspection**: Use `inspect` to confirm starting stock includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`
2. **Install Export**: 
   - Action: `install_export`
   - Check: Ensure `export_ready` appears in `available_outputs` after installation
3. **Preview Prerequisite Check**: 
   - Verify if `layout_ready`/`raster_ready` are needed (not in starting stock)
   - If required, install them before proceeding (not in task requirements)
4. **Install Preview**: 
   - Action: `install_preview`
   - Check: Ensure `preview_ready` appears in `available_outputs` after installation
5. **Submission**: 
   - Action: `submit_installation`
   - Condition: Only when both `export_ready` and `preview_ready` are in `available_outputs`

## Cautions
- **Dependency Risk**: Installing `preview_ready` without required components may void the image
- **Work Unit Limit**: 11 units available - avoid redundant installations
- **Submission Safety**: Only submit when both target outputs are explicitly available
- **Irreversible Failures**: Installing with missing prerequisites ends the order permanently
Current observations and environment feedback always override this skill.