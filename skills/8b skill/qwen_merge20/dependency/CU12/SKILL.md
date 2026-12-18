

# Markdown Skill: Sequential Component Installation for Export Readiness with Prerequisite Checks  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` and starting_stock.  
2. **Install Runtime**: Begin with `install_runtime` to produce `runtime_ready` (required for most components).  
3. **Install Glyph**: Install `install_glyph` after `runtime_ready` is confirmed.  
4. **Install Font**: Install `install_font` after `glyph_ready` and `text_ready` (if required).  
5. **Install Layout**: Install `install_layout` after `font_ready` and `text_ready`.  
6. **Install PDF**: Install `install_pdf` after `layout_ready` and `text_ready`.  
7. **Install Export**: Install `install_export` after `pdf_ready` and all prior components.  
8. **Submit**: Use `submit_installation` only when all required outputs (e.g., `export_ready`) are in `available_outputs`.  

## Conditional Rules  
- **Runtime Dependency**: `install_glyph` and `install_font` require `runtime_ready` (R05).  
- **Font Dependencies**: `install_font` requires `glyph_ready` and `text_ready` (R04).  
- **Layout Dependencies**: `install_layout` requires `font_ready` and `text_ready` (R07).  
- **PDF Dependencies**: `install_pdf` requires `layout_ready` and `text_ready` (R10).  
- **Export Dependencies**: `install_export` requires `pdf_ready`, `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` (R01).  
- **Prerequisite Validation**: Always inspect `available_outputs` before installing a component. Missing prerequisites void the image (R02).  
- **Single-Use Constraint**: Reinstalling a component voids the image. Use each tool exactly once (R08).  
- **Submission Condition**: Submit only when all required outputs (e.g., `export_ready`) are present (R03).  

## Unresolved Cases  
- **Alternative Dependency Chains**: The evidence does not confirm whether components like `text_ready` or `layout_ready` are strictly required for `install_font` or `install_pdf` in all scenarios (R04, R10).  
- **Order Flexibility**: While the observed sequence is valid, other reordering of independent installations (e.g., `install_text` before `install_font`) may succeed if dependencies are met (R06).  
- **Implicit Dependencies**: Some prerequisites (e.g., for `install_preview` or `install_print`) are not explicitly defined, leaving ambiguity about their requirements (R12, R14).  
- **Work Unit Management**: The optimal number of work units for installation steps is not specified, though the example avoids overuse (R13).  

## Caveats  
- This skill applies to the observed instance where starting_stock includes `runtime_ready`. Variations in initial conditions may require adjustments.  
- Dependencies inferred from the trajectory (e.g., `font_ready` requiring `glyph_ready`) may not apply universally. Always verify prerequisites via `inspect`.  
- A failed submission (e.g., `missing_processing_prerequisite`) confirms a prerequisite is missing but does not specify which component is required (R02).  

## Resolved Conflicts  
- **Font Installation**: Conflicts between R03 (direct installation) and R04 (requires glyph/text) are resolved by noting that `font_ready` requires `glyph_ready` and `text_ready` in this instance (R04).  
- **Export Sequence**: R01’s sequence (runtime → glyph → font → layout → pdf → export) is prioritized over R02’s general rule due to observed success (R01).  
- **Prerequisite Failures**: `install_export` and `install_pdf` failures confirm missing prerequisites, but the exact dependencies remain unresolved (R02, R10).  

## Final Guidance  
Follow the observed sequence for `export_ready` while validating prerequisites at each step. Use `inspect` to confirm `available_outputs` before installing components. Submit only when all required outputs are present. Unresolved dependencies (e.g., for `preview_ready` or `print_ready`) should be addressed with additional inspections or by testing alternative component orders.