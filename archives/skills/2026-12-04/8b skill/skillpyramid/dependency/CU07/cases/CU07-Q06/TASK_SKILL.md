# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components on a workstation with pre-installed Font, Glyph, and Runtime components, then submit the completed installation.

## Possible Strategies
1. Confirm pre-installed components (font_ready, glyph_ready, runtime_ready) from starting_stock.
2. Install missing components in dependency order: raster → print → preview → export.
3. Submit once all required outputs (export_ready, preview_ready, print_ready) are available.

## Retrieved Lessons
- **runtime-glyph-installation**: Establish baseline with runtime and glyph components (already present in starting_stock).
- **dependency-cu07-cu07-r13**: Print_ready requires raster installation as a prerequisite.
- **dependency-cu07-cu07-r06**: Preview_ready may have unresolved dependencies, requiring cautious installation.
- **dependency-cu07-cu07-r19**: Text installation depends on runtime, glyph, and font, but not directly relevant here.

## Execution Checklist
1. **Verify Starting Stock**  
   - Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present in `available_outputs` (starting_stock guarantees this).  
   - Use `inspect` to validate initial state.

2. **Install Raster (if needed for Print)**  
   - If `raster_ready` is not in `available_outputs`, install `install_raster` to produce `raster_ready`.  
   - This is required for `print_ready` per dependency-cu07-cu07-r13.  
   - Consume 1 work unit (remaining: 10).

3. **Install Print**  
   - Install `install_print` to produce `print_ready`.  
   - Ensure `raster_ready` is available (from step 2).  
   - Consume 1 work unit (remaining: 9).

4. **Install Preview (with caution)**  
   - Install `install_preview` to produce `preview_ready`.  
   - Note: dependency-cu07-cu07-r06 indicates unresolved prerequisites for `preview_ready`; proceed only if no errors.  
   - Consume 1 work unit (remaining: 8).

5. **Install Export**  
   - Install `install_export` to produce `export_ready`.  
   - No prerequisites beyond starting_stock.  
   - Consume 1 work unit (remaining: 7).

6. **Submit Installation**  
   - Use `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`.  
   - Confirm no irreversible failures occurred during installation.

## Cautions
- **Dependency Risks**:  
  - Installing `print_ready` without `raster_ready` will void the image.  
  - `preview_ready` may fail due to unlisted dependencies; verify prerequisites before installation.  
- **Work Unit Limits**:  
  - Total work unit usage: 4 (initial 11 → final 7).  
  - Avoid overcommitting if remaining calls (13) are constrained.  
- **Irreversible Failures**:  
  - Installing a component already present or missing prerequisites permanently ends the order.  
  - Use `inspect` after each step to confirm `available_outputs` and `remaining_resources`.  
- **Order Sensitivity**:  
  - Raster must precede print; preview may require additional checks.  
  - Export has no dependencies beyond starting_stock and can be installed last.  

Current observations and environment feedback always override this skill.