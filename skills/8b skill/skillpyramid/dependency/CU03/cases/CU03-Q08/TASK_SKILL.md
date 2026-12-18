# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `print_ready` components when starting stock includes `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready`.

## Possible Strategies
Install `export_ready` and `print_ready` in parallel if dependencies are satisfied, then submit the completed workstation. Use prerequisite validation to ensure no missing dependencies.

## Retrieved Lessons
- **component-installation-sequence-print-readiness**: Installs `print_ready` directly when no explicit dependencies exist.
- **dependency-cu03-cu03-r19**: Validates prerequisites before installation to avoid irreversible failures.
- **raster-installation-with-dependency-awareness**: Ensures dependency checks are performed before installation.

## Execution Checklist
1. **Inspect Available Outputs**:  
   Use `inspect` to confirm `export_ready` and `print_ready` are not in `available_outputs`.  
   *Expected*: `available_outputs` contains `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready` but not `export_ready` or `print_ready`.

2. **Install Export Component**:  
   Execute `install_export` to produce `export_ready`.  
   *Prerequisite Check*: No dependencies required (starting stock includes necessary components).

3. **Install Print Component**:  
   Execute `install_print` to produce `print_ready`.  
   *Prerequisite Check*: No dependencies required (starting stock includes necessary components).

4. **Submit Installation**:  
   Use `submit_installation` once both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Single-Use Rule**: Installing `export_ready` or `print_ready` with missing prerequisites voids the image.  
- **Work Unit Limit**: 11 work units are available; each installation consumes 1 unit.  
- **Submission Requirement**: Submit only when both `export_ready` and `print_ready` are present in `available_outputs`.  
- **No Redundant Installations**: Only install components explicitly required for the target outputs.  

Current observations and environment feedback always override this skill.