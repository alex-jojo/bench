# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `print_ready` by leveraging pre-existing foundational components and submit the work order when complete.

## Possible Strategies
1. Verify foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`) are present from starting_stock
2. Install `print_ready` directly as no additional prerequisites are needed
3. Submit installation once `print_ready` is confirmed

## Retrieved Lessons
- **dependency-cu03-cu03-r13**: Confirms `print_ready` can be installed after foundational components (runtime, glyph, font, raster)
- **install-runtime-and-glyph**: Establishes foundation for downstream dependencies (already satisfied by starting_stock)
- **dependency-cu03-cu03-r06**: Validates glyph installation with runtime dependency (already satisfied)

## Execution Checklist
1. **Inspect** available_outputs to confirm `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready` are present
2. **Install Print** component using `install_print` tool to produce `print_ready`
3. **Submit Installation** using `submit_installation` tool when all required outputs are ready

## Cautions
- Ensure no missing prerequisites before installing `print_ready` (already validated by starting_stock)
- Verify work_units (11 remaining) are sufficient for installation and submission
- Do not install additional components beyond `print_ready` unless required
- Submission is final and irreversible - confirm all outputs are ready before executing

Current observations and environment feedback always override this skill.