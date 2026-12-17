

# CU02 Skill: Component Installation and Submission Protocol  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to identify available outputs (`available_outputs`) and starting_stock.  
2. **Install Required Components**: Follow the dependency sequence to install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`, and `preview` (if needed).  
3. **Validate Prerequisites**: Before installing each component, confirm all prerequisites are present in `available_outputs` (e.g., `runtime_ready` for `glyph_ready`).  
4. **Avoid Redundant Installations**: Skip components not required for the target output (e.g., `print_ready` if `raster_ready` is the sole requirement).  
5. **Submit When Ready**: Call `submit_installation` only when all required outputs (e.g., `export_ready`, `font_ready`) are present and no prerequisites are missing.  

---

## Conditional Rules  
- **Dependency Chain**:  
  - Install `runtime_ready` before `glyph_ready`, `font_ready`, and `text_ready`.  
  - Install `layout_ready` after `text_ready` and `font_ready`.  
  - Install `pdf_ready` after `layout_ready` and `text_ready`.  
  - Install `export_ready` last, requiring `pdf_ready` and `layout_ready`.  
  - Install `preview_ready` only if `layout_ready` or `text_ready` are present.  

- **Prerequisite Validation**:  
  - Installing a component without its prerequisites (e.g., `export_ready` without `pdf_ready`) voids the image.  
  - Reuse `starting_stock` components (e.g., `runtime_ready`) to avoid redundant installations.  

- **Submission Criteria**:  
  - Submit only when all required outputs (e.g., `export_ready`, `font_ready`) are in `available_outputs`.  
  - Delay submission to avoid irreversible failures from unmet dependencies.  

- **Work Unit Management**:  
  - Prioritize critical dependencies to avoid resource exhaustion.  
  - Use `inspect` to track remaining work units before installing high-cost components.  

---

## Unresolved Cases  
1. **Exact Prerequisites for Components**:  
   - The specific prerequisites for `preview_ready` (e.g., `layout_ready`, `text_ready`) are unclear.  
   - The exact dependencies for `print_ready` (e.g., `raster_ready`, `font_ready`) are untested.  

2. **Alternative Installation Orders**:  
   - Installing `layout_ready` before `pdf_ready` or `export_ready` may work if dependencies are met, but this is unconfirmed.  
   - Skipping `runtime_ready` for `glyph_ready` could succeed in other contexts, though this instance rules it out.  

3. **Submission Edge Cases**:  
   - Submitting with partial outputs (e.g., `font_ready` alone) may fail if other components are required implicitly.  
   - The necessity of installing all components (e.g., `runtime`, `font`) before `export` is implied but not universally proven.  

4. **Resource Constraints**:  
   - Work unit limits (e.g., 11 units) may affect the number of steps, but this instance does not generalize to all configurations.  

---

## Evidence Rules Out  
- Installing non-essential components (e.g., `preview_ready`, `print_ready`) after the required output (e.g., `export_ready`) risks voiding the image.  
- `install_export` fails if `pdf_ready` or `layout_ready` are missing, as confirmed by the trajectory.  
- Submitting prematurely (before all required outputs are installed) results in failure, as seen in the `preview` case.  

---

## Preserved Alternatives  
- The task might succeed if `submit_installation` is called immediately after the last required component (e.g., `export_ready`).  
- The failure of `install_preview` could stem from unlisted dependencies (e.g., `raster_ready` or `screen_ready`) not explicitly mentioned in the tools.  

---  
**Note**: This skill applies to workflows requiring `export_ready` or `font_ready` as the final output, assuming linear dependencies and no unlisted prerequisites. Unresolved cases may require further testing in different contexts.