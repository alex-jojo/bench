

```markdown
# Skill: CU04 Component Installation Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Install Required Components**:  
   - Install `runtime_ready` first (from `starting_stock`).  
   - Install `font_ready` and `glyph_ready` next (no explicit dependencies, but required for `text_ready` and `layout_ready`).  
   - Install `text_ready` after `font_ready` and `glyph_ready` (confirmed dependency chain).  
   - Install `layout_ready` after `text_ready` (assumed dependency for `pdf_ready` and `preview_ready`).  
   - Install `pdf_ready` after `layout_ready` (confirmed prerequisite for `export_ready`).  
   - Install `export_ready` last (must be installed after all prerequisites).  
3. **Validate Dependencies**:  
   - If `install_export` fails, check for missing prerequisites (e.g., `layout_ready`, `pdf_ready`).  
   - If `install_print` fails, ensure `raster_ready` is installed.  
   - If `install_preview` fails, ensure `layout_ready` is installed.  
4. **Submit When Ready**: Call `submit_installation` only when all required outputs are in `available_outputs`.  

## Conditional Rules
- **Prerequisite Enforcement**:  
  - `export_ready` requires `layout_ready` and `pdf_ready` (confirmed via failure evidence).  
  - `print_ready` requires `raster_ready` (confirmed via failure evidence).  
  - `preview_ready` requires `layout_ready` (confirmed via failure evidence).  
  - `text_ready` requires `font_ready` and `glyph_ready` (confirmed via success evidence).  
  - `layout_ready` may depend on `text_ready` (inferred from success evidence).  
- **Independent Installations**:  
  - `font_ready`, `glyph_ready`, and `runtime_ready` can be installed in any order (no explicit dependencies).  
  - `screen_ready` requires `glyph_ready` and `runtime_ready` (confirmed via success evidence).  
- **Single-Use Constraint**:  
  - Installing a component already in `available_outputs` voids the image.  
  - Installing with missing prerequisites (e.g., `raster_ready` for `print_ready`) voids the image.  
- **Submission Condition**:  
  - Submit only when all required outputs (e.g., `export_ready`, `layout_ready`) are in `available_outputs`.  

## Unresolved Cases
- **Dependency Ambiguity**:  
  - The exact prerequisite for `export_ready` is uncertain (could be `layout_ready`, `pdf_ready`, or others).  
  - `layout_ready` may depend on `text_ready` or other components (not explicitly stated).  
- **Unnecessary Installations**:  
  - `font_ready`, `text_ready`, and `glyph_ready` may not be strictly required for `export_ready` but are included in the example.  
- **Order Flexibility**:  
  - The sequence `runtime → font → glyph → text → layout → pdf → export` is valid, but other orders may also work if dependencies are satisfied.  
- **Resource Constraints**:  
  - Work units are limited, but the trajectory does not clarify how resource allocation affects installation success.  

## Notes
- **Conflict Resolution**: If multiple dependencies exist, prioritize the ones confirmed by failure evidence (e.g., `raster_ready` for `print_ready`).  
- **Generalization**: This skill applies to the observed case but cannot guarantee success in all scenarios. Unlisted dependencies or alternative workflows may exist.  
- **Error Handling**: If an installation fails, inspect `available_outputs` and retry with resolved prerequisites.  
```