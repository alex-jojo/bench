

```markdown
# Component Installation Order for Target Output Readiness

## Application Procedure

1. **Inspect Initial State**:  
   Use `inspect` to confirm `starting_stock` contains `runtime_ready`. Verify `available_outputs` for pre-existing components. Check `episode_completed_operations` for prior installations.

2. **Install Required Components in Sequence**:  
   Follow the dependency chain for the target output (`required_output`), reusing existing outputs. Install only components explicitly required for the target output, avoiding speculative installations.

3. **Submit When Ready**:  
   Submit via `submit_installation` only when all required outputs are in `available_outputs`. Avoid submission until all prerequisites are confirmed.

---

## Conditional Rules

### Core Dependency Chains
- **Export**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready` → `export_ready`  
  *Note: Skipping any step (e.g., `raster_ready`) voids the image.*

- **Font**:  
  `runtime_ready` → `glyph_ready` → `font_ready`  
  *`glyph_ready` is required; `font_ready` is not strictly required for other components unless specified.*

- **Text**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`  
  *`text_ready` is not strictly required for other components unless specified.*

- **Layout**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready`  
  *`layout_ready` is required for `pdf_ready` and `screen_ready`.*

- **Raster**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready`  
  *`raster_ready` is required for `pdf_ready` and `export_ready`.*

- **Screen**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `screen_ready`  
  *`screen_ready` is not strictly required for other components unless specified.*

- **Preview**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `screen_ready` → `preview_ready`  
  *`preview_ready` requires all prior components; skipping any voids the image.*

- **Print**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `print_ready`  
  *`raster_ready` is required for `print_ready`; skipping voids the image.*

- **PDF**:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready`  
  *`pdf_ready` is required for `export_ready`; skipping any step voids the image.*

---

## Unresolved Cases

1. **Alternative Orders**:  
   - `glyph_ready` and `font_ready` may be interchangeable if dependencies are met (e.g., `font` before `glyph` in some contexts).  
   - `layout_ready` and `raster_ready` may be reordered in some cases, but this is untested.

2. **Optional Components**:  
   - Intermediate components like `text_ready` or `layout_ready` may not be strictly required for some outputs (e.g., `export_ready` might not require `text_ready` if untested).  
   - `font_ready` may not be required for `preview_ready` or `screen_ready` in other contexts.

3. **Missing Prerequisites**:  
   - The exact dependencies for `preview_ready` and `print_ready` are unclear. Potential prerequisites include `screen_ready`, `export_ready`, or `raster_ready`, but these are untested.  
   - `install_export` and `install_print` may require additional components not listed in `starting_stock`.

4. **Resource Constraints**:  
   - Work units are limited; installing unnecessary components (e.g., `text_ready` if not required for `export_ready`) risks exhausting work units and voiding the image.  
   - The system does not automatically infer dependencies beyond direct installation checks.

---

## Key Constraints

- **Single-Use Installation**: Installing a component with unmet prerequisites voids the image and ends the order.  
- **Reuse Existing Outputs**: Always reuse `available_outputs` to minimize calls and avoid redundant installations.  
- **Submit Only When Ready**: Submit via `submit_installation` only when all required outputs are confirmed in `available_outputs`.  
- **No Reinstallation**: Once a component is installed or voided, it cannot be reinstalled.
```