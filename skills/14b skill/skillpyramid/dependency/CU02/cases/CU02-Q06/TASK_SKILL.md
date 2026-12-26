# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components on a workstation where runtime, font, and glyph are already installed, fulfilling the required output of export_ready, preview_ready, and print_ready.

## Possible Strategies
1. Verify that runtime, font, and glyph are already installed as per starting_stock.
2. Install Export, Preview, and Print components in any order (as they are independent).
3. Submit once all three required outputs are ready.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms that runtime is already installed as a base requirement.
- **dependency-cu02-cu02-r08**: Suggests that component installation sequences should check runtime dependencies first.
- **dependency-cu02-cu02-r01**: Demonstrates that export may require other components, but in this case, runtime, font, and glyph are already present.

## Execution Checklist
1. **Verify Preloaded Components**: Ensure runtime_ready, font_ready, and glyph_ready are present in available_outputs (as per starting_stock).
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
4. **Install Print**: Execute `install_print` to produce `print_ready`.
5. **Submit**: Use `submit_installation` once all three required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.

## Cautions
- Avoid reinstalling already-ready components (e.g., runtime, font, glyph) to prevent voiding the image.
- Ensure no prerequisites are missing beyond the confirmed runtime/font/glyph base state.
- Respect work unit limits (11 available) during the installation sequence (3 installations + submission).

Current observations and environment feedback always override this skill.