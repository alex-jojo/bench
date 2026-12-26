

```markdown
# Skill: Component Installation Order and Dependency Management for CU04

**Application Procedure**  
1. **Inspect** the current `available_outputs` and `starting_stock` to identify missing prerequisites for the `required_output`.  
2. **Install dependencies in sequence** based on inferred prerequisites (see Conditional Rules).  
3. **Submit** only when all required outputs are confirmed in `available_outputs` via inspection. Avoid unnecessary installations to prevent image voiding.  

---

### Conditional Rules (Inferred Dependencies)  
**Component Installation Order**  
- **Export** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` (observed in R01, R08, R09).  
- **Font** requires:  
  `runtime_ready` → `glyph_ready` (R03, R04).  
- **Glyph** requires:  
  `runtime_ready` (R05, R06).  
- **Layout** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` (R07, R08).  
- **PDF** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` (R09, R10).  
- **Preview** requires:  
  `runtime_ready` → `glyph_ready` → `screen_ready` (R11, R12).  
- **Print** requires:  
  `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `raster_ready` (R13, R14).  
- **Raster** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` (R15, R16).  
- **Screen** requires:  
  `runtime_ready` → `glyph_ready` (R17, R18).  
- **Text** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` (R19, R20).  

**Key Constraints**  
- Installing a component with **unmet prerequisites** voids the image (e.g., `install_export` failed without `layout_ready` in R02).  
- Reuse existing outputs (e.g., `runtime_ready` from `starting_stock`) to avoid redundant installations.  
- Submit **immediately** after all required outputs are ready (e.g., submit after `screen_ready` in R18).  

---

### Unresolved Cases  
1. **Ambiguous Dependencies**  
   - **Print** and **Raster** may require additional prerequisites (e.g., `export_ready`, `print_ready`) not tested in this instance (R13, R14, R16).  
   - **PDF** might depend on `raster_ready` or `screen_ready` (R10, R16).  

2. **Optional Components**  
   - Could `layout_ready` or `pdf_ready` be skipped for `export_ready` (R01, R08)?  
   - Is `font_ready` strictly necessary for `text_ready` (R19)?  

3. **Order Flexibility**  
   - Are dependencies strictly sequential (e.g., `glyph_ready` must precede `font_ready`) or can they be reordered (e.g., `font_ready` before `glyph_ready`) if independent (R03, R19)?  

4. **Resource Constraints**  
   - Does `install_print` or `install_raster` fail due to missing components or **work unit exhaustion** (R13, R16)?  

---

### Notes  
- **Inference Limitations**: Dependencies are inferred from trajectories and may not be universal (e.g., `export_ready` may require untested components).  
- **Submission Safety**: Always inspect `available_outputs` before submitting to avoid invalid actions (e.g., R18’s failed `install_pdf`).  
- **Single-Use Rule**: Never reinstall a component already present (e.g., `font_ready` in R03) to avoid voiding the image.  
```