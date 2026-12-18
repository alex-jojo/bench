

```markdown
# Skill: CU09 Component Installation and Submission Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` and `starting_stock`.  
2. **Install Required Components**: Follow dependency rules to install components in a valid sequence.  
3. **Verify Prerequisites**: Before installing a component, ensure all required dependencies are present in `available_outputs`.  
4. **Submit When Ready**: Submit only when all requested outputs (e.g., `font_ready`, `layout_ready`, `pdf_ready`, etc.) are in `available_outputs`.  

---

## Conditional Rules
### 1. **Dependency Chain for Export**  
- **Install in Order**: `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready` (observed sequence).  
- **Prerequisites**: `export_ready` requires `layout_ready`, `text_ready`, or other components not explicitly listed (failure in step 4 confirms missing prerequisites).  
- **Failure Condition**: Installing `export_ready` without prerequisites voids the image.  

### 2. **Font Installation**  
- **Direct Path**: Install `install_font` to produce `font_ready` directly (no prerequisites required in this case).  
- **Independent Installations**: Other components (e.g., `runtime`, `glyph`) may be installed independently but are not required for `font_ready`.  
- **Submission Rule**: Submit only after `font_ready` is installed.  

### 3. **Layout Installation**  
- **Required Output**: Install `install_layout` to produce `layout_ready` (observed success in step 4).  
- **No Prerequisites**: `layout_ready` does not require `runtime_ready` or other components in this instance.  

### 4. **PDF Installation**  
- **Dependency Order**: Install `runtime`, `glyph`, `font`, `layout`, and `pdf` in sequence to ensure prerequisites.  
- **Failure Condition**: Missing dependencies (e.g., `layout_ready`) cause `install_pdf` to fail.  

### 5. **Print Installation**  
- **Prerequisites**: Requires unlisted components (e.g., `layout_ready`, `text_ready`, or others).  
- **Failure Condition**: Missing prerequisites void the image.  

### 6. **Raster Installation**  
- **Dependency Chain**: Install `runtime`, `glyph`, `font`, `layout`, `pdf`, then `raster`.  
- **Failure Condition**: Missing prerequisites (e.g., `print_ready`, `preview_ready`) cause failure.  

### 7. **Screen Installation**  
- **Prerequisites**: Requires unlisted components (e.g., `layout_ready`, `text_ready`).  
- **Failure Condition**: Missing prerequisites void the image.  

### 8. **Text Installation**  
- **Prerequisites**: `font_ready` and `glyph_ready` must be installed before `text_ready`.  
- **Failure Condition**: Installing `text_ready` without prerequisites voids the image.  

### 9. **General Submission Rule**  
- **Valid Submission**: Only submit when all requested outputs (e.g., `font_ready`, `layout_ready`) are in `available_outputs`.  
- **Invalid Submission**: Submitting with missing outputs ends the order.  

---

## Unresolved Cases
1. **Alternative Installation Orders**:  
   - Other sequences (e.g., installing `layout` before `font`) may work if dependencies are satisfied, but this is untested.  

2. **Prerequisite Scope**:  
   - Some components (e.g., `runtime`) may be foundational for multiple dependencies, but their strict scope is unclear.  

3. **Hidden Dependencies**:  
   - Failures (e.g., `install_export`, `install_print`) may stem from unlisted prerequisites (e.g., `preview_ready`, `raster_ready`).  

4. **Resource Constraints**:  
   - Work unit limits or call counts may affect installation success, but this is not explicitly tied to any component.  

5. **Submission Timing**:  
   - The system may require all outputs (including non-essential ones) before submission, even if only one is explicitly requested.  

---

## Caveats
- A single successful trajectory does not confirm universal rules (e.g., `font_ready` may require additional steps in other contexts).  
- Conflicts between rules (e.g., `export_ready` vs. `layout_ready` dependencies) are unresolved and depend on unobserved conditions.  
- Failed submissions only invalidate the observed case, not all possible scenarios.  
```