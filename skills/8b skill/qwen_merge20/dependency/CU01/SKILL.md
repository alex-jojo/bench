

# Markdown Skill: Component Installation with Dependency Validation and Submission

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and `available_outputs`.  
2. **Install Prerequisites**: Install components in dependency order, ensuring all prerequisites are met before proceeding.  
3. **Validate Dependencies**: Before installing a component, confirm its prerequisites are in `available_outputs` via `inspect`.  
4. **Install Required Output**: Install the target component (e.g., `export_ready`, `layout_ready`) only after all prerequisites are satisfied.  
5. **Submit When Ready**: Call `submit_installation` only when all requested outputs are in `available_outputs`.  

---

## Conditional Rules

### **Dependency Chain Enforcement**
- **Rule 1**: Install `runtime_ready` before `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, or `export_ready`.  
- **Rule 2**: Install `glyph_ready` before `font_ready` and `text_ready`.  
- **Rule 3**: Install `font_ready` and `text_ready` before `layout_ready`, `pdf_ready`, or `export_ready`.  
- **Rule 4**: Install `layout_ready` before `pdf_ready` or `export_ready`.  
- **Rule 5**: Install `preview_ready` only after `layout_ready`, `screen_ready`, or `export_ready` (exact dependencies unconfirmed).  

### **Single-Use Constraint**
- **Rule 6**: Installing a component that is already in `available_outputs` or missing prerequisites voids the image.  
- **Rule 7**: Installing unrelated components (e.g., `install_preview` for a task requiring `layout_ready`) risks failure.  

### **Submission Validation**
- **Rule 8**: Submit only when all requested outputs (e.g., `export_ready`, `font_ready`) are in `available_outputs`.  
- **Rule 9**: Submission ends the order and requires no further actions.  

### **Order Flexibility**
- **Rule 10**: Independent installations (e.g., `install_font`, `install_glyph`) may be reordered if dependencies are satisfied.  
- **Rule 11**: The sequence `runtime → glyph → font → text → layout → pdf → export` is valid but not the only path.  

---

## Unresolved Cases

### **Dependency Ambiguity**
- **Case 1**: The exact prerequisites for `export_ready` (e.g., `layout_ready` vs. `text_ready`) are unspecified.  
- **Case 2**: `preview_ready` may require `layout_ready`, `export_ready`, or other unlisted components.  
- **Case 3**: `pdf_ready` could depend on `layout_ready`, `text_ready`, or `raster_ready` (not confirmed).  

### **Order Sensitivity**
- **Case 4**: Installing `pdf_ready` before `layout_ready` may fail, but this is untested.  
- **Case 5**: Reordering `font_ready` and `glyph_ready` might still work if dependencies are met.  

### **Redundant Installations**
- **Case 6**: Installing `raster_ready` or `screen_ready` for tasks not requiring them risks voiding the image.  
- **Case 7**: `install_preview` or `install_print` may succeed if their dependencies are met, but this is unverified.  

### **Generalization Limitations**
- **Case 8**: The observed sequence for `export_ready` may not apply to other tasks with different dependency chains.  
- **Case 9**: The success of `glyph_ready` without `runtime_ready` suggests possible flexibility, but this is unconfirmed.  

---

## Notes
- **Evidence-Based Decisions**: Rules are derived from observed trajectories (e.g., `export_ready` requires `runtime_ready`).  
- **Conflict Resolution**: Conflicting rules (e.g., `install_pdf` before `layout_ready`) are resolved by checking conditions (e.g., prerequisite checks via `inspect`).  
- **Submission Safety**: Always verify `available_outputs` before submission to avoid invalid actions.  

This skill synthesizes all source rules while preserving unresolved cases and ensuring compliance with the task's constraints.