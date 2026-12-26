# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components (`preview_ready` and `print_ready`) on a workstation where font, glyph, and runtime are already present, using the fewest possible calls.

## Possible Strategies
Install Preview and Print directly since their prerequisites (font, glyph, runtime) are already available in starting_stock. Submit after both components are installed.

## Retrieved Lessons
- **dependency-cu06-cu06-r11** (Preview dependency validation): Ensures dependencies like runtime, glyph, and font are present before installing Preview.
- **dependency-cu06-cu06-r13** (Print installation with validation): Confirms prerequisites are validated before installing Print.
- **dependency-cu06-cu06-r06** (Glyph installation with dependency checks): Highlights the importance of confirming prerequisites are already met.

## Execution Checklist
1. **Inspect** to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present in `available_outputs`.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** using `submit_installation` when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Ensure no missing prerequisites for Preview/Print (e.g., screen_ready if required, though not mentioned in starting_stock).
- Avoid installing components already present in `starting_stock`.
- Respect work_unit limits (11 available) to prevent installation failures due to insufficient resources.
- Submit only when both required outputs are explicitly ready to avoid invalid_action_format errors.

Current observations and environment feedback always override this skill.