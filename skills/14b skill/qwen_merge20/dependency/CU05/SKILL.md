

# Skill: Component Installation Order and Dependency Management for Export-Related Workflows

**Application Procedure**  
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Identify Required Output**: Determine the target output (e.g., `export_ready`, `pdf_ready`, `font_ready`) from the work order.  
3. **Install Prerequisites in Sequence**: Follow the dependency chain for the target output, installing components in the required order.  
4. **Avoid Redundant Installations**: Skip components not explicitly required for the target output (e.g., `preview_ready` unless needed).  
5. **Submit Immediately**: Call `submit_installation` as soon as all required outputs are confirmed in `available_outputs`.  

---

## Conditional Rules  

### **Target Output: `export_ready`**  
- **Required Sequence**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`  
- **Prerequisites**:  
  - `layout_ready` is mandatory for `export_ready` (failed attempt without it in CU05-R02).  
  - `pdf_ready` requires `layout_ready` (CU05-R09).  
- **Exceptions**:  
  - If `runtime_ready` or `glyph_ready` is already in `starting_stock`, skip redundant installations.  

### **Target Output: `font_ready`**  
- **Required Sequence**:  
  `runtime_ready` (required) → `glyph_ready` (required unless present in `starting_stock`) → `font_ready`  
- **Exceptions**:  
  - `glyph_ready` may be optional if `starting_stock` already includes it (CU05-R04).  

### **Target Output: `pdf_ready`**  
- **Required Sequence**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready`  
- **Prerequisites**:  
  - `layout_ready` is mandatory (CU05-R09).  

### **Target Output: `preview_ready`**  
- **Required Prerequisite**:  
  `layout_ready` must be installed before `preview_ready` (CU05-R12).  
- **Exceptions**:  
  - Other components (e.g., `font_ready`, `glyph_ready`) are not strictly required unless `inspect` confirms missing dependencies.  

### **Target Output: `raster_ready`**  
- **Required Prerequisite**:  
  `runtime_ready` is mandatory (CU05-R16).  
- **Exceptions**:  
  - No evidence confirms `font_ready` or `text_ready` are required for `raster_ready` (CU05-R16).  

### **Target Output: `screen_ready`**  
- **Required Sequence**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `screen_ready` (CU05-R17).  
- **Unresolved Dependency**:  
  - Additional untested prerequisites may exist (CU05-R18).  

---

## Unresolved Cases  
1. **Ambiguous Dependencies**:  
   - `export_ready` may depend on `raster_ready` or `print_ready` (not tested).  
   - `preview_ready` could require `raster_ready` or `screen_ready` (not confirmed).  

2. **Optional Components**:  
   - Whether `font_ready` or `text_ready` are strictly required for `pdf_ready` or `export_ready` remains unproven (CU05-R09).  

3. **Reordering Validity**:  
   - Independent installations (e.g., `font_ready` before `text_ready`) may be valid unless dependencies explicitly enforce order (CU05-R03).  

4. **Starting Stock Assumptions**:  
   - If `starting_stock` includes components like `glyph_ready` or `layout_ready`, they may be skipped (CU05-R04, CU05-R09).  

---

## Key Constraints  
- **Image Voiding**: Installing a component with missing prerequisites permanently voids the image (public task rules).  
- **Work Units**: Installations cost work units; avoid speculative steps (e.g., `install_preview` without `layout_ready`).  
- **Submission**: Submit only when all required outputs are confirmed in `available_outputs`.  

---

## Example Workflow for `export_ready`  
1. `inspect` to confirm `starting_stock` has no preloaded components.  
2. Install `runtime_ready` (mandatory).  
3. Install `glyph_ready` (mandatory unless present).  
4. Install `font_ready` (mandatory unless present).  
5. Install `text_ready` (mandatory unless present).  
6. Install `layout_ready` (mandatory for `export_ready`).  
7. Install `pdf_ready` (mandatory for `export_ready`).  
8. Install `export_ready`.  
9. Submit immediately after `export_ready` is confirmed.  

**Note**: Skip steps 3–7 if `starting_stock` includes any of the required components.