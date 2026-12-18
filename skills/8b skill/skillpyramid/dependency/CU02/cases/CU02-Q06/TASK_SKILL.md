# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation requirements while validating dependencies and optimizing resource usage.

## Possible Strategies
1. **Verify Starting Stock**: Confirm font_ready, glyph_ready, and runtime_ready are available from starting_stock.
2. **Install Required Components**: Install export_ready, preview_ready, and print_ready in parallel if prerequisites are met.
3. **Dependency Validation**: Ensure no missing prerequisites for the required outputs.
4. **Submission**: Submit when all required outputs are ready.

## Retrieved Lessons
- **dependency-cu02-cu02-r16**: Prioritize required outputs (export, preview, print) over non-essential components (font, glyph, runtime) to avoid wasting work units.
- **linear-dependency-resolution-framework**: Validate dependencies before installation. Install components in sequence if prerequisites are not met.
- **dependency-cu02-cu02-r05**: Runtime readiness (already in starting_stock) supports glyph installation, but this task focuses on required outputs.

## Execution Checklist
- **Step 1: Inspect**  
  Use `inspect` to confirm starting_stock contains font_ready, glyph_ready, runtime_ready and verify no missing prerequisites for export, preview, or print.  
  *Action*: `inspect`

- **Step 2: Install Export**  
  Install `export_ready` using `install_export` if not already present.  
  *Action*: `install_export`  
  *Condition*: `export_ready` not in `available_outputs`

- **Step 3: Install Preview**  
  Install `preview_ready` using `install_preview` if not already present.  
  *Action*: `install_preview`  
  *Condition*: `preview_ready` not in `available_outputs`

- **Step 4: Install Print**  
  Install `print_ready` using `install_print` if not already present.  
  *Action*: `install_print`  
  *Condition*: `print_ready` not in `available_outputs`

- **Step 5: Submit Installation**  
  Submit when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs` and no prerequisites are missing.  
  *Action*: `submit_installation`  
  *Condition*: All required outputs are present

## Cautions
- **Prerequisite Failures**: If any installation fails due to missing prerequisites (e.g., `raster_ready` for `print_ready`), re-evaluate dependencies before retrying.
- **Work Unit Limits**: Ensure remaining work_units (starting at 11) are sufficient for all installations. Each installation consumes 1 work unit.
- **Submission Validation**: Only submit when all required outputs are confirmed in `available_outputs` to avoid voiding the image.