# Preview Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) as the sole required output when other necessary components are already present in the starting stock.

## Possible Strategies
1. **Prerequisite Validation**: Confirm that all required dependencies for Preview are already satisfied in the starting stock.
2. **Direct Installation**: Install Preview directly if no missing prerequisites are identified.
3. **Fallback Sequence**: If dependencies are unclear, use the known sequence from dependency-cu07-cu07-r11 (Runtime → Glyph → Font → Text → Layout → Screen → Preview) to ensure all prerequisites are met.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Provides a generalized framework for identifying and satisfying prerequisites before installation.
- **dependency-cu07-cu07-r11**: Suggests that Preview may require implicit dependencies like `screen_ready`, which may not be explicitly listed in tool descriptions.

## Execution Checklist
1. **Inspect** the current image to confirm available outputs and remaining resources.
   - Check if `preview_ready` is already present in `available_outputs`.
   - Verify that all required prerequisites (e.g., `screen_ready`) are either already present or can be installed without voiding the image.
2. **Install Missing Components**:
   - If `screen_ready` is missing (as in this case), install it using `install_screen`.
   - Install `preview_ready` using `install_preview`.
3. **Submit** once `preview_ready` is confirmed in `available_outputs` without voiding the image.

## Cautions
- Do not install components that are already present in `available_outputs` to avoid voiding the image.
- Avoid exceeding the work units budget (11 units available in this case).
- Submit immediately when `preview_ready` is achieved to prevent unnecessary calls.
- If `install_preview` fails, inspect the error message to determine if a missing prerequisite (e.g., `screen_ready`) is the cause.

Current observations and environment feedback always override this skill.