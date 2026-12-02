

**Skill: Install Components in Sequential Order with Runtime First**  
**Rules:**  
1. **Runtime is a prerequisite** for all component installations. Install `install_runtime` first.  
2. **Install components in a fixed sequence** for the target:  
   - `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_export` (for `export_ready`).  
   - `install_glyph` → `install_font` (for `font_ready`).  
   - `install_glyph` (for `glyph_ready`).  
   - `install_layout` → `install_font` → `install_glyph` (for `layout_ready`).  
   - `install_glyph` → `install_font` → `install_layout` (for `pdf_ready`).  
   - `install_glyph` → `install_font` → `install_layout` → `install_raster` (for `raster_ready`).  
   - `install_glyph` → `install_font` → `install_layout` → `install_text` (for `text_ready`).  
3. **Submit only when all required outputs are ready** (e.g., `export_ready` for the target).  
4. **Avoid installing components without prerequisites** (e.g., `install_export` without prior `install_glyph`, `install_font`, etc.).  

**Unresolved Cases:**  
- Some components (e.g., `install_screen`, `install_preview`) may require additional prerequisites not explicitly covered in the trajectories.  
- Order of non-runtime components (e.g., `install_layout` vs. `install_text`) may vary if no explicit dependencies exist.  

**Validation:**  
- Success in trajectories where components were installed in the correct sequence.  
- Failure in cases where `install_export` or other targets were attempted without required prerequisites.  

**Apply:** Always start with `install_runtime`, follow the fixed sequence for the target, and submit only when all required outputs are ready.