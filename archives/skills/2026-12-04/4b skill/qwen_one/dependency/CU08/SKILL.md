

**Skill: Install Required Output via Prerequisite-Driven Component Sequence**  
**Rules:**  
1. **Prerequisite Order:** Install components in a sequence where each step's prerequisites are met. Start with `runtime_ready` as a foundational prerequisite for all components.  
2. **Component Dependencies:** Install components in the order of `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready` → `export_ready` (for export-targeted orders). For other targets (e.g., `font_ready`, `glyph_ready`), install components up to the target's prerequisite.  
3. **Check Availability:** If the required output is already in `available_outputs`, submit immediately.  
4. **Avoid Redundancy:** Skip reinstalling components already present in `available_outputs`.  
5. **Failure Handling:** If a component is installed with a missing prerequisite (e.g., `export_ready` without prior steps), the installation voids the image and ends the order.  

**Unresolved Cases:**  
- Some trajectories (e.g., CU08-R02, CU08-R04) fail due to missing prerequisites, highlighting the need for strict dependency checks.  
- The order of installing `glyph_ready` before `font_ready` (as in CU08-R01) may vary but must ensure `runtime_ready` is always first.  

**Applicability:**  
This skill ensures minimal calls by reusing existing components, adhering to dependency chains, and avoiding invalid installations. It resolves cases where components are already available or prerequisites are missing.