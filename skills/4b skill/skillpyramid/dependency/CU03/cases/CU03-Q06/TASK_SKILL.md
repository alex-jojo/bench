# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to achieve the required outputs: export_ready, preview_ready, and print_ready.

## Possible Strategies
1. **Check current available outputs** to ensure no prerequisites are missing.
2. **Install missing components** in sequence using the `install_export`, `install_preview`, and `install_print` tools.
3. **Submit** once all required outputs are confirmed.

## Retrieved Lessons
- **Installation Sequence with Prerequisite Validation**: Ensures components are installed in the correct order, validating prerequisites before proceeding. While no explicit prerequisites are required for these components, this skill ensures a validated sequence.

## Execution Checklist
1. **Inspect** the current available outputs to confirm no prerequisites are missing (font_ready, glyph_ready, runtime_ready are already present).
2. **Install Export**: Use `install_export` to produce `export_ready`.
3. **Install Preview**: Use `install_preview` to produce `preview_ready` (runtime_ready is already available).
4. **Install Print**: Use `install_print` to produce `print_ready` (runtime_ready is already available).
5. **Submit**: Use `submit_installation` once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.

## Cautions
- **Only install required components**: Installing non-required components (e.g., font_ready, glyph_ready) voids the work order.
- **Check for prerequisites**: Ensure all components are installed in the correct sequence. Missing prerequisites void the image and end the order.
- **Work unit constraints**: Use work units efficiently, as each installation attempt costs one work unit.
- **Invalid actions**: If an installation fails (e.g., missing prerequisites), the work order is voided immediately.

Current observations and environment feedback always override this skill.