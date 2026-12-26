

```markdown
# Skill: Component Installation and Submission for Required Outputs

## Application Procedure
1. **Inspect Available Outputs**: Use the `inspect` tool to verify current `available_outputs` and remaining work units.
2. **Install Components in Sequence**: Follow the verified sequence of installations to achieve the required output. The sequence is:  
   `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export`.  
   This order ensures all prerequisites are met, avoiding irreversible failures.
3. **Check Prerequisites**: Before installing a component, confirm that all required prerequisites (e.g., `runtime_ready`, `glyph_ready`, etc.) are already in `available_outputs`.
4. **Submit When Ready**: Use `submit_installation` only when the required output is fully ready in `available_outputs`. Submission ends the work order.

## Conditional Rules
- **Prerequisite Enforcement**:  
  - Installing a component with missing prerequisites (e.g., `install_export` without `runtime_ready`, `glyph_ready`, etc.) voids the image and ends the order.  
  - If a component is already ready, installing it again voids the image.  
- **Single-Use Installation**:  
  - Each component must be installed exactly once. Reinstalling or skipping components risks voiding the image.  
- **Required Output Focus**:  
  - Only install components needed for the required output (e.g., `export_ready`, `font_ready`, etc.).  
  - Unnecessary installations (e.g., `install_pdf` when `font_ready` is already achieved) may void the image if prerequisites are unmet.  
- **Submission Trigger**:  
  - Submit only when all requested outputs are ready. Submitting prematurely (e.g., before `export_ready`) is invalid.

## Supported Cases
- **Successful Sequences**:  
  - Installing `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export` achieves `export_ready` and completes the order.  
  - Installing `install_runtime` → `install_glyph` → `install_font` achieves `font_ready` and completes the order.  
- **Failed Cases**:  
  - Installing `install_export` without `runtime_ready`, `glyph_ready`, etc., voids the image.  
  - Installing `install_pdf` without `layout_ready`, `text_ready`, or `font_ready` voids the image.  
  - Installing `install_print` or `install_raster` without required prerequisites voids the image.

## Unresolved Cases
- **Missing Prerequisites for `install_export`**:  
  - The exact prerequisites for `install_export` are not explicitly defined in the rules. The trajectory confirms that `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` are required, but this is inferred from observed success.  
- **Dependency Chains**:  
  - The sequence of installations may reflect inferred dependencies (e.g., `runtime` as a foundational component), but the rules do not explicitly define these.  
  - Alternative sequences (e.g., skipping `install_layout` before `install_pdf`) may work if dependencies are met, but this is untested.  
- **System-Level Dependencies**:  
  - The failure of `install_export` in some cases may stem from system-level constraints (e.g., work unit limits, unobserved components) rather than explicit prerequisites.  

## Notes
- **Reuse Supplied Outputs**: Start with `starting_stock` components (e.g., `runtime_ready`) and reuse them as needed.  
- **Work Unit Management**: Each installation consumes one work unit. Install only missing components to avoid exhausting work units.  
- **Irreversible Failures**: Any attempt to install a component with missing prerequisites permanently voids the image and ends the work order.  

## Example Trajectory
1. `install_runtime` → `runtime_ready` added.  
2. `install_glyph` → `glyph_ready` added.  
3. `install_font` → `font_ready` added.  
4. `install_text` → `text_ready` added.  
5. `install_layout` → `layout_ready` added.  
6. `install_pdf` → `pdf_ready` added.  
7. `install_export` → `export_ready` added.  
8. `submit_installation` → Order completed.  

This sequence ensures all prerequisites are met, avoiding voiding the image and achieving the required output.
```