# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, text) to meet the required output of export_ready and print_ready.

## Possible Strategies
1. **Dependency Chain**: Install PDF first as a prerequisite for Export (based on observed dependencies), then install Export, followed by Print.
2. **Resource Optimization**: Reuse existing components from starting_stock to avoid redundant installations.
3. **Validation**: Confirm both export_ready and print_ready are present before submission.

## Retrieved Lessons
- **Component Installation with Dependency Chain**: Installs components in sequence, ensuring prerequisites are met (e.g., PDF before Export). [component-installation-with-dependency-chain]
- **Print Installation Prerequisites**: Print can be installed directly without additional dependencies beyond starting_stock. [dependency-cu01-cu01-r14]
- **Export Installation Order**: Export requires base components (Runtime, Glyph, Font, Text, Layout) already present in starting_stock, but PDF may also be required. [dependency-cu01-cu01-r01]

## Execution Checklist
1. **Inspect** the work image to confirm available_outputs and remaining resources (work_units, calls).
2. **Install PDF** if not already ready (required for Export based on dependency rules).
3. **Install Export** after PDF is ready.
4. **Install Print** directly (no prerequisites needed).
5. **Submit** only when both export_ready and print_ready are confirmed via inspection.

## Cautions
- Avoid installing components already present in starting_stock (e.g., font_ready, glyph_ready).
- Ensure work_units are sufficient for all required installations (PDF, Export, Print).
- Submit only when both required outputs (export_ready and print_ready) are explicitly confirmed.
- If PDF installation fails or is not required, adjust the sequence accordingly based on environment feedback.

Current observations and environment feedback always override this skill.