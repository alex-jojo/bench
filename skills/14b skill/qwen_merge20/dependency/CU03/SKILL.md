

# Skill: Component Installation with Dependency Chain Validation

**Application Procedure**  
1. **Inspect** to verify `available_outputs` and `remaining_work_units`.  
2. **Identify required_output** (e.g., `export_ready`, `layout_ready`, etc.) and determine its dependency chain based on observed prerequisites from this instance.  
3. **Install components in sequence** ensuring all prerequisites are present in `available_outputs` before proceeding.  
4. **Reuse existing outputs** from `starting_stock` or prior installations to avoid redundant calls.  
5. **Submit** only when all required outputs are explicitly listed in `available_outputs`.  

---

## Conditional Rules  

### Dependency Chain for Common Outputs  
| Target Output       | Required Prerequisites (Observed in This Instance) |  
|---------------------|------------------------------------------------------|  
| `export_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` |  
| `font_ready`        | `runtime_ready`, `glyph_ready`                      |  
| `glyph_ready`       | `runtime_ready`                                     |  
| `layout_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` |  
| `pdf_ready`         | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` |  
| `preview_ready`     | `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, `screen_ready` |  
| `print_ready`       | `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready` |  
| `raster_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`        |  
| `screen_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, `layout_ready` |  
| `text_ready`        | `runtime_ready`, `glyph_ready`, `font_ready`        |  

---

### Critical Constraints  
- **Prerequisite Validation**: Install a component **only if all its prerequisites are already in `available_outputs`**. Installing with missing prerequisites voids the image and ends the order.  
- **Minimal Installation**: Install **only components explicitly required for the target output**. Installing unrelated components (e.g., `preview_ready` when `raster_ready` is the goal) risks voiding the image due to unmet prerequisites.  
- **Resource Efficiency**: Reuse `runtime_ready` from `starting_stock` if present. Avoid redundant installations unless required by the target output.  

---

## Unresolved Cases  
- **Alternative Dependencies**: Some components (e.g., `export_ready`, `screen_ready`) may have untested dependencies not confirmed in this instance. For example:  
  - `export_ready` might require `layout_ready` or `pdf_ready` beyond what is explicitly documented.  
  - `screen_ready` might depend on `layout_ready` or `text_ready` in addition to the observed prerequisites.  
- **Order Flexibility**: The observed sequences (e.g., `runtime` → `glyph` → `font` → `text`) may be reorderable if dependencies are met, but this is not confirmed.  
- **Unspecified Prerequisites**: The exact dependencies for components like `preview_ready` and `print_ready` are not fully validated in this instance.  

---

## Example Workflow for `export_ready`  
1. **Inspect** to confirm `runtime_ready` is in `available_outputs`.  
2. Install `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` (each step adds the corresponding output to `available_outputs`).  
3. Install `export_ready` after all prerequisites are met.  
4. **Submit** when `export_ready` is confirmed in `available_outputs`.  

---

## Notes  
- **Failed Installation Handling**: A failed action (e.g., `install_export` with `missing_processing_prerequisite`) indicates a missing prerequisite. Use `inspect` to identify gaps before retrying.  
- **Work Units**: Ensure sufficient `work_units` are available for installation. Submitting when all required outputs are ready avoids wasting work units.  
- **Supplier-Locked Rules**: Dependencies are supplier-locked and not explicitly documented. This skill reflects observed patterns from this instance.