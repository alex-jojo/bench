

```markdown
# Skill: CU09 - Component Installation and Submission Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `available_outputs` (starting_stock) and remaining resources (work_units, remaining_calls).  
2. **Install Required Components**: Follow the dependency chain to install components in the order that satisfies prerequisites for the target output.  
3. **Verify Availability**: After each installation, confirm the newly added output in `available_outputs` to avoid irreversible failures.  
4. **Submit When Ready**: Only submit when the required output (e.g., `font_ready`, `layout_ready`, or `pdf_ready`) is in `available_outputs` and no prerequisites are missing.  
5. **Avoid Redundant Steps**: Do not install components unrelated to the target output unless explicitly required by dependencies.  

---

## Conditional Rules
- **Dependency Chain for Export**:  
  - Install `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready` before `export_ready`.  
  - Failing to install prerequisites (e.g., `layout_ready`) voids the image.  
- **Font Installation**:  
  - Install `install_font` directly to produce `font_ready` if no other dependencies are required.  
  - Installing unrelated components (e.g., `runtime`, `glyph`) is permissible but may invalidate the image if not aligned with the target.  
- **Layout Installation**:  
  - Install `layout_ready` only after `glyph_ready`, `font_ready`, and `runtime_ready` are available (starting_stock includes `runtime_ready`).  
  - Submit only when `layout_ready` is present.  
- **PDF Installation**:  
  - Install `runtime`, `glyph`, `font`, `layout`, then `pdf` in sequence.  
  - Missing prerequisites (e.g., `layout_ready`) will trigger a failure.  
- **General Installation**:  
  - Each component must be installed once. Reinstalling a component voids the image.  
  - Work units are consumed per installation (1 unit per action). Monitor remaining calls to avoid exceeding limits.  
- **Submission**:  
  - Submit only when the required output (e.g., `font_ready`, `layout_ready`) is in `available_outputs`.  
  - Submitting prematurely or after installing unnecessary components (e.g., `export`, `print`) may invalidate the image.  

---

## Unresolved Cases
- **Prerequisite Ambiguity**:  
  - Exact dependencies for `export_ready`, `pdf_ready`, and `preview_ready` are not fully defined. For example, `export_ready` may require `layout_ready` or `text_ready`, but this is unconfirmed.  
- **Alternative Installation Orders**:  
  - While the observed sequence (e.g., `runtime → glyph → font → layout → pdf → export`) is valid, other orders (e.g., `layout` before `font`) may also work if dependencies are satisfied.  
- **Hidden Dependencies**:  
  - Some components (e.g., `print_ready`, `preview_ready`) may depend on unlisted prerequisites (e.g., `raster_ready`, `screen_ready`).  
- **Submission Constraints**:  
  - The system may require all outputs (including non-essential ones) to be installed before submission, even if the task explicitly specifies a single required output.  

---

## Resolved Conflicts
- **Conflict Between Sequences**:  
  - The observed sequence for `export_ready` (runtime → glyph → font → layout → pdf → export) is valid, but conflicts with claims that `export_ready` may require `layout_ready` alone. This is resolved by noting that the observed sequence satisfies all prerequisites in this instance.  
- **Conflict Between Direct and Sequential Installation**:  
  - Installing `font_ready` directly is valid, but installing unrelated components (e.g., `runtime`) is permissible if they do not interfere with the target output.  

---

## Notes
- **Single Example Limitation**: This skill is based on the observed trajectory and does not guarantee success in all scenarios.  
- **Resource Management**: Track work units and remaining calls to avoid irreversible failures from overextending resources.  
- **Error Handling**: If an installation fails, the image is permanently voided. Retry only after identifying and resolving the missing prerequisite.  
```