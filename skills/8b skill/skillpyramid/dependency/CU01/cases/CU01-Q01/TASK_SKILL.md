# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components to meet the target output requirements while validating dependencies from starting_stock.

## Possible Strategies
1. **Inspect Initial State**: Confirm available_outputs and validate missing components.
2. **Install Prerequisites**: Ensure all dependencies for Export and Preview are met (e.g., layout_ready, pdf_ready).
3. **Sequential Installation**: Install Export (export_ready) and Preview (preview_ready) in the correct order.
4. **Submission**: Submit when both required outputs are achieved.

## Retrieved Lessons
- **Dependency Validation** (from dependency-cu01-cu01-r06): Preview installation requires unlisted prerequisites (e.g., layout_ready). Validate these before attempting preview installation.
- **Sequential Order** (from dependency-cu01-cu01-r01): Export readiness depends on runtime, glyph, font, text, layout, and pdf components. Install these in sequence.
- **Avoid Redundancy** (from dependency-cu01-cu01-r08): Only install components explicitly required by the target output (export_ready and preview_ready). Skip unrelated components like raster_ready.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `available_outputs` includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`.  
   - Verify `work_units` (11) and `remaining_calls` (13) are sufficient for installation steps.  

2. **Install Layout (if required)**:  
   - If `layout_ready` is a prerequisite for `preview_ready` (per dependency-cu01-cu01-r06), install `install_layout` to produce `layout_ready`.  

3. **Install PDF (if required)**:  
   - If `pdf_ready` is a prerequisite for `export_ready` (per dependency-cu01-cu01-r01), install `install_pdf` to produce `pdf_ready`.  

4. **Install Export**:  
   - Execute `install_export` to produce `export_ready`.  
   - Confirm `export_ready` is added to `available_outputs`.  

5. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Validate `preview_ready` is added to `available_outputs` (ensure prerequisites like `layout_ready` are installed).  

6. **Submit Installation**:  
   - Use `submit_installation` only when both `export_ready` and `preview_ready` are present in `available_outputs`.  

## Cautions
- **Prerequisite Risks**: Installing `preview_ready` without required dependencies (e.g., `layout_ready`) will void the image. Always validate dependencies first.  
- **Work Unit Limits**: Each installation consumes 1 work unit. Ensure `work_units` (11) are sufficient for all steps.  
- **No Redundant Installations**: Avoid installing components not in `required_output` (e.g., `raster_ready`) to prevent unnecessary voids.  
- **Submission Only When Ready**: Submit only after both `export_ready` and `preview_ready` are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.