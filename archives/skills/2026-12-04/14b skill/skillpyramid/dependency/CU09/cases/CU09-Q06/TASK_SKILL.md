# Export, Preview, and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls when font, glyph, and runtime are already present.

## Possible Strategies
Follow the sequential-component-installation-pattern to identify prerequisites, install missing components in the required order, and submit immediately after all required outputs are ready. Reuse existing outputs from starting_stock to avoid redundant work.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Suggests verifying prerequisites, installing components in sequence, and reusing existing outputs.
- **dependency-cu09-cu09-r08**: Emphasizes submitting immediately after required outputs are ready to avoid unnecessary work.
- **dependency-cu09-cu09-r06**: Highlights the importance of checking for existing glyph_ready status and potential dependencies for Print.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Identify missing components**: Check if export_ready, preview_ready, and print_ready are already present in available_outputs.
3. **Install missing components**:
   - If export_ready is missing, install it using `install_export`.
   - If preview_ready is missing, ensure prerequisites (e.g., text_ready, screen_ready) are installed first if required by dependencies.
   - If print_ready is missing, install it using `install_print` after verifying no prerequisites are unmet.
4. **Verify each installation**: Confirm the output is in available_outputs before proceeding.
5. **Submit** when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs using `submit_installation`.

## Cautions
- Avoid installing components already present in starting_stock (font_ready, glyph_ready, runtime_ready).
- Do not exceed the work_units limit (currently 11 available).
- Verify each installation's output before proceeding to avoid voiding the image.
- Submit only when all required outputs are confirmed ready to prevent unnecessary calls.
- If a component installation fails, inspect to identify missing prerequisites and resolve them before retrying.

Current observations and environment feedback always override this skill.