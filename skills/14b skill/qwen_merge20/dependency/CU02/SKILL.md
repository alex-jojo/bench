

```markdown
# CU02: Component Installation Dependency Skill

**Application Procedure**  
1. **Inspect** the current `available_outputs` and `starting_stock` to identify missing prerequisites for the required output.  
2. **Install prerequisites sequentially** in the order implied by dependencies (e.g., `runtime` → `glyph` → `font` → `text` → `layout` for `export_ready`).  
3. **Reuse existing outputs** (e.g., `runtime_ready` from `starting_stock`) to avoid redundant work units.  
4. **Submit** only when all required outputs (e.g., `export_ready`, `font_ready`) are confirmed in `available_outputs`.  

---

**Conditional Rules**  
- **Prerequisite Dependencies**  
  - `export_ready` requires: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `install_export`.  
  - `layout_ready` requires: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`.  
  - `font_ready` requires: `runtime_ready` and `glyph_ready`.  
  - `glyph_ready` requires: `runtime_ready`.  
  - `text_ready` requires: `runtime_ready` → `glyph_ready` → `font_ready`.  
  - `screen_ready` requires: `layout_ready` (not satisfied by `runtime_ready` or `raster_ready` alone).  
  - `preview_ready` requires: `layout_ready` (untested whether `screen_ready` or other components are also needed).  

- **Installation Constraints**  
  - Installing a component **twice** (e.g., `install_runtime` after `runtime_ready` exists) voids the image.  
  - Attempting to install a component **without prerequisites** (e.g., `install_export` without `layout_ready`) voids the image.  
  - Submission costs **zero work units** and ends the order only when all required outputs are confirmed.  

---

**Unresolved Cases**  
- **Untested Dependencies**  
  - Could `export_ready` be achieved without `pdf_ready` or `layout_ready`?  
  - Do `preview_ready` or `print_ready` require `layout_ready` and/or `raster_ready`?  
  - Could `font_ready` or `text_ready` be installed independently of `glyph_ready` if `runtime_ready` is already present?  

- **Alternative Paths**  
  - Are there valid non-sequential installation orders (e.g., `font_ready` before `text_ready`)?  
  - Could `screen_ready` be achieved with a subset of prerequisites (e.g., skipping `text_ready`)?  

- **Conflicting Evidence**  
  - The trajectory for `font_ready` suggests it requires `runtime_ready` and `glyph_ready`, but no evidence rules out standalone installation if `runtime_ready` is preloaded.  
  - The failure to install `pdf_ready` after `raster_ready` implies a missing prerequisite (likely `layout_ready`), but this is unconfirmed.  

---

**Preserved Constraints**  
- **Single-use Installation**: Each component can be installed only once; reinstallation voids the image.  
- **Resource Management**: Work units are consumed only during installation attempts (not inspection or submission).  
- **Independent Reordering**: Components with no dependencies (e.g., `install_screen` and `install_preview`) may be reordered if prerequisites are satisfied.  

**Example Trajectory for `export_ready`**  
1. `inspect` → confirm `starting_stock` has no pre-installed components.  
2. `install_runtime` → `runtime_ready` added.  
3. `install_glyph` → `glyph_ready` added.  
4. `install_font` → `font_ready` added.  
5. `install_text` → `text_ready` added.  
6. `install_layout` → `layout_ready` added.  
7. `install_pdf` → `pdf_ready` added.  
8. `install_export` → `export_ready` added.  
9. `submit_installation` → order ends.  
```