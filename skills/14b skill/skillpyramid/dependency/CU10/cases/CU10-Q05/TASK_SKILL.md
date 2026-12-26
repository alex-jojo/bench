# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where font, glyph, and runtime are already present, ensuring all dependencies are met before submission.

## Possible Strategies
1. Verify that Preview and Print are not already ready.
2. Install any missing prerequisites for Preview (Layout, Screen) if required by dependencies.
3. Install Preview component.
4. Install Print component.
5. Submit when both preview_ready and print_ready are confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r06**: Always verify prerequisites before installing components. Installing Preview without Layout and Screen may void the image.
- **dependency-cu10-cu10-r08**: Submit immediately when required outputs (preview_ready and print_ready) are achieved to avoid unnecessary steps.
- **component-installation-dependency-management**: Follow a dependency chain to ensure all prerequisites are met before installing target components.

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, and runtime_ready are present (as per starting_stock).
2. **Check** if Layout and Screen are already ready. If not, install them first (as per dependency-cu10-cu10-r11).
3. **Install Preview** using `install_preview` only after Layout and Screen are confirmed ready.
4. **Install Print** using `install_print` after Preview is ready.
5. **Verify** both preview_ready and print_ready are in available_outputs.
6. **Submit** using `submit_installation` when both required outputs are explicitly present.

## Cautions
- Do not install components with unmet prerequisites (e.g., Preview without Layout/Screen) to avoid voiding the image.
- Submit only when both preview_ready and print_ready are confirmed in available_outputs.
- Reuse existing components (font, glyph, runtime) to minimize calls and work units.
- If Layout or Screen are not required for Preview, install them only if necessary to avoid wasting resources.

Current observations and environment feedback always override this skill.