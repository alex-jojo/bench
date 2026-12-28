# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in sequence to achieve the required outputs, ensuring prerequisites are validated and unnecessary installations are avoided.

## Possible Strategies
1. Inspect the current state to identify missing components.
2. Install Preview if not already ready, following the validated sequence.
3. Install Print if not already ready, ensuring no invalid prerequisites are present.
4. Submit once both outputs are confirmed.

## Retrieved Lessons
- **dependency-cu03-cu03-r11**: Validate prerequisites for Preview using the sequence: runtime → glyph → font → raster → screen → preview.
- **dependency-cu03-cu03-r14**: Avoid installing non-required components without prerequisites to prevent voiding the work order.
- **dependency-cu03-cu03-r16**: Follow installation sequence patterns for components like Preview and Print.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs (font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready are already present).
2. **Install Preview** if `preview_ready` is not in `available_outputs`:
   - Ensure `screen_ready` is present (already confirmed).
   - Execute `install_preview` to produce `preview_ready`.
3. **Install Print** if `print_ready` is not in `available_outputs`:
   - No prerequisites are explicitly required for `print_ready` (based on starting stock and tool descriptions).
   - Execute `install_print` to produce `print_ready`.
4. **Submit** the work order once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Installing a component already ready or with missing prerequisites voids the work order.
- Only install components explicitly required for the target outputs (Preview and Print).
- If `install_preview` or `install_print` fails due to missing prerequisites, the work order is immediately voided.
- Always verify `available_outputs` after each installation to ensure no irreversible failures occurred.

Current observations and environment feedback always override this skill.