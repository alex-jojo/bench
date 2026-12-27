

```markdown
# Skill: CU11 Installation Procedure

## Application Procedure
1. **Inspect**: Use `inspect` to confirm available outputs and remaining resources.  
2. **Install Components**: Follow the sequence `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and `install_export` to ensure all dependencies are met.  
3. **Submit**: Use `submit_installation` only when all required outputs (`export_ready`) are confirmed ready.  

---

## Conditional Rules

### 1. **Component Installation Order**
- Install components in the sequence:  
  `install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_export`.  
- **Why**: This sequence ensures all prerequisites are met, as observed in trajectories where `export_ready` was only achieved after all components were installed.  

### 2. **Prerequisite Validation**
- **`install_export`**: Requires all components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`) to be installed.  
- **`install_pdf`**: Requires `layout_ready` and `font_ready` (unconfirmed, but observed failures indicate missing dependencies).  
- **`install_print`**: Requires `runtime`, `glyph`, `font`, `text`, and `raster` (unconfirmed, but observed failures indicate missing dependencies).  
- **`install_screen`**: Requires `runtime`, `glyph`, `font`, `layout`, and `pdf` (unconfirmed, but observed failures indicate missing dependencies).  

### 3. **Single-Use Installation**
- Installing a component that is already ready or lacks prerequisites **voids the image**.  
- Example: Attempting `install_export` without `pdf_ready` voids the image (as observed in CU11-R02).  

### 4. **Reordering Independent Installations**
- Components like `install_font` or `install_glyph` can be installed independently, but the observed trajectory shows that prior installations (e.g., `runtime`, `glyph`) are often required for subsequent steps.  
- **Note**: Reordering may work, but the trajectory’s success depends on the specific sequence.  

### 5. **Submission Conditions**
- Submit only when all required outputs (e.g., `export_ready`) are confirmed ready.  
- Submitting before all outputs are ready is invalid and voids the image (as observed in CU11-R06).  

---

## Resolved Cases
- **`export_ready`**: Achieved only after installing all components (`runtime`, `glyph`, `font`, `layout`, `pdf`, `export`).  
- **`font_ready`**: Achieved by installing `install_font` directly (as observed in CU11-R03).  
- **`layout_ready`**: Achieved by installing `install_layout` after `runtime`, `glyph`, and `font` (as observed in CU11-R07).  
- **`pdf_ready`**: Achieved only after `runtime`, `glyph`, `font`, and `layout` (as observed in CU11-R09).  
- **`print_ready`**: Achieved only after `runtime`, `glyph`, `font`, `text`, and `raster` (as observed in CU11-R13).  

---

## Unresolved Cases
1. **`install_export` Prerequisites**: The exact prerequisite for `install_export` is unclear. While `pdf_ready` is required in some trajectories, others suggest additional components (e.g., `layout_ready`) may be needed.  
2. **`install_pdf` Prerequisites**: The missing prerequisite for `install_pdf` is unverified. It could involve `layout_ready`, `text_ready`, or an unlisted component.  
3. **`install_screen` Prerequisites**: The missing prerequisite for `install_screen` is unconfirmed. It may require `layout_ready`, `pdf_ready`, or another unobserved component.  
4. **`install_print` Prerequisites**: The missing prerequisite for `install_print` is unconfirmed. It may involve `layout_ready`, `export_ready`, or another unobserved component.  

---

## Notes
- **Avoid Redundant Installations**: Installing components not required for the final output (e.g., `install_screen` if `export_ready` is the target) voids the image.  
- **Work Unit Constraints**: Installing a component without sufficient work units has no effect.  
- **Generalization Caution**: This skill is based on observed trajectories and may not generalize to all scenarios. Unconfirmed dependencies should be verified in future tasks.  
- **Submission Timing**: Submit only when all required outputs are ready to avoid voiding the image.  

--- 

## Example Workflow
1. **Inspect**: Confirm `runtime_ready` is pre-installed.  
2. **Install**:  
   - `install_glyph` → `glyph_ready`  
   - `install_font` → `font_ready`  
   - `install_layout` → `layout_ready`  
   - `install_pdf` → `pdf_ready`  
   - `install_export` → `export_ready`  
3. **Submit**: Use `submit_installation` when `export_ready` is confirmed.  
```