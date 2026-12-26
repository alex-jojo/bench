

# Markdown Skill: Sequential Component Installation for Export and Required Outputs  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Install Core Prerequisites**: Begin with `runtime_ready`, then `glyph_ready`, followed by `font_ready`, `text_ready`, and `layout_ready` in sequence.  
3. **Install Dependent Components**: Proceed to install `raster_ready`, `screen_ready`, `preview_ready`, `pdf_ready`, and `export_ready` in that order.  
4. **Verify Availability**: Ensure all required outputs are in `available_outputs` before submitting.  
5. **Submit Installation**: Use `submit_installation` only when all target outputs (e.g., `export_ready`, `pdf_ready`, etc.) are confirmed.  

## Conditional Rules  
- **Runtime → Glyph → Font → Text → Layout**:  
  - `runtime_ready` must be installed first to enable `glyph_ready` (R05).  
  - `font_ready` and `text_ready` require `glyph_ready` and `runtime_ready` (R20).  
  - `layout_ready` depends on `runtime`, `glyph`, `font`, and `text` (R07, R08).  

- **Raster and Screen**:  
  - `raster_ready` requires `runtime_ready` and `glyph_ready` (R15).  
  - `screen_ready` depends on `runtime`, `glyph`, `font`, and `text` (R17).  

- **Preview and PDF**:  
  - `preview_ready` requires `runtime`, `glyph`, `font`, `text`, and `screen` (R11).  
  - `pdf_ready` depends on `layout`, `text`, `font`, `glyph`, and `runtime` (R09, R10).  
  - `export_ready` requires `layout_ready` and `text_ready` (R02).  

- **Print**:  
  - `print_ready` can be installed directly if no dependencies are required (R13).  

- **Redundancy Avoidance**:  
  - Skip installing components already in `starting_stock` (e.g., `runtime_ready`).  
  - Avoid installing components with unmet prerequisites (e.g., `pdf_ready` without `layout_ready`).  

- **Submission Validity**:  
  - Submit only when all required outputs (e.g., `export_ready`, `pdf_ready`) are in `available_outputs`.  

## Unresolved Cases  
1. **Alternative Dependency Chains**:  
   - `preview_ready` may require additional components (e.g., `layout_ready`) not tested in this instance.  
   - `pdf_ready` could depend on `export_ready` or `preview_ready`, but this is unconfirmed.  

2. **Order Flexibility**:  
   - While the sequence `runtime → glyph → font → text → layout` is validated, deviations (e.g., installing `font` before `glyph`) may still succeed if dependencies are met.  

3. **Hidden Prerequisites**:  
   - `install_export` failure in R02 could stem from untested prerequisites (e.g., `font_ready` or `pdf_ready`).  

4. **Component Redundancy**:  
   - `install_print` may implicitly require `layout_ready` or `text_ready` in other contexts, but this is not confirmed.  

## Evidence-Based Exclusions  
- **Voided Installations**:  
  - Installing `pdf_ready` without `layout_ready` or `text_ready` voids the image (R02, R10).  
  - Reinstalling `runtime_ready` or installing with missing prerequisites permanently voids the image (R04).  

- **Submission Constraints**:  
  - Submitting before `export_ready` is in `available_outputs` results in invalidation (R01).  

## Notes  
- This skill prioritizes the observed sequence for `export_ready` and `pdf_ready` based on validated dependencies.  
- Work units are consumed in order (e.g., 11 → 6 for `export_ready` in R01).  
- Always use `inspect` before installing to avoid redundant or invalid steps.  

---  
This skill is derived from the observed trajectory and rules in CU01. It balances generalizability with the constraints of the instance, while preserving unresolved ambiguities.