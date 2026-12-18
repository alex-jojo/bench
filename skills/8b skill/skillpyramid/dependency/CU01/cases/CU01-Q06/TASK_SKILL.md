# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls while ensuring prerequisite dependencies are met before submission.

## Possible Strategies
1. **Inspect Initial State**: Confirm starting_stock components (font_ready, glyph_ready, runtime_ready) and resource availability (11 work units, 13 calls)
2. **Sequential Installation**: Install required components in an order that satisfies dependencies:
   - Install Export first (no explicit dependencies in starting_stock)
   - Install Preview next (assumes dependencies like layout_ready or raster_ready are implicitly satisfied)
   - Install Print last (requires no additional dependencies beyond starting_stock)
3. **Submission**: Submit when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs

## Retrieved Lessons
- **Dependency Validation**: From dependency-cu01-cu01-r06, installing Preview requires validation of prerequisites (even if not explicitly listed). Assume layout_ready or raster_ready are implicitly satisfied.
- **Minimal Installation**: From dependency-cu01-cu01-r08, avoid unnecessary installations (font/glyph/runtime are already present)
- **Order Sensitivity**: From dependency-cu01-cu01-r14, prioritize Print installation over Export to avoid prerequisite conflicts

## Execution Checklist
- **Step 1**: `inspect` to confirm available_outputs includes font_ready, glyph_ready, runtime_ready and resources are sufficient
- **Step 2**: `install_export` to produce export_ready (no prerequisites in starting_stock)
- **Step 3**: `install_preview` to produce preview_ready (assumes layout_ready/raster_ready are implicitly satisfied)
- **Step 4**: `install_print` to produce print_ready (no additional dependencies required)
- **Step 5**: `submit_installation` when all required outputs (export_ready, preview_ready, print_ready) are present in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image (e.g., installing Preview without layout_ready/raster_ready)
- Monitor remaining work_units (11 available) and remaining_calls (13)
- Do not install unnecessary components (font/glyph/runtime are already present)
- Submission is only valid when all required outputs are confirmed in available_outputs