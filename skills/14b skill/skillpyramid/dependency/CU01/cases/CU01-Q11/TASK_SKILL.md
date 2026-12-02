# Preview and Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls, ensuring dependencies are satisfied and resources are sufficient.

## Possible Strategies
1. Inspect current state to identify missing dependencies for Preview and Print.
2. Install required prerequisites (e.g., Layout for Preview) before installing target components.
3. Install Preview and Print in sequence, reusing existing components from starting_stock.
4. Submit immediately when both required outputs are confirmed ready.

## Retrieved Lessons
- **component-installation-dependency-validation-and-ordering**: Validates dependencies and installation order to avoid image voiding.
- **dependency-cu01-cu01-r12**: Preview installation requires Layout component to be installed first.
- **dependency-cu01-cu01-r02**: Export (and potentially Print) may require Layout as a prerequisite.

## Execution Checklist
1. **Inspect** available_outputs and work_units to confirm current state.
2. **Verify** if Layout is already installed (layout_ready). If not, install it first (requires 1 work unit).
3. **Install Preview** (install_preview) to achieve preview_ready (requires 1 work unit).
4. **Install Print** (install_print) to achieve print_ready (requires 1 work unit).
5. **Submit** when both preview_ready AND print_ready are confirmed in available_outputs (uses 0 work units).

## Cautions
- Installing Preview or Print without required prerequisites (e.g., Layout for Preview) will void the image.
- Work units are limited (11 available) - optimize sequence to minimize calls.
- Do not reinstall components already present in starting_stock (font_ready, glyph_ready, etc.).
- Submission must occur only when both required outputs are confirmed ready.

Current observations and environment feedback always override this skill.