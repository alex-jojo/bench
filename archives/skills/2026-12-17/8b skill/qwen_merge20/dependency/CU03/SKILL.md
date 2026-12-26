

```markdown
# Skill: CU03 Component Installation and Submission Workflow

## Application Procedure
1. **Inspect Available Outputs**: Use `inspect` to determine current `available_outputs` and `remaining_resources`.  
2. **Identify Target Output**: Determine the required output (e.g., `export_ready`, `font_ready`, etc.) from the task.  
3. **Install Required Components**:  
   - Install components explicitly needed for the target output (e.g., `install_font` for `font_ready`).  
   - Check dependencies (see Conditional Rules) before installing.  
4. **Submit When Ready**: Use `submit_installation` only after all required outputs are in `available_outputs`.  

---

## Conditional Rules

### **General Installation Rules**
- **Install Only Missing Components**: Install only components needed for the target output. Redundant installations (e.g., `runtime_ready` for `font_ready`) are allowed but consume work units.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image. Always verify prerequisites via `inspect`.  
- **Independent Installations**: Non-dependent components (e.g., `glyph_ready` and `font_ready`) can be installed in any order.  

### **Component-Specific Dependencies**
- **`export_ready`**:  
  - **No Prerequisites**: Can be installed directly without requiring `layout_ready`, `pdf_ready`, or other components (confirmed by success in R01).  
  - **Unresolved**: If dependencies exist (e.g., `layout_ready`), they were not observed in this instance.  

- **`font_ready`**:  
  - **Prerequisite**: Requires `runtime_ready` (confirmed in R04).  
  - **Independent**: Other components like `glyph_ready` or `text_ready` are optional.  

- **`layout_ready`**:  
  - **Prerequisites**: Must install `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` in sequence (R07).  
  - **Failure Rule**: Installing `layout_ready` without these components voids the image.  

- **`pdf_ready`**:  
  - **Prerequisites**: Requires `layout_ready`, `text_ready`, and possibly `font_ready` (R10).  
  - **Unresolved**: Exact dependencies are not explicitly defined.  

- **`preview_ready`**:  
  - **Prerequisites**: Requires `runtime_ready`, `font_ready`, `glyph_ready`, `raster_ready`, and `screen_ready` (R11).  
  - **Failure Rule**: Missing any component triggers a void.  

- **`print_ready`**:  
  - **Prerequisites**: Requires `glyph_ready`, `font_ready`, and `raster_ready` (R14).  
  - **Independent**: `pdf_ready` or `layout_ready` are not required.  

- **`raster_ready`**:  
  - **Prerequisites**: May require `runtime_ready`, `glyph_ready`, and `font_ready` (R15).  
  - **Unresolved**: Dependencies are not explicitly confirmed.  

- **`screen_ready`**:  
  - **Prerequisites**: Requires `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready` (R17).  
  - **Failure Rule**: Missing any component triggers a void.  

- **`text_ready`**:  
  - **Prerequisites**: Requires `glyph_ready`, `font_ready`, and `runtime_ready` (R19).  
  - **Unresolved**: Alternative orders (e.g., installing `text` before `font`) may work but are untested.  

---

## Unresolved Cases

1. **Dependency Ambiguity**:  
   - For components like `pdf_ready`, `preview_ready`, and `screen_ready`, exact prerequisites are not explicitly defined.  
   - Example: `preview_ready` may require `layout_ready` or `print_ready`, but this is unconfirmed.  

2. **Prerequisite Conflicts**:  
   - Some components (e.g., `export_ready`) appear to have no dependencies, while others (e.g., `layout_ready`) require multiple components.  
   - Conflicts may arise if dependencies are assumed in different scenarios.  

3. **Work Unit Constraints**:  
   - Installing unnecessary components (e.g., `pdf_ready` for `print_ready`) consumes work units and risks premature failure.  
   - The exact impact of work units on dependency resolution is unclear.  

4. **Redundant Installations**:  
   - Installing components not required for the target output (e.g., `raster_ready` for `font_ready`) is allowed but may void the image if prerequisites are unmet.  

---

## Action Guidance

- **Before Installing**:  
  - Use `inspect` to confirm `available_outputs` and prerequisites.  
  - Avoid installing components unrelated to the target output unless dependencies are confirmed.  

- **During Installation**:  
  - Prioritize installing required components in the order dictated by dependencies (e.g., `runtime`, `glyph`, `font` for `layout_ready`).  
  - Reorder independent components (e.g., `font_ready` and `raster_ready`) as needed.  

- **Before Submitting**:  
  - Ensure all required outputs are in `available_outputs`.  
  - Submit only once the task is fully satisfied to avoid invalid submissions.  

---

## Notes

- **Single-Instance Validity**: Rules apply to the observed instance (CU03). Other configurations may vary.  
- **Failure Handling**: A failed submission in one case does not invalidate the rule for other cases.  
- **Prerequisite Validation**: Always verify dependencies before installing critical components like `layout_ready`, `pdf_ready`, or `preview_ready`.  
```