

### Reusable Skill: Component Installation Dependency Chain

**Supported Rules:**
1. **Base Prerequisite:** `install_runtime` must be executed first unless already present in `starting_stock`. It is the foundational component for all other installations.
2. **Hierarchical Dependencies:** Components are installed in a cumulative order:  
   `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready` (for Export).  
   Other components (e.g., `preview_ready`, `print_ready`, `raster_ready`, `screen_ready`) follow similar chains but may require unique intermediate steps (e.g., `raster_ready` requires `font_ready`, `glyph_ready`, and `runtime_ready`).
3. **Prerequisite Check:** Attempting to install a component without its required prerequisites (e.g., installing `export_ready` without `pdf_ready` or `layout_ready`) results in irreversible failure and voids the image.
4. **Redundancy Avoidance:** Reinstalling a component already present in `available_outputs` voids the image. Always inspect first to confirm prerequisites.

**Applicability:**  
- Use this chain to determine the minimum sequence of installations for any required output (e.g., `export_ready`, `layout_ready`).  
- If `starting_stock` includes any prerequisite (e.g., `runtime_ready`), skip redundant steps but ensure all subsequent dependencies are met.

**Unresolved Alternatives:**  
- Some components (e.g., `preview_ready`, `print_ready`) may have non-linear dependencies not fully observed in the data. Further evidence is needed to confirm their exact prerequisites.  
- The role of `inspect` in confirming prerequisites before installation remains critical but was not explicitly tested in all cases.