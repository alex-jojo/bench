

```markdown
# CU10 Skill: Component Installation and Submission

## Application Procedure
1. **Inspect Available Outputs**  
   Use the `inspect` tool to verify current `available_outputs` and `remaining_resources`.  
   - Confirm that all required outputs (e.g., `export_ready`, `font_ready`, `pdf_ready`) are not yet ready.  
   - Check for missing prerequisites for each target component.

2. **Install Components in Required Order**  
   Follow the sequence:  
   - `install_runtime` (pre-installed)  
   - `install_glyph`  
   - `install_font`  
   - `install_text`  
   - `install_raster` (if required for `pdf_ready` or `print_ready`)  
   - `install_layout` (if required for `screen_ready` or `pdf_ready`)  
   - `install_pdf` (requires `layout_ready`)  
   - `install_preview` (requires unobserved prerequisite)  
   - `install_screen` (requires `layout_ready`)  
   - `install_print` (requires `text_ready` and `runtime_ready`)  
   - `install_export` (requires unobserved prerequisite)  

   **Note**: Install only components explicitly needed for the required output. Avoid installing unrelated components unless they are prerequisites.

3. **Submit When Ready**  
   Use `submit_installation` **only after all required outputs are explicitly ready** in `available_outputs`.  
   - Example: Submit after `font_ready`, `pdf_ready`, or `export_ready` is confirmed.  
   - Do not submit prematurely if any required output is missing.

---

## Conditional Rules

### 1. Prerequisite Check
- **Install a component only if its prerequisites are met** (e.g., `install_pdf` requires `layout_ready`).  
- **Failure to install a component with missing prerequisites** voids the image and ends the order.  
- **Unobserved prerequisites** (e.g., for `export_ready`, `preview_ready`, or `screen_ready`) may cause failures.  

### 2. Order of Installation
- **Install components in the observed sequence** to avoid voiding the image:  
  - `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster` → `install_layout` → `install_pdf` → `install_screen` → `install_print` → `install_export`.  
- **Do not install a component before its prerequisites** (e.g., `install_export` must come after all other components in the observed trajectory).  

### 3. Single-Use Installation
- **Installing a component that is already ready** voids the image.  
- **Reusing already installed components** (e.g., reinstalling `runtime_ready`) is invalid and voids the image.  

### 4. Submission Conditions
- **Submit only when all requested outputs are ready** (e.g., `font_ready`, `pdf_ready`, or `export_ready`).  
- **Do not submit if any required output is missing** or if the image has been voided.  

---

## Resolved Cases
- **`font_ready`**: Achieved by installing `install_font` after `runtime_ready` and `glyph_ready`.  
- **`pdf_ready`**: Requires `layout_ready` to be installed first.  
- **`screen_ready`**: Requires `layout_ready` to be installed before `install_screen`.  
- **`print_ready`**: Achieved by installing `install_print` after `text_ready`, `layout_ready`, and `runtime_ready`.  

---

## Unresolved Cases
1. **`export_ready`**: Requires an unobserved prerequisite not listed in `available_outputs` or tool descriptions.  
2. **`preview_ready`**: Fails due to a missing prerequisite (e.g., `layout_ready` or `pdf_ready`).  
3. **`screen_ready`**: Confirmed to require `layout_ready`, but other dependencies (e.g., `print_ready`) are untested.  
4. **`install_export`**: Fails due to an unverified prerequisite, even though `layout_ready`, `font_ready`, and `glyph_ready` are available.  

---

## Notes
- **Work Units and Calls**: Each installation consumes one work unit and one call. Submit only when all required outputs are ready.  
- **Invalid Actions**: If an installation fails (e.g., `install_export` due to missing prerequisites), the image is voided, and the order ends.  
- **Independent Installations**: Reorder non-dependent components (e.g., `install_layout` before `install_pdf`) as long as prerequisites are met.  

This skill synthesizes observed trajectories, resolves conflicts where possible, and highlights unresolved dependencies for future refinement.
```