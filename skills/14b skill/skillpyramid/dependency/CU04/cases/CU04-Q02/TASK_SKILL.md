# Export Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component on a workstation with prerequisite validation to achieve `export_ready` without voiding the image.

## Possible Strategies
Verify through inspection that no prerequisites are missing for Export installation. Since the starting_stock contains runtime_ready, font_ready, glyph_ready, and text_ready, and no explicit dependencies for Export are documented in the task context, proceed with direct installation.

## Retrieved Lessons
- **dependency-chain-installation-process**: Core atomic capability for managing component installation sequences with prerequisite validation. This process ensures no component is installed without verifying dependencies.
- **dependency-cu04-cu04-r15**: Raster Installation Dependencies validation pattern demonstrates sequential validation of components like runtime, glyph, font, and text before installing dependent components.
- **dependency-cu04-cu04-r08**: Layout Installation Prerequisites verification methodology confirms that components like glyph, font, and text must be installed before layout, suggesting a potential dependency chain for export.

## Execution Checklist
1. Use `inspect` to confirm available_outputs and remaining resources.
2. Verify that no prerequisites for `export_ready` are missing (based on starting_stock and observed rules).
3. Execute `install_export` to produce `export_ready`.
4. Submit via `submit_installation` only when `export_ready` is confirmed.

## Cautions
- Installing Export without proper prerequisites will permanently void the image. Ensure no dependencies are unmet.
- Work units and calls are limited resources that must be managed carefully.
- If Export has untested dependencies (e.g., layout_ready or pdf_ready), the installation may fail. Use `inspect` to validate before proceeding.

Current observations and environment feedback always override this skill.