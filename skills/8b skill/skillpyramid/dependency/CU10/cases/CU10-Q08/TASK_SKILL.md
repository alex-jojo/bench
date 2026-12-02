# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to achieve `export_ready` and `print_ready` outputs using available starting stock components and remaining resources.

## Possible Strategies
1. **Dependency Verification**: Confirm all prerequisites for `export_ready` and `print_ready` from starting stock.
2. **Sequential Installation**: Install required components in dependency order to avoid voiding the image.
3. **Resource Management**: Monitor work units to ensure installations fit within the 11-unit limit.

## Retrieved Lessons
- **Export Dependency Chain**: `install_export` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `pdf_ready` (from `dependency-cu10-cu10-r01`).
- **Print Prerequisite Dependency**: `install_print` requires `raster_ready` (already in starting stock) and potentially other components (from `dependency-cu10-cu10-r14`).
- **Installation Order**: Install components in dependency order to avoid missing prerequisites (from `dependency-cu10-cu10-r13`).

## Execution Checklist
1. **Inspect Initial State**  
   - Use `inspect` to confirm `available_outputs` includes: `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready`.  
   - Verify `pdf_ready` is not in `available_outputs` (required for Export).

2. **Install Required Components**  
   - **Install PDF**: `install_pdf` (produces `pdf_ready`) to satisfy Export dependency.  
   - **Install Export**: `install_export` (produces `export_ready`) after `pdf_ready` is confirmed.  
   - **Install Print**: `install_print` (produces `print_ready`) after `raster_ready` (already present) is confirmed.

3. **Submit Installation**  
   - Use `submit_installation` only when both `export_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Failures**: Installing `install_print` without `pdf_ready` or other missing dependencies will void the image.  
- **Work Unit Limits**: Installing three components consumes 3 work units (11 → 8 remaining).  
- **Redundant Installations**: Avoid reinstalling components already in `starting_stock` (e.g., `runtime_ready`).  
- **Order Sensitivity**: Follow dependency chains to prevent irreversible failures.  

Current observations and environment feedback always override this skill.