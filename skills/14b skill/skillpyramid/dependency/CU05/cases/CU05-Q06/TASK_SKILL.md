# Component Installation Targeted Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components on a workstation while managing dependencies, resource constraints, and avoiding image voiding.

## Possible Strategies
1. Use inspection to validate current state and dependencies
2. Install missing components in dependency-compliant order
3. Confirm all required outputs are ready before submission
4. Prioritize resource efficiency to avoid exhausting work units

## Retrieved Lessons
- **component-installation-dependency-management**: Always validate prerequisites via inspection before installing components to avoid irreversible image voiding.
- **systematic-component-installation-dependency-management**: Use sequential validation for dependencies, installing components in the correct order (e.g., runtime → glyph → font → text → layout → pdf → export).
- **dependency-cu05-cu05-r14**: Print installation may not require prerequisites, but dependencies should still be validated.
- **component-installation-dependency-framework**: Use inspection to verify installation readiness and confirm all required outputs before submission.

## Execution Checklist
1. **Inspect** the current `available_outputs` and `starting_stock` to identify missing components and verify resource availability.
2. **Validate dependencies** for each target component (Export, Preview, Print) using `inspect` before installation.
3. **Install Export** if not already present:
   - Confirm dependencies (runtime, glyph, font, text, layout, pdf) are met.
   - Install missing dependencies in the correct sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`.
4. **Install Preview** if not already present:
   - Confirm no unmet dependencies (based on inspection).
   - Install via `install_preview`.
5. **Install Print** if not already present:
   - Confirm no unmet dependencies (based on inspection).
   - Install via `install_print`.
6. **Submit** the work order using `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all confirmed in `available_outputs`.

## Cautions
- Installing components with unmet dependencies will void the image. Always validate prerequisites via `inspect` before installation.
- Resource constraints (work_units) limit installation attempts. Ensure sufficient work units remain before initiating installations.
- Do not assume dependencies between components unless explicitly validated through inspection.
- If any installation attempt fails, the work order is voided and must be restarted.

Current observations and environment feedback always override this skill.