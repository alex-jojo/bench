# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the target workstation requirements, leveraging existing foundational components.

## Possible Strategies
1. Verify that `export_ready` and `preview_ready` are not already available
2. Install `export_ready` using `install_export`
3. Install `preview_ready` using `install_preview`
4. Submit the installation when both outputs are confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Ensure all dependencies for `preview_ready` are met (e.g., `layout_ready` from retrieved skill `dependency-cu11-cu11-r12`)
- **Resource Management**: Track work units and calls to avoid exceeding limits
- **Sequential Installation**: Follow legal installation order constraints from `install-runtime-glyph-font-sequence`

## Execution Checklist
1. **Inspect Initial State**:
   - Confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present (starting_stock)
   - Verify `export_ready` and `preview_ready` are not already in `available_outputs`

2. **Install Export Component**:
   - Execute `install_export` to produce `export_ready`
   - Confirm `export_ready` appears in `available_outputs`

3. **Install Preview Component**:
   - Execute `install_preview` to produce `preview_ready`
   - Confirm `preview_ready` appears in `available_outputs`

4. **Submit Installation**:
   - Execute `submit_installation` when both `export_ready` and `preview_ready` are in `available_outputs`
   - Ensure remaining calls and work units are sufficient for submission

## Cautions
- **Prerequisite Risks**: If `preview_ready` fails, verify `layout_ready` or other dependencies are installed (from `dependency-cu11-cu11-r12`)
- **Work Unit Limits**: Monitor remaining work units (initially 11, requires at least 1 for each installation)
- **Call Limits**: Track remaining calls (initially 13, each installation and submission consumes calls)
- **Image Voiding**: Avoid installing components with missing prerequisites to prevent workflow failure

Current observations and environment feedback always override this skill.