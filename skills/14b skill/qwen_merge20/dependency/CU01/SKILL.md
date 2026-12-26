

# Component Installation Skill for CU01

## Application Procedure
1. **Inspect** the current state to determine available outputs and remaining resources.
2. **Identify the required output** (e.g., `export_ready`, `font_ready`, etc.) from the work order.
3. **Determine dependency chain** for the required output using observed patterns (see Conditional Rules).
4. **Install components in sequence**, ensuring prerequisites are met:
   - Reuse existing outputs from `starting_stock` or prior installations.
   - Avoid installing components with unmet prerequisites (e.g., `export` without `pdf_ready`).
5. **Submit** only when all required outputs are explicitly listed in `available_outputs`.

---

## Conditional Rules

### Core Dependencies (Observed in CU01)
- **`export_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` (in sequence).  
- **`font_ready`** requires:  
  `runtime_ready` (from `starting_stock`) and `glyph_ready`.  
- **`layout_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`.  
- **`pdf_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`.  
- **`preview_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `screen_ready`.  
- **`screen_ready`** requires:  
  `layout_ready` (untested alternative: `font_ready` or `text_ready` may be optional).  
- **`raster_ready`** requires:  
  `runtime_ready` and `glyph_ready`.  
- **`text_ready`** requires:  
  `runtime_ready`, `glyph_ready`, `font_ready`.  
- **`print_ready`** requires:  
  Direct installation (no observed dependencies).  

### Key Constraints
- **Installation order matters** for dependencies (e.g., `layout_ready` must precede `pdf_ready`).  
- **Independent installations** (e.g., `font` and `raster`) may be reordered if dependencies are satisfied.  
- **Failed installation** (e.g., `install_export` without `pdf_ready`) voids the image and ends the order.  
- **Submit immediately** when the required output is ready (e.g., `text_ready` after Step 3 in trajectory).  

---

## Unresolved Cases
1. **Optional Dependencies**:  
   - Are `font_ready` and `text_ready` strictly required for `raster_ready` or `preview_ready`?  
   - Could `layout_ready` be omitted if `screen_ready` is the target?  

2. **Alternative Sequences**:  
   - Can `glyph_ready` and `font_ready` be installed in reverse order for `text_ready`?  
   - Is `layout_ready` a universal prerequisite for `screen_ready` or specific to this instance?  

3. **Untested Prerequisites**:  
   - What dependencies does `export_ready` have beyond `pdf_ready`?  
   - Does `preview_ready` require `raster_ready` or `export_ready`?  

4. **Tool-Specific Rules**:  
   - Are dependencies explicitly defined in tool descriptions (e.g., `install_export`)?  
   - How do `work_units` and call limits affect optimal ordering?  

---

## Notes
- **Reuse existing outputs** (e.g., `runtime_ready` from `starting_stock`) to minimize calls.  
- **Avoid speculative installations** (e.g., `install_pdf` without confirming `layout_ready`).  
- **Submit immediately** when the required output is ready (e.g., `text_ready` in Step 3) to prevent unnecessary actions.  

This skill is derived from observed patterns in CU01 and may require adjustments for other instances.